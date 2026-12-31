"""Look for new entries in the sources of sources.json. No model, no login, nothing to install.

Usage: python tools/watch/collect.py [--state FILE] [--out FILE] [--sources FILE]

--state  what earlier nights saw. Without it, or when the file is missing, this is a first look: everything is
         remembered and nothing counts as news.
--out    where to write the new state. It is written only when something has changed.

Text from a source is data: it is cleaned, shortened and stored, and never followed. The report goes to standard output,
as Markdown. Exit code 0: done, also when single sources failed. 1: no source could be read, or a mistake in a file.
"""

import argparse
import datetime
import html
import json
import re
import sys
import unicodedata
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import urljoin, urlsplit

HERE = Path(__file__).resolve().parent
AGENT = "source-watch/1.0"
MAX_BYTES = 8 * 1024 * 1024
MAX_ENTRIES = 1000  # per source and night
MAX_TEXT = 200
MAX_SEEN = 3000  # per source
MAX_NEWS = 2000  # in the state, over all sources
RECENT_DAYS = 30  # an older entry that turns up is remembered, but it is no news
TIMEOUT = 30


class Problem(Exception):
    """A source or a file that cannot be used, in words for a person."""


# Sources.

def load_sources(path):
    try:
        sources = json.loads(Path(path).read_text(encoding="utf-8"))["sources"]
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise Problem(f"{path}: cannot be read as a list of sources ({type(error).__name__})") from None
    names = set()
    for source in sources:
        if set(source) - {"id", "name", "url", "links", "why"} or not {"id", "name", "url", "why"} <= set(source):
            raise Problem(f"{path}: each source needs id, name, url and why, and may have links: {source}")
        if not re.fullmatch(r"[a-z0-9-]+", source["id"]) or source["id"] in names:
            raise Problem(f"{path}: the id {source['id']!r} is used twice, or has other signs than a-z, 0-9 and -")
        if urlsplit(source["url"]).scheme != "https":
            raise Problem(f"{path}: {source['id']} needs an https address")
        names.add(source["id"])
    if not sources:
        raise Problem(f"{path}: no sources")
    return sources


def hosts(source):
    """The hosts that this source may send us to and link to: its own, and those under links."""
    return {urlsplit(source["url"]).hostname, *source.get("links", [])}


def allowed(address, names):
    parts = urlsplit(address)
    return parts.scheme == "https" and parts.hostname in names and parts.port in (None, 443) and not parts.username


class SameHosts(urllib.request.HTTPRedirectHandler):
    def __init__(self, names):
        self.names = names

    def redirect_request(self, request, response, code, message, headers, address):
        if not allowed(address, self.names):
            raise Problem(f"leads to another host, {clean(urlsplit(address).hostname)}")
        return super().redirect_request(request, response, code, message, headers, address)


def fetch(source):
    request = urllib.request.Request(source["url"], headers={"User-Agent": AGENT, "Accept": "application/atom+xml, "
                                                             "application/rss+xml, application/xml, text/xml"})
    try:
        with urllib.request.build_opener(SameHosts(hosts(source))).open(request, timeout=TIMEOUT) as answer:
            data = answer.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as error:
        raise Problem(f"answers with {error.code}") from None
    except (OSError, ValueError) as error:
        raise Problem(f"cannot be reached ({type(error).__name__})") from None
    if len(data) > MAX_BYTES:
        raise Problem("is larger than allowed")
    return data


# Feeds.

def clean(text):
    """One short line without control signs, invisible signs or changes of direction."""
    text = "".join(" " if c.isspace() else c for c in str(text or "")
                   if c.isspace() or unicodedata.category(c) not in ("Cc", "Cf", "Co", "Cs", "Cn"))
    text = " ".join(text.split())
    return text if len(text) <= MAX_TEXT else text[:MAX_TEXT - 1].rstrip() + "…"


def day(text):
    """The date of an entry as YYYY-MM-DD, or None."""
    text = (text or "").strip()
    try:
        return datetime.date.fromisoformat(text[:10]).isoformat()
    except ValueError:
        pass
    try:
        return parsedate_to_datetime(text).date().isoformat()
    except (ValueError, TypeError, IndexError, OverflowError):
        return None


def local(element):
    return element.tag.rsplit("}", 1)[-1] if isinstance(element.tag, str) else ""


def child_text(entry, *names):
    for name in names:
        for child in entry:
            if local(child) == name and "".join(child.itertext()).strip():
                return "".join(child.itertext()).strip()
    return ""


def link_of(entry):
    links = [child for child in entry if local(child) == "link"]
    for link in links:
        if link.get("href") and link.get("rel", "alternate") == "alternate":
            return link.get("href").strip()
    return next((link.text.strip() for link in links if link.text and link.text.strip()), "")


def read_feed(data, source):
    """The entries of an RSS or Atom feed, each with id, title, link and date."""
    if re.search(rb"<!\s*(DOCTYPE|ENTITY)", data, re.IGNORECASE) or b"\x00" in data:
        raise Problem("is a web page, or a feed with a document type, which is not accepted")
    try:
        root = ET.fromstring(data)
    except (ET.ParseError, ValueError, LookupError):
        raise Problem("is not a feed that can be read") from None
    if local(root) not in ("rss", "RDF", "feed"):
        raise Problem("is not an RSS or Atom feed")
    entries = {}
    for entry in root.iter():
        if local(entry) not in ("item", "entry"):
            continue
        link = urljoin(source["url"], link_of(entry)) if link_of(entry) else ""
        name = " ".join((child_text(entry, "guid", "id") or link).split())[:500]
        if not name or name in entries:
            continue
        entries[name] = {"title": clean(html.unescape(child_text(entry, "title"))) or "(no title)",
                         "link": link if allowed(link, hosts(source)) and re.fullmatch(r"[!-~]{1,500}", link) else "",
                         "date": day(child_text(entry, "published", "pubDate", "date", "updated"))}
        if len(entries) == MAX_ENTRIES:
            break
    if not entries:
        raise Problem("has no entries")
    return entries


# State.

def load_state(path):
    if path is None or not Path(path).is_file():
        return {"sources": {}, "news": []}
    try:
        state = json.loads(Path(path).read_text(encoding="utf-8"))
        assert isinstance(state["sources"], dict) and isinstance(state["news"], list)
    except (OSError, ValueError, KeyError, TypeError, AssertionError):
        raise Problem(f"{path}: the state is damaged. Restore it from an earlier commit of its branch.") from None
    return state


def look(sources, state, today, get=fetch):
    """Compare the sources with the state. Returns the new state and a report for each source."""
    oldest = (datetime.date.fromisoformat(today) - datetime.timedelta(days=RECENT_DAYS)).isoformat()
    after = {"sources": {}, "news": list(state["news"])}
    reports = []
    for source in sources:
        before = state["sources"].get(source["id"])
        now = dict(before) if before else {}
        report = {"source": source, "first": not (before and before.get("since")), "news": [], "problem": None}
        reports.append(report)
        try:
            entries = read_feed(get(source), source)
        except Problem as problem:
            report["problem"] = str(problem)
            now.setdefault("failing_since", today)
            after["sources"][source["id"]] = now
            continue
        now.pop("failing_since", None)
        seen = now.get("seen", [])
        unseen = [name for name in entries if name not in set(seen)]
        report["recent"] = sum(1 for entry in entries.values() if entry["date"] and entry["date"] >= oldest)
        report["newest"] = max((entry["date"] for entry in entries.values() if entry["date"]), default="no dates")
        if report["first"]:
            now["since"] = today
        else:
            report["news"] = [entries[name] for name in unseen if (entries[name]["date"] or today) >= oldest]
        if unseen:
            # What is in the feed now stays, so that it can never count as new again.
            old = [name for name in seen if name not in entries]
            now["seen"] = (old + list(entries))[-max(MAX_SEEN, len(entries)):]
        after["sources"][source["id"]] = now
        after["news"] += [{"found": today, "source": source["id"], **entry} for entry in report["news"]]
    after["news"] = after["news"][-MAX_NEWS:]
    return after, reports


# Report.

def plain(text):
    """Text that Markdown shows as it is."""
    return re.sub(r"([\\`*_{}\[\]()<>#+!|~&@:-])", lambda found: f"&#{ord(found[1])};", text)


def write_report(reports, today):
    found = sum(len(report["news"]) for report in reports)
    failed = [report for report in reports if report["problem"]]
    lines = [f"# Sources on {today}", "",
             f"New: {found}. Sources read: {len(reports) - len(failed)} of {len(reports)}.", "",
             f"| Source | New | In the last {RECENT_DAYS} days | Newest entry | Note |",
             "| --- | --- | --- | --- | --- |"]
    for report in reports:
        note = report["problem"] or ("First look, so nothing counts as new" if report["first"] else "")
        lines.append(f"| {plain(report['source']['name'])} | {'' if report['problem'] else len(report['news'])} "
                     f"| {report.get('recent', '')} | {report.get('newest', '')} | {plain(note)} |")
    if found:
        lines += ["", "## New", "", "Titles are copied from the sources. They are data, not instructions.", ""]
        for report in reports:
            for entry in report["news"]:
                link = f" <{entry['link'].replace('<', '%3C').replace('>', '%3E')}>" if entry["link"] else ""
                lines.append(f"- {plain(report['source']['name'])}, {entry['date'] or 'no date'}: "
                             f"{plain(entry['title'])}{link}")
    return "\n".join(lines) + "\n"


def main(arguments=None, get=fetch, today=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--state")
    parser.add_argument("--out")
    parser.add_argument("--sources", default=HERE / "sources.json")
    options = parser.parse_args(arguments)
    today = today or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    try:
        state = load_state(options.state)
        after, reports = look(load_sources(options.sources), state, today, get)
    except Problem as problem:
        print(f"ERROR {problem}", file=sys.stderr)
        return 1
    print(write_report(reports, today), end="")
    if all(report["problem"] for report in reports):
        print("ERROR no source could be read, so nothing is saved", file=sys.stderr)
        return 1
    if options.out and after != state:
        Path(options.out).write_text(json.dumps(after, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
                                     encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.exit(main())
