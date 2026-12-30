"""Check the plugin folder and the two marketplace files before they ship.

Usage: python tools/check_package.py [repository folder]

Needs Python 3.10 or later and Git, nothing else. It judges the files that Git tracks, and new files that Git does
not ignore, with the content that is on disk. Exit code 0: no errors. 1: errors, one per line, with what to do.
"""

import json
import os
import posixpath
import re
import stat
import subprocess
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

PLUGIN = "plugins/archtopia"
CLAUDE_MANIFEST = f"{PLUGIN}/.claude-plugin/plugin.json"
CODEX_MANIFEST = f"{PLUGIN}/.codex-plugin/plugin.json"
ICON = f"{PLUGIN}/.claude-plugin/icon.png"
MARKETPLACES = (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json")
SKILLS = ("architecture-design", "architecture-readiness", "architecture-review")

MAX_FILES, WARN_FILES = 512, 450  # limit of the Claude directory, and a warning before it
MAX_BYTES = 256 * 1024  # each file except the icon has to be smaller
MAX_DESCRIPTION = 1024
MIN_README_WORDS = 40
# Windows allows 259 characters for a full path. An app unpacks the repository below a folder such as
# C:\Users\<20 characters>\.claude\plugins\marketplaces\archtopia\, about 70 characters. 160 leaves room for 99.
MAX_PATH = 160

SYMLINK, SUBMODULE, EXECUTABLE = "120000", "160000", "100755"
JUNK = {".ds_store", ".appledouble", ".spotlight-v100", ".trashes", ".fseventsd", "__macosx",
        "thumbs.db", "ehthumbs.db", "desktop.ini", "__pycache__"}
RESERVED = re.compile(r"(con|prn|aux|nul|conin\$|conout\$|(com|lpt)[0-9¹²³])\s*(\..*)?", re.I)
TEXT_SUFFIXES = (".md", ".txt", ".json", ".py", ".yml", ".yaml", ".toml", ".html", ".css", ".js", ".mjs", ".svg")
PLUGIN_ROOT = {".claude-plugin", ".codex-plugin", "skills", "README.md", "LICENSE"}
COMPONENT_FILES = {"hooks.json", ".mcp.json", "mcp.json", ".lsp.json", "lsp.json", ".app.json"}
COMPONENT_KEYS = {"hooks", "mcpservers", "lspservers", "commands", "agents", "apps", "monitors", "channels",
                  "outputstyles", "settings", "dependencies", "experimental"}
SEMVER = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-[0-9A-Za-z.-]+)?(\+[0-9A-Za-z.-]+)?")

SECRETS = {name: re.compile(pattern) for name, pattern in {
    "private key": r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY",
    "AWS access key": r"\b(?:AKIA|ASIA|ABIA|ACCA)[A-Z2-7]{16}\b",
    "AWS secret key": r"(?i:aws_?secret_?access_?key)[\"']?\s*[:=]\s*[\"']?[A-Za-z0-9/+]{40}(?![A-Za-z0-9/+])",
    "Azure storage key": r"AccountKey=[A-Za-z0-9+/]{80,}",
    "GitHub token": r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{22,})",
    "GitLab token": r"\bglpat-[\w-]{20,}",
    "Google key": r"\b(?:AIza[\w-]{35}|GOCSPX-[\w-]{28})",
    "Slack token": r"\bxox[abeoprs]-[\w-]{10,}|hooks\.slack\.com/services/T\w+/B\w+/\w+",
    "OpenAI or Anthropic key": r"(?<![\w-])sk-(?=[\w-]*\d)[\w-]{20,}",
    "Stripe key": r"\b[sr]k_(?:live|test)_[A-Za-z0-9]{16,}",
    "npm token": r"\bnpm_[A-Za-z0-9]{36}\b",
    "PyPI token": r"\bpypi-[\w-]{50,}",
    "Hugging Face token": r"\bhf_[A-Za-z0-9]{30,}",
    "JSON web token": r"\beyJ[\w-]{10,}\.eyJ[\w-]{10,}\.[\w-]{10,}",
    "password in a URL": r"\b[a-z][a-z0-9+.-]*://[^\s/:@\"'`<>{}$*]+:[^\s/@\"'`<>{}$*]+@",
}.items()}
EMAIL = re.compile(r"(?<![\w.+-])[\w.+-]+@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})\b")
# Domains that are reserved for examples, so nobody's address.
EXAMPLE_DOMAIN = re.compile(r"(.*\.)?(example\.(com|net|org)|example|invalid|test)", re.I)
PUBLIC_EMAILS = set()  # a public support address goes here, once there is one


class Repo:
    """The files to judge: `modes` maps each path, with forward slashes, to its Git file mode."""

    def __init__(self, root, modes):
        self.root, self.modes = Path(root), modes

    @classmethod
    def load(cls, root):
        def git(*args):
            result = subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True)
            return result.stdout.decode("utf-8", "surrogateescape")

        if git("rev-parse", "--show-prefix").strip():
            raise ValueError(f"{root} is inside a Git repository, but not its top folder")
        modes = {}
        # Python writes __pycache__ while the tests run. It counts only when it is committed.
        untracked = git("ls-files", "-z", "--others", "--exclude-standard", "--exclude=__pycache__/")
        for path in untracked.split("\0")[:-1]:
            modes[path.rstrip("/")] = cls.mode_on_disk(Path(root, path), path)
        for entry in git("ls-files", "-z", "--stage").split("\0")[:-1]:
            info, path = entry.split("\t", 1)
            modes[path] = info.split()[0]
        # A file that was deleted, but not yet in a commit, is not judged.
        return cls(root, {path: modes[path] for path in sorted(modes) if os.path.lexists(Path(root, path))})

    @staticmethod
    def mode_on_disk(file, path):
        if path.endswith("/"):  # Git lists a nested repository as a folder
            return SUBMODULE
        mode = file.lstat().st_mode
        return SYMLINK if stat.S_ISLNK(mode) else EXECUTABLE if mode & stat.S_IXUSR else "100644"

    def plugin(self):
        return [path for path in self.modes if path.startswith(PLUGIN + "/")]

    def read(self, path):
        if self.modes.get(path) in (None, SYMLINK, SUBMODULE):
            return b""
        try:
            return Path(self.root, path).read_bytes()
        except FileNotFoundError:
            return b""

    def text(self, path):
        return self.read(path).decode("utf-8", "replace")

    def is_text(self, path):
        if path.startswith(PLUGIN + "/"):
            return path != ICON
        return path.lower().endswith(TEXT_SUFFIXES) or b"\0" not in self.read(path)[:8192]

    def json(self, path):
        """The parsed file, or None. check_json reports why it does not parse."""
        try:
            return parse_json(self.text(path))
        except ValueError:
            return None


def parse_json(text):
    def unique(pairs):
        keys = [key for key, _ in pairs]
        if len(set(keys)) < len(keys):
            raise ValueError(f"duplicate key {next(key for key in keys if keys.count(key) > 1)!r}")
        return dict(pairs)

    def constant(name):
        raise ValueError(f"{name} is not JSON")

    return json.loads(text, object_pairs_hook=unique, parse_constant=constant)


# Each check yields (path, rule, message). The message says what is wrong and what to do.


def check_size(repo):
    count = len(repo.plugin())
    if count > MAX_FILES:
        yield PLUGIN, "file-count", f"{count} files, at most {MAX_FILES} are allowed. Merge or remove files."
    for path in repo.plugin():
        size = len(repo.read(path))
        if path != ICON and size >= MAX_BYTES:
            yield path, "file-size", f"{size} bytes, but each file has to be under {MAX_BYTES}. Split the file."


def check_types(repo):
    for path in repo.plugin():
        name, data = posixpath.basename(path), repo.read(path)
        if repo.modes[path] == SYMLINK:
            yield path, "symlink", "Symbolic links do not ship. Put a real file here, or point to the file in the text."
        elif repo.modes[path] == SUBMODULE:
            yield path, "submodule", "Submodules and nested repositories do not ship. Copy the files that are needed."
        elif data.startswith(b"version https://git-lfs.github.com/spec/"):
            yield path, "lfs", "This is a Git LFS pointer. Commit the file itself, without LFS."
        elif path == ICON:
            if not data.startswith(b"\x89PNG\r\n\x1a\n"):
                yield path, "file-type", "The icon is not a PNG image. Replace it with one."
        elif not (name.endswith((".md", ".txt", ".json")) or name == "LICENSE"):
            yield path, "file-type", ("Only .md, .txt, .json, LICENSE and the icon ship. "
                                      "Remove the file, or save a template as .txt.")
        if repo.modes[path] == EXECUTABLE:
            yield path, "executable", "No file may be executable. Run: git update-index --chmod=-x <file>"
        if data.startswith(b"#!"):
            yield path, "executable", "The file starts like a script (#!). The plugin holds no scripts. Remove it."


def check_components(repo):
    for entry in sorted({path.split("/")[2] for path in repo.plugin()} - PLUGIN_ROOT):
        yield f"{PLUGIN}/{entry}", "component", (
            f"Only {', '.join(sorted(PLUGIN_ROOT))} belong in the top folder of the plugin: no hooks, "
            "MCP or LSP servers, commands or agents. Move or remove it.")
    for path in repo.plugin():
        if posixpath.basename(path).lower() in COMPONENT_FILES:
            yield path, "component", "This name defines hooks or servers, which the plugin does not have. Remove it."


def check_names(repo):
    seen = {}
    for path in repo.modes:
        parts = path.split("/")
        for part in parts:
            if RESERVED.fullmatch(part):
                yield path, "name", f"Windows reserves the name {part!r}. Rename it."
            if re.search(r'[<>:"|?*\\\x00-\x1f\x7f]', part):
                yield path, "name", f"{part!r} has a character that Windows forbids. Rename it."
            elif path.startswith(PLUGIN + "/") and not re.fullmatch(r"[A-Za-z0-9._-]+", part.rstrip(". ")):
                yield path, "name", f"{part!r}: in the plugin use only letters, digits, dot, dash and underscore."
            if part.endswith((".", " ")):
                yield path, "name", f"{part!r} ends with a dot or a space, which Windows drops. Rename it."
            if part.lower() == ".gitattributes":
                yield path, "gitattributes", "This repository has no .gitattributes. Remove it, and commit LF instead."
        if any(part.lower() in JUNK or part.startswith("._") or part.endswith(("~", ".swp", ".pyc")) for part in parts):
            yield path, "junk", "A system, editor or cache file. Remove it, and add it to .gitignore."
        if len(path) > MAX_PATH:
            yield path, "path-length", (f"{len(path)} characters, at most {MAX_PATH}, so that the path still fits into "
                                        "the 259 characters of Windows below an install folder. Shorten a name.")
        for end in range(1, len(parts) + 1):
            prefix = "/".join(parts[:end])
            other = seen.setdefault(unicodedata.normalize("NFC", prefix).casefold(), prefix)
            if other != prefix:
                yield path, "name", f"Windows and macOS cannot tell {prefix!r} from {other!r}. Rename one of them."
                break


def check_text(repo):
    for path in repo.modes:
        data = repo.read(path)
        if not data or not repo.is_text(path):
            continue
        try:
            if "\0" in data.decode("utf-8"):
                yield path, "utf-8", "The file has NUL characters, so it is not text. Remove it, or save it as UTF-8."
        except UnicodeDecodeError as error:
            line = data[:error.start].count(b"\n") + 1
            yield path, "utf-8", f"Line {line} is not UTF-8. Save the file as UTF-8."
        if data.startswith(b"\xef\xbb\xbf"):
            yield path, "bom", "The file starts with a byte order mark. Save it as UTF-8 without BOM."
        if b"\r" in data:
            line = data[:data.index(b"\r")].count(b"\n") + 1
            yield path, "line-endings", (f"Line {line} has a carriage return. Save the file with LF. If Git made the "
                                         "change on checkout, run: git config core.autocrlf false")
        if not data.endswith(b"\n"):
            yield path, "final-newline", "The last line has no newline. Add one."


def check_json(repo):
    for path in [*MARKETPLACES, *repo.plugin()]:
        if path in repo.modes and path.endswith(".json"):
            try:
                parse_json(repo.text(path))
            except ValueError as error:
                yield path, "json", f"Not valid JSON: {error}. Correct it."


def parse_front_matter(text):
    """Read the two fields of a SKILL.md. It takes far less than YAML allows, so that every host reads the same."""
    block = re.match(r"---\n(.*?)\n---\n", text.replace("\r\n", "\n"), re.S)
    if not block:
        raise ValueError("the file has to start with a front matter block between two lines of ---")
    fields = {}
    for number, line in enumerate(block[1].split("\n"), 2):
        found = (re.fullmatch(r"(name): ([a-z0-9]+(?:-[a-z0-9]+)*)", line)
                 or re.fullmatch(r'(description): "((?:[^"\\]|\\["\\])+)"', line))
        if not found or not line.isprintable():
            raise ValueError(f'line {number} is neither `name: lower-case-name` nor `description: "one line"` in double '
                             'quotes, with \\" and \\\\ as the only escapes')
        if found[1] in fields:
            raise ValueError(f"line {number} repeats {found[1]!r}")
        fields[found[1]] = re.sub(r"\\(.)", r"\1", found[2])
    if len(fields) < 2:
        raise ValueError("both name and description are required")
    return fields


def check_skills(repo):
    expected = {f"{PLUGIN}/skills/{name}/SKILL.md": name for name in SKILLS}
    for path in repo.modes:
        in_scope = path.startswith(PLUGIN + "/") or "/" not in path
        if in_scope and path not in expected and posixpath.basename(path).lower() == "skill.md":
            yield path, "skill-files", ("Hosts would list this as one more skill, or hide the others. Rename it; "
                                        "a specialist uses instructions.md.")
    for path, name in expected.items():
        if path not in repo.modes:
            yield path, "skill-files", "This skill is missing. The plugin has exactly three."
            continue
        try:
            fields = parse_front_matter(repo.text(path))
        except ValueError as error:
            yield path, "front-matter", f"Not usable: {error}. Correct it."
            continue
        if fields["name"] != name:
            yield path, "front-matter", f"The name {fields['name']!r} differs from the folder {name!r}. Use the folder's."
        if len(fields["description"]) > MAX_DESCRIPTION:
            yield path, "front-matter", (f"The description has {len(fields['description'])} characters, at most "
                                         f"{MAX_DESCRIPTION} are allowed. Shorten it.")


def walk(value):
    """Every (key, value) pair inside a JSON value."""
    for key, child in value.items() if isinstance(value, dict) else enumerate(value) if isinstance(value, list) else ():
        yield key, child
        yield from walk(child)


def check_manifests(repo):
    manifests = {}
    for path in (CLAUDE_MANIFEST, CODEX_MANIFEST, *MARKETPLACES):
        if path not in repo.modes:
            yield path, "manifest", "The file is missing. Add it."
            continue
        manifests[path] = repo.json(path)
        if not isinstance(manifests[path], dict):
            yield path, "manifest", "The file has to hold one JSON object. Correct it."
            manifests[path] = {}
        base = PLUGIN if path.startswith(PLUGIN) else ""
        for key, value in walk(manifests[path]):
            if re.sub("[^a-z]", "", str(key).lower()) in COMPONENT_KEYS:
                yield path, "component", f"{key!r} defines something that runs or loads more. Remove it."
            if isinstance(value, str) and value.startswith("./"):
                target = posixpath.normpath(posixpath.join(base, value))
                if not any(file == target or file.startswith(target + "/") for file in repo.modes):
                    yield path, "manifest", f"{key!r} points to {value!r}, which does not exist. Correct the path."

    for path in (CLAUDE_MANIFEST, CODEX_MANIFEST):
        manifest = manifests.get(path)
        if manifest is None:
            continue
        if manifest.get("name") != "archtopia":
            yield path, "manifest", "'name' has to be 'archtopia'."
        if not SEMVER.fullmatch(str(manifest.get("version"))):
            yield path, "manifest", "'version' has to be a semantic version such as 1.0.0."
        author = manifest.get("author")
        for field, value in (("description", manifest.get("description")), ("license", manifest.get("license")),
                             ("author.name", author.get("name") if isinstance(author, dict) else None)):
            if not isinstance(value, str) or not value.strip():
                yield path, "manifest", f"{field!r} is missing or empty. Add it."
    versions = [manifests.get(path, {}).get("version") for path in (CLAUDE_MANIFEST, CODEX_MANIFEST)]
    if versions[0] != versions[1]:
        yield CODEX_MANIFEST, "manifest", (f"The version is {versions[1]!r}, but {versions[0]!r} in {CLAUDE_MANIFEST}. "
                                           "Use the same.")
    icon = manifests.get(CLAUDE_MANIFEST, {}).get("icon")
    if icon != "./" + posixpath.relpath(ICON, PLUGIN) or ICON not in repo.modes:
        yield CLAUDE_MANIFEST, "icon", f"'icon' has to name {ICON}, and the file has to be there."

    for path in MARKETPLACES:
        plugins = manifests.get(path, {}).get("plugins")
        entries = plugins if isinstance(plugins, list) else []
        sources = [entry.get("source") for entry in entries if isinstance(entry, dict) and entry.get("name") == "archtopia"]
        folders = [source.get("path") if isinstance(source, dict) else source for source in sources]
        if path in manifests and (len(entries) != 1 or folders != [f"./{PLUGIN}"]):
            yield path, "manifest", f"'plugins' has to hold one entry, 'archtopia', with the source './{PLUGIN}'."


def check_documents(repo):
    readme, license_file = f"{PLUGIN}/README.md", f"{PLUGIN}/LICENSE"
    prose = re.sub(r"^```.*?^```", "", repo.text(readme), flags=re.S | re.M)
    words = len(re.findall(r"\S*[^\W\d_]\S*", prose))
    if words < MIN_README_WORDS:
        yield readme, "readme", f"{words} words outside code, at least {MIN_README_WORDS} are needed. Say more."
    if not repo.read(license_file).strip():
        yield license_file, "license", "The license is missing or empty. Add it."


def check_paths(repo):
    for path in repo.plugin():
        if not repo.is_text(path):
            continue
        text = repo.text(path)
        # Anything with a ".." step, in prose, code or JSON; and links that are absolute.
        steps = [found for found in re.finditer(r"([^\s`'\"<>()\[\]{}|,;*]+)", text)
                 if "://" not in found[1] and re.search(r"(^|[/\\])\.\.[/\\]|[/\\]\.\.$", unquote(found[1]))]
        for found in steps + list(re.finditer(r"\]\(\s*<?((?:/|~|file:)[^)\s>]*)", text)):
            relative = unquote(found[1]).replace("\\", "/")
            target = posixpath.normpath(posixpath.join(posixpath.dirname(path), relative))
            if relative.startswith(("~", "file:")) or not (target + "/").startswith(PLUGIN + "/"):
                yield path, "outside-path", (f"Line {line_of(text, found.start())}: {found[1]!r} leads out of the plugin "
                                             "folder. Users get only that folder. Use a path inside it, or a full URL.")


def line_of(text, position):
    return text.count("\n", 0, position) + 1


def check_secrets(repo):
    for path in repo.modes:
        if not repo.is_text(path):
            continue
        text = repo.text(path)
        for name, pattern in SECRETS.items():
            for found in pattern.finditer(text):  # never print what was found: logs are public
                yield path, "secret", (f"Line {line_of(text, found.start())} looks like a credential ({name}). "
                                       "If it is real, revoke it first. Then remove it, also from examples.")
        if path.startswith(PLUGIN + "/"):
            for found in EMAIL.finditer(text):
                if not EXAMPLE_DOMAIN.fullmatch(found[1]) and found[0].lower() not in PUBLIC_EMAILS:
                    yield path, "email", (f"Line {line_of(text, found.start())} has an email address. Remove it, or use "
                                          "name@example.com. A public support address goes into PUBLIC_EMAILS.")


CHECKS = (check_size, check_types, check_components, check_names, check_text, check_json, check_skills,
          check_manifests, check_documents, check_paths, check_secrets)


def check_all(repo):
    return [problem for check in CHECKS for problem in check(repo)]


def main(arguments):
    sys.stdout.reconfigure(errors="backslashreplace")
    if len(arguments) > 1:
        print("Usage: python tools/check_package.py [repository folder]")
        return 1
    root = Path(arguments[0]) if arguments else Path(__file__).resolve().parent.parent
    try:
        repo = Repo.load(root)
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        detail = getattr(error, "stderr", None)
        print(f"ERROR cannot list the files: {detail.decode(errors='replace').strip() if detail else error}")
        return 1
    count, size = len(repo.plugin()), sum(len(repo.read(path)) for path in repo.plugin())
    print(f"{PLUGIN}: {count} files, {size / 1024:.0f} KiB")
    if WARN_FILES <= count <= MAX_FILES:
        print(f"WARNING {PLUGIN} [file-count] {count} files. The limit is {MAX_FILES}.")
    problems = check_all(repo)
    for path, rule, message in problems:
        print(f"ERROR {path} [{rule}] {message}")
    print(f"{len(problems)} errors" if problems else "OK")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
