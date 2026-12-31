"""Prove every package check with a deliberate fault in a temporary copy of the plugin."""

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import check_package as tool  # noqa: E402

PLUGIN = tool.PLUGIN
README = f"{PLUGIN}/README.md"
SKILL = f"{PLUGIN}/skills/architecture-design/SKILL.md"
REVIEW = f"{PLUGIN}/skills/architecture-review/SKILL.md"
CLAUDE, CODEX = tool.CLAUDE_MANIFEST, tool.CODEX_MANIFEST


class PackageTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name, "copy")
        for name in ("plugins", ".claude-plugin", ".agents"):
            shutil.copytree(ROOT / name, self.root / name)
        self.git("init", "--quiet")

    def git(self, *args, **options):
        return subprocess.run(["git", "-C", str(self.root), *args], check=True, capture_output=True, **options).stdout

    def write(self, path, content="text\n"):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))

    def append(self, path, content):
        self.write(path, (self.root / path).read_bytes() + content.encode("utf-8"))

    def change_json(self, path, change):
        data = json.loads((self.root / path).read_text(encoding="utf-8"))
        change(data)
        self.write(path, json.dumps(data, indent=2) + "\n")

    def problems(self):
        return tool.check_all(tool.Repo.load(self.root))

    def assert_fault(self, path, rule, words, problems=None):
        problems = self.problems() if problems is None else problems
        self.assertTrue(any(p == path and r == rule and words in m for p, r, m in problems),
                        f"expected {path} [{rule}] ...{words}..., got {problems}")

    def assert_only_fault(self, path, rule, words):
        problems = self.problems()
        self.assert_fault(path, rule, words, problems)
        self.assertEqual(len(problems), 1, problems)


class Untouched(PackageTest):
    def test_this_repository_passes(self):
        self.assertEqual(tool.check_all(tool.Repo.load(ROOT)), [])

    def test_the_copy_passes(self):
        self.assertEqual(self.problems(), [])


class CommandLine(PackageTest):
    def run_tool(self, *arguments):
        return subprocess.run([sys.executable, str(ROOT / "tools/check_package.py"), *map(str, arguments)],
                              capture_output=True, text=True, encoding="utf-8")

    def test_exit_0_with_count_and_size(self):
        result = self.run_tool(self.root)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertRegex(result.stdout, rf"{PLUGIN}: \d+ files, \d+ KiB\nOK")

    def test_exit_1_with_file_rule_and_message(self):
        self.append(README, "no newline")
        result = self.run_tool(self.root)
        self.assertEqual(result.returncode, 1)
        self.assertIn(f"ERROR {README} [final-newline] The last line has no newline. Add one.", result.stdout)

    def test_exit_1_when_the_files_cannot_be_listed(self):
        for folder in (self.root / "plugins", self.root / "missing"):
            result = self.run_tool(folder)
            self.assertEqual(result.returncode, 1)
            self.assertIn("ERROR cannot list the files", result.stdout)

    def test_warning_before_the_file_limit(self):
        for number in range(tool.WARN_FILES - len(tool.Repo.load(self.root).plugin())):
            self.write(f"{PLUGIN}/skills/extra/{number}.md")
        result = self.run_tool(self.root)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("WARNING", result.stdout)


class FilesAndTypes(PackageTest):
    def test_too_many_files(self):
        for number in range(tool.MAX_FILES):
            self.write(f"{PLUGIN}/skills/extra/{number}.md")
        self.assert_only_fault(PLUGIN, "file-count", "at most 512")

    def test_file_size(self):
        path = f"{PLUGIN}/skills/big.md"
        self.write(path, "x" * (tool.MAX_BYTES - 2) + "\n")
        self.assertEqual(self.problems(), [])
        self.append(path, "\n")
        self.assert_only_fault(path, "file-size", "under 262144")

    def test_file_types(self):
        for name in ("run.py", "run.sh", "diagram.mmd", "photo.png", "tool.exe", "noextension"):
            with self.subTest(name):
                self.write(f"{PLUGIN}/skills/{name}")
                self.assert_fault(f"{PLUGIN}/skills/{name}", "file-type", "Only .md, .txt, .json")

    def test_icon_that_is_not_a_png(self):
        self.write(tool.ICON, b"GIF89a")
        self.assert_only_fault(tool.ICON, "file-type", "not a PNG")

    def test_script_inside_a_text_file(self):
        self.write(f"{PLUGIN}/skills/run.txt", "#!/bin/sh\n")
        self.assert_only_fault(f"{PLUGIN}/skills/run.txt", "executable", "starts like a script")

    def test_modes_from_the_git_index(self):
        # Set in the index, because Windows has no executable bit and often no right to create a symbolic link.
        blob = self.git("hash-object", "-w", "--stdin", input=b"README.md").decode().strip()
        self.git("add", "--all")
        self.git("update-index", "--chmod=+x", README)
        for mode, name, rule in (("120000", "link.md", "symlink"), ("160000", "module", "submodule")):
            self.write(f"{PLUGIN}/skills/{name}", "README.md\n")
            self.git("update-index", "--add", "--cacheinfo", f"{mode},{blob},{PLUGIN}/skills/{name}")
        problems = self.problems()
        self.assert_fault(README, "executable", "chmod=-x", problems)
        self.assert_fault(f"{PLUGIN}/skills/link.md", "symlink", "do not ship", problems)
        self.assert_fault(f"{PLUGIN}/skills/module", "submodule", "do not ship", problems)
        self.assertEqual(len(problems), 3, problems)

    def test_nested_repository(self):
        nested = self.root / PLUGIN / "skills" / "nested"
        subprocess.run(["git", "init", "--quiet", str(nested)], check=True, capture_output=True)
        self.write(f"{PLUGIN}/skills/nested/a.md")
        subprocess.run(["git", "-C", str(nested), "add", "a.md"], check=True, capture_output=True)
        self.assert_fault(f"{PLUGIN}/skills/nested", "submodule", "do not ship")

    def test_lfs_pointer(self):
        pointer = "version https://git-lfs.github.com/spec/v1\noid sha256:0\nsize 1\n"
        for path in (tool.ICON, f"{PLUGIN}/skills/big.md"):
            with self.subTest(path):
                self.write(path, pointer)
                self.assert_fault(path, "lfs", "Commit the file itself")

    def test_components_as_files(self):
        for path, entry in (("hooks/a.json", "hooks"), (".mcp.json", ".mcp.json"), (".lsp.json", ".lsp.json"),
                            ("commands/a.md", "commands"), ("agents/a.md", "agents")):
            with self.subTest(path):
                self.write(f"{PLUGIN}/{path}", "{}\n")
                self.assert_fault(f"{PLUGIN}/{entry}", "component", "top folder of the plugin")
        self.write(f"{PLUGIN}/skills/architecture-design/hooks.json", "{}\n")
        self.assert_fault(f"{PLUGIN}/skills/architecture-design/hooks.json", "component", "hooks or servers")


class Names(PackageTest):
    # Windows cannot create most of these files, so the check gets the names without files, on every system.
    def check(self, *paths):
        return list(tool.check_names(tool.Repo(self.root, dict.fromkeys(paths, "100644"))))

    def test_faults(self):
        long = "docs/" + "x" * (tool.MAX_PATH - 5 - 3)
        self.assertEqual(self.check(README, "docs/con-text.md", "docs/a b.md", long + ".md"), [])
        for path, rule, words in (
            ("docs/aux.md", "name", "Windows reserves"),
            ("docs/COM1", "name", "Windows reserves"),
            ("nul/a.md", "name", "Windows reserves"),
            ("docs/a:b.md", "name", "Windows forbids"),
            ("docs/a\\b.md", "name", "Windows forbids"),
            ("docs/a\tb.md", "name", "Windows forbids"),
            ("docs/a.", "name", "ends with a dot or a space"),
            ("docs /a.md", "name", "ends with a dot or a space"),
            (f"{PLUGIN}/skills/a b.md", "name", "use only letters"),
            (f"{PLUGIN}/skills/é.md", "name", "use only letters"),
            (long + "x.md", "path-length", "161 characters, at most 160"),
            (".gitattributes", "gitattributes", "Remove it"),
            ("docs/deep/.gitattributes", "gitattributes", "Remove it"),
            (f"{PLUGIN}/.DS_Store", "junk", "cache file"),
            ("docs/Thumbs.db", "junk", "cache file"),
            ("docs/._a.md", "junk", "cache file"),
            ("tools/__pycache__/a.pyc", "junk", "cache file"),
        ):
            with self.subTest(path):
                self.assert_fault(path, rule, words, self.check(path))

    def test_names_that_differ_only_in_case(self):
        for first, second in (("docs/A.md", "docs/a.md"), ("Docs/a.md", "docs/b.md"), ("é.md", "e\u0301.md")):
            with self.subTest(second):
                self.assert_fault(second, "name", "cannot tell", self.check(first, second))


class Texts(PackageTest):
    def test_encoding_and_line_ends(self):
        path = "docs/new.md"
        for content, rule, words in (
            (b"a\nb\xff\n", "utf-8", "Line 2 is not UTF-8"),
            ("a\n".encode("utf-16-le"), "utf-8", "NUL characters"),
            (b"\xef\xbb\xbfa\n", "bom", "without BOM"),
            (b"a\nb\r\n", "line-endings", "Line 2 has a carriage return"),
            (b"a\rb\n", "line-endings", "Line 1 has a carriage return"),
            (b"a", "final-newline", "no newline"),
        ):
            for place in (path, f"{PLUGIN}/skills/new.md"):
                with self.subTest(rule=rule, place=place):
                    self.write(path)
                    self.write(place, content)
                    self.assert_fault(place, rule, words)

    def test_binary_files_outside_the_plugin_are_left_alone(self):
        self.write("docs/picture.jpg", b"\xff\xd8\0\r\n\xff")
        self.assertEqual(self.problems(), [])

    def test_json(self):
        path = f"{PLUGIN}/skills/architecture-design/new.json"
        for content, words in (('{"a": 1,}\n', "Not valid JSON"), ('{"a": {"b": 1, "b": 2}}\n', "duplicate key 'b'"),
                               ('{"a": NaN}\n', "NaN is not JSON")):
            with self.subTest(content):
                self.write(path, content)
                self.assert_only_fault(path, "json", words)
        self.write(tool.MARKETPLACES[1], "{\n")
        self.assert_fault(tool.MARKETPLACES[1], "json", "Not valid JSON")


class Skills(PackageTest):
    def test_missing_skill(self):
        (self.root / REVIEW).unlink()
        self.assert_only_fault(REVIEW, "skill-files", "missing")

    def test_extra_skill(self):
        for path in ("SKILL.md", f"{PLUGIN}/skills/fourth/SKILL.md",
                     f"{PLUGIN}/skills/architecture-design/specialists/arch-security/skill.md"):
            with self.subTest(path):
                self.write(path)
                self.assert_fault(path, "skill-files", "one more skill")
        self.write("tests/evals/SKILL.md")
        self.assertNotIn("tests/evals/SKILL.md", [path for path, _, _ in self.problems()])

    def test_front_matter(self):
        good = '---\nname: architecture-design\ndescription: "Say \\"hi\\": now"\n---\n'
        self.write(SKILL, good)
        self.assertEqual(self.problems(), [])
        for old, new, words in (
            ("---\nname", "name", "has to start with"),
            ('now"\n---\n', 'now"\n', "has to start with"),
            ("name: architecture-design\n", "", "both name and description"),
            ("name: architecture-design", "name: architecture-review", "differs from the folder"),
            ("name: architecture-design\n", "name: architecture-design\nname: architecture-design\n", "repeats 'name'"),
            ("name: architecture-design", "name: [architecture-design]", "line 2 is neither"),
            ('"Say \\"hi\\": now"', "Say: now", "line 3 is neither"),
            ('"Say \\"hi\\": now"', "'Say'", "line 3 is neither"),
            ('"Say \\"hi\\": now"', '"Say "hi""', "line 3 is neither"),
            ('"Say \\"hi\\": now"', '"Say \\n"', "line 3 is neither"),
            ('"Say \\"hi\\": now"', '"Say\n  now"', "line 3 is neither"),
            ('"Say \\"hi\\": now"', '""', "line 3 is neither"),
            ('now"\n', 'now"\nhooks: {}\n', "line 4 is neither"),
            ("Say", "x" * tool.MAX_DESCRIPTION, "at most 1024"),
        ):
            with self.subTest(new[:40]):
                self.assertIn(old, good)
                self.write(SKILL, good.replace(old, new, 1))
                self.assert_only_fault(SKILL, "front-matter", words)

    def test_longest_description(self):
        self.write(SKILL, f'---\nname: architecture-design\ndescription: "{"x" * tool.MAX_DESCRIPTION}"\n---\n')
        self.assertEqual(self.problems(), [])


class Manifests(PackageTest):
    def test_fields(self):
        for path in (CLAUDE, CODEX):
            original = (self.root / path).read_bytes()
            for change, words in (
                ({"name": "other"}, "'name' has to be"),
                ({"version": "1.0"}, "semantic version"),
                ({"version": None}, "semantic version"),
                ({"version": "9.9.9"}, "Use the same"),
                ({"description": " "}, "'description' is missing"),
                ({"author": "Somebody"}, "'author.name' is missing"),
                ({"license": None}, "'license' is missing"),
                ({"extra": "./missing/"}, "'./missing/', which does not exist"),
            ):
                with self.subTest(path=path, change=change):
                    self.write(path, original)
                    self.change_json(path, lambda data: data.update(change))
                    self.assert_fault(CODEX if "version" in change and words == "Use the same" else path,
                                      "manifest", words)
            self.write(path, original)

    def test_missing_or_wrong_file(self):
        for path in (CLAUDE, CODEX, *tool.MARKETPLACES):
            with self.subTest(path):
                self.write(path, "[]\n")
                self.assert_fault(path, "manifest", "one JSON object")
                (self.root / path).unlink()
                self.assert_fault(path, "manifest", "The file is missing")

    def test_components_in_a_manifest(self):
        for path in (CLAUDE, CODEX):
            for key in ("hooks", "mcpServers", "lspServers", "commands", "agents", "mcp_servers"):
                with self.subTest(path=path, key=key):
                    self.change_json(path, lambda data: data.update({key: {}}))
                    self.assert_fault(path, "component", repr(key))
        self.change_json(tool.MARKETPLACES[0], lambda data: data["plugins"][0].update(hooks={}))
        self.assert_fault(tool.MARKETPLACES[0], "component", "'hooks'")

    def test_marketplace_source(self):
        for path in tool.MARKETPLACES:
            with self.subTest(path):
                original = (self.root / path).read_bytes()
                text = original.decode().replace(f"./{PLUGIN}", "./plugins/other")
                self.write(path, text)
                self.assert_fault(path, "manifest", "does not exist")
                self.assert_fault(path, "manifest", "has to hold one entry")
                self.write(path, original)
                self.change_json(path, lambda data: data["plugins"].append(data["plugins"][0]))
                self.assert_only_fault(path, "manifest", "has to hold one entry")
                self.write(path, original)

    def test_icon(self):
        icon = (self.root / tool.ICON).read_bytes()
        (self.root / tool.ICON).unlink()
        self.assert_fault(CLAUDE, "icon", "has to be there")
        self.write(tool.ICON, icon)
        self.change_json(CLAUDE, lambda data: data.pop("icon"))
        self.assert_only_fault(CLAUDE, "icon", "has to name")


class Documents(PackageTest):
    def test_short_readme(self):
        self.write(README, "word " * 39 + "\n```text\n" + "code " * 40 + "\n```\n")
        self.assert_only_fault(README, "readme", "39 words outside code, at least 40")
        (self.root / README).unlink()
        self.assert_only_fault(README, "readme", "0 words")

    def test_license(self):
        self.write(f"{PLUGIN}/LICENSE", "\n")
        self.assert_only_fault(f"{PLUGIN}/LICENSE", "license", "missing or empty")

    def test_paths_out_of_the_plugin(self):
        inside = ("[a](../architecture-design/SKILL.md) `../../README.md` ./a and 1..2 or ... and "
                  "https://example.com/a/../../../../b and [b](https://example.com/)\n")
        original = (self.root / REVIEW).read_bytes()
        self.append(REVIEW, inside)
        self.assertEqual(self.problems(), [])
        for text in ("[a](../../../../README.md)", "`../../../other/`", "see ../../../../docs.", "[a]: ../../../x.md",
                     "a/../../../../x", "..\\..\\..\\x", "%2e%2e/%2e%2e/%2e%2e/x", "[a](/etc/hosts)", "[a](~/x.md)",
                     "[a](file:///x.md)"):
            with self.subTest(text):
                self.write(REVIEW, original)
                self.append(REVIEW, text + "\n")
                self.assert_only_fault(REVIEW, "outside-path", "leads out of the plugin folder")

    def test_path_out_of_the_plugin_in_json(self):
        path = f"{PLUGIN}/skills/architecture-design/new.json"
        self.write(path, '{"$ref": "../../../../tools/a.json"}\n')
        self.assert_only_fault(path, "outside-path", "Line 1")


class Secrets(PackageTest):
    # Put together at run time, so that no file of this repository looks like it holds a credential.
    SAMPLES = {
        "private key": "-----BEGIN " + "RSA PRIVATE " + "KEY-----",
        "AWS access key": "AK" + "IA" + "ABCDEFGH" * 2,
        "AWS secret key": "aws_secret_" + "access_key = " + "aB3/" * 10,
        "Azure storage key": "Account" + "Key=" + "aB3+" * 21 + "==",
        "GitHub token": "gh" + "p_" + "aB3" * 12,
        "GitLab token": "gl" + "pat-" + "aB3-_" * 4,
        "Google key": "AI" + "za" + "aB3_-" * 7,
        "Slack token": "xo" + "xb-" + "123456789012-abc",
        "OpenAI or Anthropic key": "sk" + "-ant-api03-" + "aB3" * 10,
        "Stripe key": "sk" + "_live_" + "aB3" * 8,
        "npm token": "np" + "m_" + "aB3" * 12,
        "PyPI token": "py" + "pi-" + "aB3" * 20,
        "Hugging Face token": "h" + "f_" + "aB3" * 11,
        "JSON web token": ".".join(("ey" + "J" + "aB3" * 5, "ey" + "J" + "aB3" * 5, "aB3" * 5)),
        "password in a URL": "postgres:/" + "/admin:" + "hunter2" + "@db.internal/x",
    }

    def test_every_pattern_has_a_sample(self):
        self.assertEqual(set(self.SAMPLES), set(tool.SECRETS))

    def test_credentials_anywhere_in_the_repository(self):
        for name, sample in self.SAMPLES.items():
            for path in ("docs/new.yml", f"{PLUGIN}/skills/new.md"):
                with self.subTest(name=name, path=path):
                    self.write("docs/new.yml")
                    self.write(path, f"first line\nvalue: {sample}\n")
                    self.assert_fault(path, "secret", f"Line 2 looks like a credential ({name})")
                    self.assertNotIn(sample, str(self.problems()))
                    (self.root / path).unlink()

    def test_placeholders_pass(self):
        self.write("docs/new.md", "https://<user>:<password>@host https://${USER}:${KEY}@host risk-based-approach-to-2030\n")
        self.assertEqual(self.problems(), [])

    def test_email_in_the_plugin(self):
        address = "somebody" + "@" + "mail.archtopia.dev"
        self.write("docs/new.md", address + "\n")
        self.append(README, "test@example.com calm@1.2.3\n")
        self.assertEqual(self.problems(), [])
        self.append(README, address + "\n")
        self.assert_only_fault(README, "email", "has an email address")


if __name__ == "__main__":
    unittest.main()
