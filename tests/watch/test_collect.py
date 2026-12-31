"""Tests of tools/watch/collect.py and of its workflow. Nothing here uses the network."""

import contextlib
import io
import json
import re
import sys
import tempfile
import unittest
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools" / "watch"))

import collect  # noqa: E402

SOURCE = {"id": "one", "name": "One", "url": "https://one.example/feed", "why": "Test"}
OTHER = {"id": "two", "name": "Two", "url": "https://two.example/feed", "why": "Test"}
WORKFLOW = ROOT / ".github" / "workflows" / "watch.yml"


def rss(*items):
    return ("<?xml version='1.0'?><rss version='2.0'><channel><title>Feed</title>" + "".join(
        f"<item><guid>{name}</guid><title>{title}</title><link>{link}</link><pubDate>{date}</pubDate></item>"
        for name, title, link, date in items) + "</channel></rss>").encode()


A = ("a", "First", "https://one.example/a", "Mon, 28 Dec 2026 10:00:00 GMT")
B = ("b", "Second", "https://one.example/b", "Wed, 30 Dec 2026 10:00:00 GMT")
OLD = ("old", "Old", "https://one.example/old", "Fri, 02 Jan 2026 10:00:00 GMT")


def nights(*feeds, sources=(SOURCE,)):
    """Look once per feed, one day after the other. Returns the last two states and the last reports."""
    before = after = {"sources": {}, "news": []}
    for number, feed in enumerate(feeds):
        before = after
        after, reports = collect.look(list(sources), before, f"2026-12-{29 + number}", lambda source, feed=feed: (
            feed(source) if callable(feed) else feed))
    return before, after, reports


def broken(source):
    raise collect.Problem("cannot be reached")


class News(unittest.TestCase):
    def test_first_look_remembers_and_counts_nothing(self):
        _, after, reports = nights(rss(A, B))
        self.assertEqual((reports[0]["news"], after["news"]), ([], []))
        self.assertEqual(after["sources"]["one"], {"since": "2026-12-29", "seen": ["a", "b"]})

    def test_second_night_with_the_same_entries_changes_nothing(self):
        before, after, reports = nights(rss(A, B), rss(B, A))
        self.assertEqual(before, after)
        self.assertEqual(reports[0]["news"], [])

    def test_a_new_entry_is_news_once(self):
        before, after, _ = nights(rss(A), rss(B, A), rss(B, A))
        self.assertEqual(before, after)
        self.assertEqual(after["news"], [{"found": "2026-12-30", "source": "one", "title": "Second",
                                          "link": "https://one.example/b", "date": "2026-12-30"}])

    def test_an_old_entry_that_turns_up_is_no_news(self):
        _, after, _ = nights(rss(A), rss(A, OLD))
        self.assertEqual(after["news"], [])
        self.assertIn("old", after["sources"]["one"]["seen"])

    def test_an_entry_that_left_the_feed_is_not_new_when_it_comes_back(self):
        _, after, _ = nights(rss(A, B), rss(B), rss(A, B))
        self.assertEqual(after["news"], [])

    def test_a_new_source_does_not_flood_the_news(self):
        first, _ = collect.look([SOURCE], {"sources": {}, "news": []}, "2026-12-29", lambda source: rss(A))
        after, _ = collect.look([SOURCE, OTHER], first, "2026-12-30", lambda source: rss(A))
        self.assertEqual(after["news"], [])

    def test_the_memory_stays_limited_and_keeps_the_current_entries(self):
        many = [(f"n{i}", "T", "https://one.example/n", A[3]) for i in range(collect.MAX_SEEN - 1)]
        state = {"sources": {"one": {"since": "2026-12-28", "seen": [name for name, *_ in many]}}, "news": []}
        after, _ = collect.look([SOURCE], state, "2026-12-29", lambda source: rss(A, B))
        seen = after["sources"]["one"]["seen"]
        self.assertEqual((len(seen), seen[-2:]), (collect.MAX_SEEN, ["a", "b"]))


class Failures(unittest.TestCase):
    def test_failing_since_stays_the_first_day_and_ends(self):
        before, after, reports = nights(rss(A), broken, broken)
        self.assertEqual(before, after)
        self.assertEqual(after["sources"]["one"]["failing_since"], "2026-12-30")
        self.assertEqual(reports[0]["problem"], "cannot be reached")
        _, after, reports = nights(rss(A), broken, rss(A, B))
        self.assertNotIn("failing_since", after["sources"]["one"])
        self.assertEqual([entry["title"] for entry in reports[0]["news"]], ["Second"])

    def test_a_source_that_failed_from_the_start_gets_a_first_look_later(self):
        _, after, reports = nights(broken, rss(A, B))
        self.assertTrue(reports[0]["first"])
        self.assertEqual(after["news"], [])

    def test_one_failing_source_does_not_stop_the_others(self):
        _, after, _ = nights(lambda source: broken(source) if source is SOURCE else rss(A), sources=(SOURCE, OTHER))
        self.assertEqual(after["sources"]["two"]["seen"], ["a"])


class Feeds(unittest.TestCase):
    def read(self, text, source=SOURCE):
        return collect.read_feed(text.encode(), source)

    def test_atom(self):
        entries = self.read("<feed xmlns='http://www.w3.org/2005/Atom'><entry><id>tag:1</id><title>v1</title>"
                            "<link rel='self' href='https://one.example/self'/><link href='/v1'/>"
                            "<updated>2026-12-30T10:00:00Z</updated></entry></feed>")
        self.assertEqual(entries, {"tag:1": {"title": "v1", "link": "https://one.example/v1", "date": "2026-12-30"}})

    def test_what_is_refused(self):
        for text, words in (("<!DOCTYPE html><html></html>", "web page"),
                            ("<!DOCTYPE r [<!ENTITY a 'b'>]><rss><item><guid>&a;</guid></item></rss>",
                             "document type"),
                            ("<rss><channel>", "not a feed"), ("<html></html>", "not an RSS"),
                            ("<rss><channel></channel></rss>", "no entries")):
            with self.subTest(text), self.assertRaisesRegex(collect.Problem, words):
                self.read(text)

    def test_links_to_other_hosts_are_dropped(self):
        for link in ("https://evil.example/a", "http://one.example/a", "javascript:alert(1)",
                     "https://one.example@evil.example/", "https://me@one.example/", "https://one.example:8443/"):
            with self.subTest(link):
                self.assertEqual(collect.read_feed(rss(("a", "T", link, A[3])), SOURCE)["a"]["link"], "")
        more = {**SOURCE, "links": ["evil.example"]}
        self.assertTrue(collect.read_feed(rss(("a", "T", "https://evil.example/a", A[3])), more)["a"]["link"])

    def test_a_redirect_to_another_host_is_refused(self):
        handler = collect.SameHosts(collect.hosts(SOURCE))
        request = urllib.request.Request(SOURCE["url"])
        with self.assertRaisesRegex(collect.Problem, "another host"):
            handler.redirect_request(request, None, 302, "", {}, "https://evil.example/")
        self.assertIsNotNone(handler.redirect_request(request, None, 302, "", {}, "https://one.example/new"))

    def test_a_title_that_is_escaped_twice(self):
        entries = collect.read_feed(rss(("a", "Tips &amp;amp; Tactics", A[2], A[3])), SOURCE)
        self.assertEqual(entries["a"]["title"], "Tips & Tactics")

    def test_dates(self):
        for text, wanted in (("2026-12-30T23:59:00Z", "2026-12-30"), (B[3], "2026-12-30"), ("soon", None), ("", None)):
            with self.subTest(text):
                self.assertEqual(collect.day(text), wanted)


class Report(unittest.TestCase):
    def test_a_title_is_shown_as_text_and_not_as_markdown(self):
        nasty = "&lt;img src=x&gt; [click](https://evil.example) @someone `code` | cell\u202e " + "x" * 400
        _, after, reports = nights(rss(A), rss(A, ("n", nasty, "https://one.example/n", B[3])))
        self.assertLessEqual(len(after["news"][0]["title"]), collect.MAX_TEXT)
        self.assertNotIn("\u202e", after["news"][0]["title"])
        line = collect.write_report(reports, "2026-12-30").splitlines()[-1]
        for sign in ("<img", "](", "@", "`", "|"):
            self.assertNotIn(sign, line)
        self.assertTrue(line.endswith(" <https://one.example/n>"))

    def test_the_date_of_the_newest_entry_shows_a_dead_feed(self):
        _, _, reports = nights(rss(OLD))
        self.assertIn("| One | 0 | 0 | 2026-01-02 |", collect.write_report(reports, "2026-12-30"))


class Program(unittest.TestCase):
    def run_it(self, get, state=None):
        with tempfile.TemporaryDirectory() as folder:
            folder = Path(folder)
            (folder / "sources.json").write_text(json.dumps({"sources": [SOURCE]}), encoding="utf-8")
            if state is not None:
                (folder / "state.json").write_text(state, encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()) as errors:
                code = collect.main(["--sources", str(folder / "sources.json"), "--state", str(folder / "state.json"),
                                     "--out", str(folder / "new.json")], get, "2026-12-30")
            new = folder / "new.json"
            return code, out.getvalue() + errors.getvalue(), new.read_text(encoding="utf-8") if new.exists() else None

    def test_it_writes_only_when_something_changed(self):
        code, _, first = self.run_it(lambda source: rss(A))
        self.assertEqual(code, 0)
        self.assertEqual(self.run_it(lambda source: rss(A), first)[::2], (0, None))
        self.assertIn('"Second"', self.run_it(lambda source: rss(A, B), first)[2])

    def test_no_source_at_all_is_an_error_and_saves_nothing(self):
        self.assertEqual(self.run_it(broken)[::2], (1, None))

    def test_a_damaged_state_is_an_error_and_not_a_first_look(self):
        code, text, new = self.run_it(lambda source: rss(A), "{")
        self.assertEqual((code, new), (1, None))
        self.assertIn("damaged", text)


class RealFiles(unittest.TestCase):
    def test_the_list_of_sources(self):
        self.assertTrue(collect.load_sources(ROOT / "tools" / "watch" / "sources.json"))

    def test_mistakes_in_a_list_are_found(self):
        for sources in ([], [SOURCE, SOURCE], [{**SOURCE, "url": "http://one.example/"}], [{**SOURCE, "id": "A b"}],
                        [{**SOURCE, "extra": 1}], [{"id": "one"}]):
            with self.subTest(sources), tempfile.TemporaryDirectory() as folder:
                path = Path(folder, "sources.json")
                path.write_text(json.dumps({"sources": sources}), encoding="utf-8")
                with self.assertRaises(collect.Problem):
                    collect.load_sources(path)

    def test_the_workflow_has_no_secret_no_model_and_cannot_touch_pull_requests(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        self.assertEqual(problems(text), [])
        for fault in (text + "  x: ${{ secrets.TOKEN }}\n", text.replace("permissions: {}", "permissions: write-all"),
                      text.replace("contents: read", "contents: write"), text + "      pull-requests: write\n",
                      text.replace("HEAD:refs/heads/watch-state", "HEAD:refs/heads/main"),
                      text + "      - uses: actions/checkout@v7\n", text + "      - run: claude -p hello\n",
                      text + "      - run: gh pr merge 1\n"):
            with self.subTest(fault[-60:]):
                self.assertNotEqual(problems(fault), [])


def problems(text):
    """What must never be in the workflow of the first step."""
    code = re.sub(r"(^|\s)#.*", "", text)
    found = [word for word in (r"secrets\b", r"pull-requests:", r"write-all", r"\bclaude\b", r"anthropic", r"gh pr\b",
                               r"gh api\b", r"pull_request_target") if re.search(word, code, re.IGNORECASE)]
    if not re.search(r"^permissions: \{\}$", code, re.MULTILINE):
        found.append("no empty permissions at the top")
    collecting, _, saving = code.partition("\n  save:")
    if "contents: write" in collecting or code.count("contents: write") != 1:
        found.append("the job that reads the web can write")
    if "collect.py" in saving or re.findall(r"git push .*", code) != ["git push origin HEAD:refs/heads/watch-state"]:
        found.append("pushes to another branch, or reads the web with the right to write")
    found += [use for use in re.findall(r"uses: (\S+)", code) if not re.fullmatch(r"[\w/-]+@[0-9a-f]{40}", use)]
    return found


if __name__ == "__main__":
    unittest.main()
