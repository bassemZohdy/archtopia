"""Prove every text check with a deliberate fault, in a small repository made for the test. No model, no web."""

import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from threading import Thread
from unittest import mock

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import check_text as tool  # noqa: E402

DESIGN = f"{tool.LIBRARY}/architecture-design"
SKILL, API = f"{DESIGN}/SKILL.md", f"{DESIGN}/specialists/arch-api"
GOOD = {
    "README.md": "# Start\n\nSee [the skill](plugins/archtopia/README.md#how-to-use-it) and [here](#start).\n",
    tool.README: "# Archtopia\n\n## How to use it\n\n    npx skills add someone/something\n",
    SKILL: "# Design\n\nRead `framework/records.md` and `specialists/arch-api/instructions.md`.\n\n"
           "```html\n<!-- an example -->\n```\n\n```mermaid\n---\ntitle: x\n---\n%% note\nflowchart LR\n  a --> b\n```\n",
    f"{DESIGN}/framework/records.md": "# Records\n\n## Same\n\n## Same\n\n[second](#same-1)\n",
    f"{API}/instructions.md": "# API\n\nUse `references/style.md`, `../../framework/records.md` and "
                              "`assets/<name>.md`. HashiCorp Vault is a product. Write `<!--` only in code.\n",
    f"{API}/references/style.md": "# Style (2)\n\n[Back](../instructions.md \"title\") [x](style.md#style-2)\n",
    f"{API}/assets/c4.mmd.txt": "C4Context\n  title x\n",
    f"{API}/assets/c4.puml.txt": "@startuml\n@enduml\n",
    f"{API}/assets/c4.drawio.txt": "<mxfile/>\n",
}


class RepositoryTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()
        subprocess.run(["git", "init", "--quiet", str(self.root)], check=True)
        for path, text in GOOD.items():
            self.write(path, text)

    def write(self, path, text):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(text.encode("utf-8"))

    def places(self):
        return [place[:3] for place in tool.Texts(tool.Repo.load(self.root)).report()]

    def run_main(self, *arguments):
        output = io.TextIOWrapper(io.BytesIO(), encoding="utf-8")
        with contextlib.redirect_stdout(output):
            code = tool.main(list(arguments), self.root)
            output.flush()
        return code, output.buffer.getvalue().decode("utf-8").replace("\r\n", "\n")

    def assert_found(self, path, text, rule, line=None):
        """Add a fault at the end of a file. The check has to find it there, and nothing else."""
        whole = GOOD.get(path, "") + text
        self.write(path, whole)
        found = self.places()
        self.assertEqual({place[2] for place in found}, {rule}, found)
        self.assertEqual({place[:2] for place in found}, {(path, line or whole.count("\n"))})
        self.write(path, GOOD.get(path, "# Nothing\n"))


class TextTest(RepositoryTest):
    def test_good_texts(self):
        self.assertEqual(self.places(), [])

    def test_links(self):
        for link in ("[a](nowhere.md)", "[a](framework/records.md#none)", "[a](#none)", "[a](../../../../../x.md)",
                     "[a](<two words.md>)", "[a](nowhere(1).md)", "![a](picture.png)", "[a](framework/records.md#same-2)"):
            with self.subTest(link):
                self.assert_found(SKILL, link + "\n", "link")
        self.assert_found("docs/notes.md", "# Notes\n\n[a](README.md)\n", "link")

    def test_links_that_are_no_faults(self):
        self.write(SKILL, "[a](https://nowhere.example) [b](mailto:x@example.com) `[c](none.md)`\n\n~~~\n[d](none.md)\n~~~\n")
        self.assertEqual(self.places(), [])
        self.write("tests/evals/case.md", "[a](none.md)\n")
        self.assertEqual(self.places(), [])

    def test_paths_in_code_style(self):
        for path in ("references/none.md", "framework/none.json", "../nobody/SKILL.md", "assets/"):
            with self.subTest(path):
                self.assert_found(SKILL, f"`{path}`\n", "path")
        self.assert_found(f"{API}/instructions.md", "`framework/records.md`\n", "path")  # not below the specialist

    def test_diagrams(self):
        for source in ("a --> b", "flowcharts LR", "%% only a note", "---\ntitle: x\nflowchart LR"):
            with self.subTest(source):
                lines = GOOD[SKILL].count("\n") + 1
                self.assert_found(SKILL, f"```mermaid\n{source}\n```\n", "diagram", lines)
        self.assert_found(SKILL, "```mermaid\nflowchart LR\n", "diagram", GOOD[SKILL].count("\n") + 1)
        self.assert_found(SKILL, "```json\n{}\n", "code", GOOD[SKILL].count("\n") + 1)
        self.assert_found(f"{API}/assets/new.mmd.txt", "a --> b\n", "diagram")
        self.write(f"{API}/assets/new.mmd.txt", "pie\n")
        self.assert_found(f"{API}/assets/new.puml.txt", "@startuml\n", "diagram")
        self.write(f"{API}/assets/new.puml.txt", "@startuml\n@enduml\n")
        for text in ("<mxfile>\n", "<svg/>\n"):
            self.assert_found(f"{API}/assets/new.drawio.txt", text, "diagram")

    def test_comments(self):
        self.assert_found(SKILL, "Text <!-- do this -->\n", "comment")
        self.write("docs/notes.md", "<!-- not in the plugin -->\n")
        self.assertEqual(self.places(), [])

    def test_words(self):
        for rule, texts in {
            "install": ("npx @redocly/cli build", "Run `npm ci`.", "pip install x", "curl -s https://a.example", "docker run x"),
            "script": ("Run scripts/check.py first.", "tool.mjs", "the package builder", "run.sh"),
            "old-name": ("Ask arch-orchestrator.", "(arch-review)", "`arch-evaluate`", "arch-clam", "calm-common"),
            "dropped-file": ("package-catalog.json", "the review-catalog", "awesome-architecture.md"),
            "hash": ("the subject hash", "`state_hash`", "SHA-256", "Hash the file", "before/after hashes"),
            "placeholder": ("LAYOUT-TEST: red-fox", "This skill is a placeholder.", "Placeholder for the test."),
        }.items():
            for text in texts:
                with self.subTest(text):
                    self.assert_found(SKILL, text + "\n", rule)
        self.assert_found(f"{API}/assets/record.json", '{"subject_hash": ""}\n', "hash")
        self.assert_found(tool.README, "Ask arch-orchestrator.\n", "old-name")

    def test_words_that_are_no_faults(self):
        self.write(SKILL, "Node.js and Next.js, arch-reverse, my-arch-review-board, HashiCorp, Docker containers, "
                          "a transaction script, `npx`, go to the store, architecture-review\n")
        self.write(f"{tool.CATALOG}standards/x.standard.json", '{"a": "sha256"}\n')
        self.write("docs/plan.md", "Run tools/check.py after npm ci. The hash of arch-clam.\n")
        self.assertEqual(self.places(), [])

    def test_report_sorts_by_folder_and_blocks(self):
        self.assertEqual(self.run_main()[0], 0)
        self.write(SKILL, "arch-clam\n")
        self.write(f"{API}/references/style.md", "SHA-256\n\n[a](none.md)\n")
        self.write(f"{tool.CATALOG}index.md", "LAYOUT-TEST\n")
        code, output = self.run_main()
        self.assertEqual(code, 1)
        for line in (f"{DESIGN}: 1", f"{API}: 2", f"{DESIGN}/catalog: 1", "4 places in 3 folders"):
            self.assertIn(line, output.split("\n"))
        code, output = self.run_main(str(self.root / API))
        self.assertEqual((code, output.split("\n")[0], output.split("\n")[-2]), (1, f"{API}: 2", "2 places in 1 folders"))
        self.assertEqual(self.run_main(str(self.root / DESIGN / "framework"))[0], 0)
        self.assertEqual(self.run_main(str(self.root / "none"))[0], 2)
        self.assertEqual(self.run_main("--blok")[0], 2)

    def test_the_repository_itself_has_no_open_place(self):
        texts = tool.Texts(tool.Repo.load(ROOT))
        self.assertGreater(len(texts.addresses()), 20)
        self.assertEqual([f"{path}:{line} [{rule}] {message}" for path, line, rule, message in texts.report()], [])


class Answers(BaseHTTPRequestHandler):
    seen = []

    def do_GET(self):
        self.seen.append(self.path)
        code = {"/gone": 410, "/missing": 404, "/blocked": 403, "/busy": 429, "/empty": 204, "/moved": 302}.get(self.path, 200)
        self.send_response(code)
        if self.path == "/moved":
            self.send_header("Location", f"http://localhost:{self.server.server_port}/")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *_):
        pass


class WebTest(RepositoryTest):
    """The outside links, with a server on this computer."""

    def setUp(self):
        super().setUp()
        self.server = HTTPServer(("127.0.0.1", 0), Answers)
        Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.address = f"http://127.0.0.1:{self.server.server_port}"
        # A proxy must not see requests to this computer.
        patch = mock.patch.dict("os.environ", {"no_proxy": "127.0.0.1,localhost", "NO_PROXY": "127.0.0.1,localhost"})
        patch.start()
        self.addCleanup(patch.stop)

    def test_answers(self):
        for path, wanted in {"/": "ok", "/gone": "gone", "/missing": "gone", "/blocked": "unknown", "/busy": "unknown",
                             "/empty": "unknown", "/moved": "unknown"}.items():
            with self.subTest(path):
                self.assertEqual(tool.ask(self.address + path)[0], wanted)
        self.assertEqual(tool.ask("http://127.0.0.1:9/")[0], "unknown")

    def test_addresses(self):
        self.write("docs/a.md", "[a](https://a.dev/x#part), <https://b.dev/y>. https://c.dev/z_(2). https://a.dev/x\n\n"
                                "`https://d.dev` https://api.example.com/v1 http://localhost:80 https://e.dev/{id}\n\n"
                                "```\nhttps://f.dev\n```\n")
        self.write(f"{tool.CATALOG}controls/x.requirement.json", '{"$comment": "A: https://g.dev/1; B: https://h.dev/2"}\n')
        self.assertEqual(list(tool.Texts(tool.Repo.load(self.root)).addresses()), [
            "https://a.dev/x", "https://b.dev/y", "https://c.dev/z_(2)", "https://d.dev", "https://g.dev/1", "https://h.dev/2"])

    def test_only_a_page_that_is_gone_fails(self):
        self.write("docs/a.md", "https://a.dev/ https://b.dev/\n")
        texts = tool.Texts(tool.Repo.load(self.root))
        for second, code in ((("unknown", "answer 403"), 0), (("gone", "answer 404"), 1)):
            answers = {"https://a.dev/": ("ok", ""), "https://b.dev/": second}
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(tool.check_web(texts, answers.get), code)
            self.assertIn(f"- {second[0]}: https://b.dev/ ({second[1]}) in docs/a.md", output.getvalue())


if __name__ == "__main__":
    unittest.main()
