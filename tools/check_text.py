"""Find faults in the texts: one line for each place, sorted by folder.

    python tools/check_text.py [folder or file ...]   links, anchors, paths, diagrams, comments and words that must go
    python tools/check_text.py --web                  ask the web whether the outside links still answer

The first form ends with 1 when it finds a place. A test runs it on this repository, so CI fails too. The second ends
with 1 when a page is gone (404 or 410). Every other answer that is not a clear yes counts as unknown, because many
sites refuse programs. Needs Python 3.10 or later and Git, nothing else. No model.

The words are looked for in the plugin only: its texts must not name install commands, scripts, old skill names,
files that did not move, or hashes that nobody can compute. The README of the plugin may show install commands.
"""

import html
import json
import re
import sys
import xml.etree.ElementTree as ElementTree
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPException
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError
from urllib.parse import unquote, urldefrag, urlsplit
from urllib.request import Request, urlopen

from check_package import PLUGIN, Repo

ROOT = Path(__file__).resolve().parents[1]
LIBRARY = f"{PLUGIN}/skills"
CATALOG = f"{LIBRARY}/architecture-design/catalog/"
README = f"{PLUGIN}/README.md"
LEFT_OUT = ("tests/", "tools/watch/")  # cases and graders quote broken texts on purpose

FENCE = re.compile(r"^\s*(`{3,}|~{3,})\s*(\S*)")
LINK = re.compile(r"\]\(\s*(<[^>\n]+>|(?:[^()\s]|\([^()\s]*\))+)(?:\s+\"[^\"\n]*\")?\s*\)")
PATH = re.compile(r"`((?:(?:\.\./)+|references/|assets/|framework/|specialists/|catalog/)[^`\s]*)`")
ADDRESS = re.compile(r"https?://(?:[^\s<>\"'`|\\()\]}]|\([^\s<>\"'`|\\()]*\))+")
NO_REAL_ADDRESS = re.compile(r"(?:.+\.)?(?:example(?:\.(?:com|org|net))?|test|invalid|localhost)|[\d.]+|[^.]*")
DIAGRAMS = ("graph", "flowchart", "sequenceDiagram", "stateDiagram", "stateDiagram-v2", "classDiagram", "erDiagram",
            "journey", "gantt", "pie", "mindmap", "timeline", "quadrantChart", "gitGraph", "C4Context", "C4Container",
            "C4Component", "C4Dynamic", "C4Deployment", "requirementDiagram", "xychart-beta", "sankey-beta",
            "block-beta", "architecture-beta", "packet-beta", "kanban")
# rule -> (what must go, what to do)
WORDS = {
    "install": (re.compile(r"\b(?:npx|uvx|pipx run|bunx)\s+[@\w]"
                           r"|\b(?:npm|pnpm|yarn|bun|pip3?|pipx|uv|brew|apt|apt-get|gem|cargo|go|dotnet|mvn|gradle|docker)"
                           r"\s+(?:install|add|ci|i|get|run|exec|pull|build|test)\b"
                           r"|\b(?:curl|wget)\s+(?:-|https?:)"),
                "Say in general words what the user's project does. The plugin installs and runs nothing."),
    "script": (re.compile(r"(?<![\w/])[\w./-]*\w\.(?:py|mjs|cjs|sh|ps1|bat)\b|\bscripts/\w*|\bpackage builder\b"
                          r"|\bsource checkout\b|\bskill-local\b|\bcheckpoint helper\b"),
               "Describe the step in the text. No skill may need a script."),
    "old-name": (re.compile(r"(?<![\w-])(?:arch-(?:orchestrator|review|evaluate|skills|clam|calm)|calm-common"
                            r"|solution-architecture-skills)(?![\w-])"),
                 "Use the name in this plugin: architecture-design, architecture-review or architecture-readiness."),
    "dropped-file": (re.compile(r"\b(?:package-catalog|contract-version|dap-adapter-contract)\.json"
                                r"|\bschema-2-migration\b|\bawesome-architecture\b|\breview-catalog\b"),
                     "This file did not move. Point to what replaces it, or remove the sentence."),
    "hash": (re.compile(r"\b(?:\w+_)?hash(?:es|ed)?\b|\bsha-?256\b", re.I),
             "Name a revision instead, such as a commit. A model cannot compute a hash."),
    "placeholder": (re.compile(r"\bLAYOUT-TEST\b|\bis a placeholder\b|^Placeholder for\b", re.M),
                    "Replace the placeholder with the real text."),
}


def line_of(text, position):
    return text.count("\n", 0, position) + 1


def blank(found):
    return re.sub(r"[^\n]", " ", found[0])


def split_code(path, text):
    """(the text without code blocks, but with the same lines; the blocks as (line, language, source, closed))."""
    prose, blocks, fence = [], [], None
    for number, line in enumerate(text.split("\n"), 1):
        mark = FENCE.match(line)
        if fence:
            if mark and mark[1][0] == fence[0] and len(mark[1]) >= len(fence) and not mark[2]:
                blocks[-1][3], fence = True, None
            else:
                blocks[-1][2].append(line)
            prose.append("")
        elif mark:
            fence = mark[1]
            blocks.append([number, mark[2].lower(), [], False])
            prose.append("")
        else:
            prose.append(line)
    return "\n".join(prose), [(number, language, "\n".join(lines), closed) for number, language, lines, closed in blocks]


def without_inline_code(prose):
    return re.sub(r"(`+)(?!`).+?(?<!`)\1(?!`)", blank, prose)


def anchors(text):
    found, count = set(re.findall(r"\b(?:id|name)=[\"']([^\"']+)", text)), {}
    for title in re.findall(r"^ {0,3}#{1,6}\s+(.+?)(?:\s+#+)?\s*$", split_code("", text)[0], re.M):
        title = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", title)
        title = html.unescape(re.sub(r"<[^>]+>|[*`]", "", title)).strip().lower()
        slug = re.sub(r"[^\w\- ]", "", title).replace(" ", "-")
        found.add(f"{slug}-{count[slug]}" if slug in count else slug)
        count[slug] = count.get(slug, 0) + 1
    return found


def join(folder, relative):
    """A path below the repository, or None when it leads out of it."""
    parts = []
    for part in [*PurePosixPath(folder).parts, *relative.split("/")]:
        if part == "..":
            if not parts:
                return None
            parts.pop()
        elif part not in ("", "."):
            parts.append(part)
    return "/".join(parts)


class Texts:
    def __init__(self, repo):
        self.repo = repo
        self.paths = [path for path in repo.modes if not path.startswith(LEFT_OUT)]
        self.folders = {str(parent) for path in repo.modes for parent in PurePosixPath(path).parents}

    def exists(self, path):
        return path is not None and (path in self.repo.modes or path in self.folders)

    def markdown(self):
        for path in self.paths:
            if path.endswith(".md"):
                text = self.repo.text(path)
                yield path, text, *split_code(path, text)

    # Each check yields (path, line, rule, message).

    def check_links(self):
        for path, _, prose, _ in self.markdown():
            for found in LINK.finditer(without_inline_code(prose)):
                target = html.unescape(found[1].strip("<>"))
                if re.match(r"[a-z][\w+.-]*:|//", target, re.I):
                    continue
                name, _, anchor = target.partition("#")
                goal = join(PurePosixPath(path).parent, unquote(name)) if name else path
                line = line_of(prose, found.start())
                if not self.exists(goal):
                    yield path, line, "link", f"{target}: there is no such file."
                elif anchor and goal.endswith(".md") and unquote(anchor) not in anchors(self.repo.text(goal)):
                    yield path, line, "link", f"{target}: there is no such heading."

    def check_paths(self):
        """Paths in code style, as skills write them: from the folder of the skill or specialist, or of the file."""
        for path, _, prose, _ in self.markdown():
            if not path.startswith(LIBRARY + "/"):
                continue
            homes = [parent for parent in PurePosixPath(path).parents
                     if {f"{parent}/SKILL.md", f"{parent}/instructions.md"} & set(self.repo.modes)]
            for found in PATH.finditer(prose):
                name = found[1].split("#")[0]
                if not re.search(r"[<>*{}]|\.\.\.|…", name) and not any(
                        self.exists(join(folder, name)) for folder in (*homes[:1], PurePosixPath(path).parent)):
                    yield path, line_of(prose, found.start()), "path", f"{name}: there is no such file or folder."

    def check_diagrams(self):
        for path, _, _, blocks in self.markdown():
            for line, language, source, closed in blocks:
                if not closed:
                    yield path, line, "diagram" if language == "mermaid" else "code", "This code block has no end."
                elif language == "mermaid" and (problem := mermaid_problem(source)):
                    yield path, line, "diagram", problem
        for path in self.paths:
            text, problem = self.repo.text(path), None
            if re.search(r"\.mmd(\.txt)?$", path):
                problem = mermaid_problem(text)
            elif re.search(r"\.puml(\.txt)?$", path):
                starts, ends = (re.findall(rf"^\s*@{word}uml\b", text, re.M) for word in ("start", "end"))
                problem = None if len(starts) == len(ends) > 0 else "@startuml and @enduml do not match."
            elif re.search(r"\.drawio(\.txt)?$", path):
                try:
                    if ElementTree.fromstring(text).tag not in ("mxfile", "mxGraphModel"):
                        problem = "This is not a draw.io file."
                except ElementTree.ParseError as error:
                    problem = f"This is not valid XML: {error}"
            if problem:
                yield path, 1, "diagram", problem

    def check_comments(self):
        for path, _, prose, _ in self.markdown():
            if path.startswith(PLUGIN + "/"):
                for found in re.finditer(r"<!--", without_inline_code(prose)):
                    yield (path, line_of(prose, found.start()), "comment",
                           "Nobody sees an HTML comment. Write it as normal text, or remove it.")

    def check_words(self):
        for path in self.paths:
            if not path.startswith(PLUGIN + "/skills/") and path != README:
                continue
            if not path.endswith((".md", ".json", ".txt")) or path.startswith(CATALOG) and path.endswith(".json"):
                continue
            text = self.repo.text(path)
            for rule, (words, advice) in WORDS.items():
                if path != README or rule != "install":
                    for found in words.finditer(text):
                        yield path, line_of(text, found.start()), rule, f"{found[0].strip()!r}. {advice}"

    def report(self):
        places = {place for check in (self.check_links, self.check_paths, self.check_diagrams, self.check_comments,
                                      self.check_words) for place in check()}
        return sorted(places)

    def addresses(self):
        """Outside address -> the places that name it."""
        found = {}
        for path in self.paths:
            if not path.endswith((".md", ".json", ".html")):
                continue
            text = self.repo.text(path)
            if path.endswith(".md"):
                text = split_code(path, text)[0]
            elif path.endswith(".json") and path.startswith(PLUGIN):
                text = json.dumps(json.loads(text), ensure_ascii=False, indent=0)
            for match in ADDRESS.finditer(text):
                address = urldefrag(html.unescape(match[0]).rstrip(".,;:!?*"))[0]
                if not re.search(r"[{$…]|\.\.\.", address) and not NO_REAL_ADDRESS.fullmatch(host(address)):
                    found.setdefault(address, set()).add(path)
        return {address: sorted(found[address]) for address in sorted(found)}


def mermaid_problem(source):
    lines = source.strip().split("\n")
    if lines[0].strip() == "---":
        if "---" not in [line.strip() for line in lines[1:]]:
            return "The front matter of this Mermaid diagram has no end."
        lines = lines[[line.strip() for line in lines[1:]].index("---") + 2:]
    first = next((line.strip() for line in lines if line.strip() and not line.strip().startswith("%%")), "")
    if re.split(r"[\s;:]", first)[0] not in DIAGRAMS:
        return f"A Mermaid diagram starts with its type, but this one starts with {first[:40]!r}."
    return None


def folder_of(path):
    """The part of the repository that one lane works on."""
    parts = path.split("/")
    if path.startswith(CATALOG):
        return "/".join(parts[:5])
    if path.startswith(f"{LIBRARY}/architecture-design/specialists/"):
        return "/".join(parts[:6])
    return "/".join(parts[:4]) if path.startswith(LIBRARY + "/") else parts[0] if len(parts) > 1 else "."


def print_report(places):
    folders = {}
    for path, line, rule, message in places:
        folders.setdefault(folder_of(path), []).append(f"  {path}:{line} [{rule}] {message}")
    for folder, lines in sorted(folders.items()):
        print(f"{folder}: {len(lines)}", *lines, sep="\n")
    print(f"{len(places)} places in {len(folders)} folders")


def host(address):
    return (urlsplit(address).hostname or "").lower().removeprefix("www.")


def ask(address, timeout=20):
    """("ok", "gone" or "unknown", a short reason). Never more than one request for each address."""
    try:
        request = Request(address, headers={"User-Agent": "Mozilla/5.0 (compatible; link check)"})
        with urlopen(request, timeout=timeout) as answer:
            if answer.status != 200:
                return "unknown", f"answer {answer.status}"
            if host(answer.url) != host(address):
                return "unknown", f"now at {answer.url}"
            return "ok", ""
    except HTTPError as error:
        return "gone" if error.code in (404, 410) else "unknown", f"answer {error.code}"
    except (HTTPException, OSError, ValueError) as error:
        return "unknown", f"{type(error).__name__}: {error}"[:200]


def check_web(texts, ask=ask):
    addresses = texts.addresses()
    with ThreadPoolExecutor(8) as pool:
        answers = dict(zip(addresses, pool.map(ask, addresses)))
    for wanted in ("gone", "unknown"):
        for address, (result, reason) in answers.items():
            if result == wanted:
                print(f"- {wanted}: {address} ({reason}) in {', '.join(addresses[address][:3])}"
                      + (f" and {len(addresses[address]) - 3} more" if len(addresses[address]) > 3 else ""))
    count = {result: sum(answer[0] == result for answer in answers.values()) for result in ("ok", "gone", "unknown")}
    print(f"\n{len(answers)} outside links: {count['ok']} ok, {count['gone']} gone, {count['unknown']} unknown")
    return 1 if count["gone"] else 0


def main(arguments, root=ROOT):
    sys.stdout.reconfigure(errors="backslashreplace")
    web = arguments == ["--web"]
    if not web and any(argument.startswith("-") for argument in arguments):
        print(__doc__)
        return 2
    texts = Texts(Repo.load(root))
    if web:
        return check_web(texts)
    wanted = [Path(argument).resolve().relative_to(Path(root).resolve()).as_posix() for argument in arguments]
    for path in wanted:
        if path != "." and not texts.exists(path):
            print(f"There is no {path}")
            return 2
    places = [place for place in texts.report()
              if not wanted or any(path == "." or (place[0] + "/").startswith(path + "/") for path in wanted)]
    print_report(places)
    return 1 if places else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
