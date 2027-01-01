"""Write the index files of the catalog from its JSON files, or check that they are up to date.

    python tools/build_indexes.py            write them
    python tools/build_indexes.py --check    write nothing; fail when one is stale, missing, left over or too large

Never edit an index.md of the catalog by hand. Change the JSON files, or the fixed texts below, and run this. The
schemas hold names, requirements and sources; patterns/guidance.json holds the costs and checks of the patterns.
Needs Python 3.10 or later, nothing else. Exit code 0: fine. 1: problems.
"""

import json
import sys
from pathlib import Path

CATALOG = Path(__file__).resolve().parents[1] / "plugins/archtopia/skills/architecture-design/catalog"
MAX_MAIN, MAX_GROUP = 12_000, 9_000  # bytes: what a model has to read before it can choose, and for one group
CONTROL_GROUPS = {
    "architecture": "Architecture",
    "compliance": "Compliance",
    "performance": "Performance",
    "operational": "Operational",
    "security/identity-access": "Security: identity and access",
    "security/capability-governance": "Security: capabilities and transactions",
    "security/data-protection": "Security: data and secrets",
    "security/communications": "Security: communications and provider boundaries",
    "security/model-safety": "Security: model inputs and outputs",
    "security/knowledge-memory": "Security: retrieval and persistent memory",
    "security/execution-safety": "Security: execution limits and isolation",
    "security/monitoring-response": "Security: monitoring and incident response",
    "security/release-assurance": "Security: release and supply chain",
    "security/availability-recovery": "Security: availability and recovery",
    "security/platform-protection": "Security: platform access and isolation",
    "security/application-assurance": "Security: application and vulnerability assurance",
}
RELATED_CONTROL = {  # one for each standard and decorator, from the guides of arch-calm
    "STD-001": "ARC-003", "STD-002": "ARC-004", "STD-003": "CMP-002", "STD-004": "CMP-003", "STD-005": "PERF-001",
    "STD-006": "PERF-002", "STD-007": "OPS-001", "STD-008": "OPS-009", "STD-009": "SEC-002", "STD-010": "SEC-015",
    "STD-011": "SEC-013", "STD-012": "SEC-017", "DEC-001": "ARC-002", "DEC-002": "ARC-008", "DEC-003": "CMP-008",
    "DEC-004": "CMP-008", "DEC-005": "PERF-001", "DEC-006": "PERF-004", "DEC-007": "OPS-002", "DEC-008": "OPS-004",
    "DEC-009": "SEC-015", "DEC-010": "SEC-036",
}
OWN_RULE = "own rule"

MAIN_INTRO = """# Catalog index

Every control, pattern, standard and decorator, with its ID. Choose here, then open the index of a group for the requirements, checks and sources. Load at most three groups for one task.

- **Which control applies** depends on the system. The priority only gives the order of the review, and a P3 control is not optional.
- **P1:** before committing to a design. **P2:** before production. **P3:** plan it in the design, verify it before the growth, change or retirement that it is about.
- Law, safety and critical targets come before these priorities. Raise a control when its case needs it, and write down why.
"""
MAIN_END = """## How to cite

Name the ID and the version of the Archtopia plugin in each finding, and say so when the group index marks a control as an own rule.
"""
CONTROL_INTRO = """The first and the second check say which evidence to ask for. Without evidence the result is unknown. The word in code style is the name of the check in the JSON file. "Own rule" means that this catalog names no outside source: do not present it as an outside standard.
"""
PATTERN_INTRO = """Each pattern describes one variant of a small structure. A diagram cannot show that it works, so do the check too.
"""
STANDARD_INTRO = """# Standards

A standard says which information a part of a CALM model holds, not whether the system behaves well. They are optional profiles of this catalog, not rules of FINOS. Use one when the design needs that information.
"""
DECORATOR_INTRO = """# Decorators

A decorator adds changing information to a CALM model without editing the model, such as a review or a measurement. The files are examples with invented values, not proof of anything. The standard says what each one must hold.
"""


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def table(head, rows):
    for cell in (cell for row in rows for cell in row):
        if "|" in cell or "\n" in cell:
            raise ValueError(f"a table cell cannot hold {cell!r}")
    return "\n".join("| " + " | ".join(row) + " |" for row in [head, ["---"] * len(head), *rows]) + "\n"


def sources(comment):
    links = [part.split(": ", 1) for part in (comment or "").split("; ") if part]
    return "; ".join(f"[{name}]({url})" for name, url in links) or OWN_RULE


def load_controls(catalog):
    """Group -> controls in the order of the review."""
    priorities = {control: priority for priority, controls in read(catalog / "controls/priorities.json").items()
                  for control in controls}
    groups = {}
    for path in sorted((catalog / "controls").rglob("*.requirement.json")):
        schema = read(path)
        fields, evidence = schema["properties"], schema["properties"]["evidence"]
        control = fields["control-id"]["const"]
        groups.setdefault(path.parent.relative_to(catalog / "controls").as_posix(), []).append({
            "id": control, "file": path.name, "priority": priorities[control], "name": fields["name"]["const"],
            "requirement": fields["description"]["const"], "source": sources(schema.get("$comment")),
            "checks": [f"`{key}`: {evidence['properties'][key]['description']}" for key in evidence["required"]]})
    if set(groups) != set(CONTROL_GROUPS):
        raise ValueError(f"groups of controls and CONTROL_GROUPS differ: {sorted(set(groups) ^ set(CONTROL_GROUPS))}")
    return {group: sorted(groups[group], key=lambda item: (item["priority"], item["id"])) for group in CONTROL_GROUPS}


def load_patterns(catalog, controls):
    """Group -> patterns in the order of their IDs."""
    guidance = read(catalog / "patterns/guidance.json")
    known = {control["id"]: f"controls/{group}/{control['file']}" for group, items in controls.items() for control in items}
    groups, seen = {group: [] for group in guidance["groups"]}, set()
    for path in sorted((catalog / "patterns").glob("*/*.pattern.json")):
        schema = read(path)
        pattern, name = schema["title"].split(" ", 1)
        advice = guidance["patterns"].get(pattern)
        if advice is None or path.parent.name not in groups:
            raise ValueError(f"patterns/guidance.json has nothing for {pattern} in {path.parent.name}/")
        unknown = [control for control in advice["controls"] if control not in known]
        if unknown:
            raise ValueError(f"patterns/guidance.json names unknown controls for {pattern}: {unknown}")
        seen.add(pattern)
        groups[path.parent.name].append({**advice, "id": pattern, "name": name, "file": path.name,
                                         "use": schema["description"]})
    if seen != set(guidance["patterns"]):
        raise ValueError(f"patterns/guidance.json has entries without a pattern: {sorted(set(guidance['patterns']) - seen)}")
    return guidance["groups"], {group: sorted(items, key=lambda item: item["id"]) for group, items in groups.items()}


def load_standards(catalog, controls):
    """The component standards and the decorator standards, in the order of their IDs."""
    related = dict(RELATED_CONTROL)
    known = {control["id"] for items in controls.values() for control in items}
    examples = {(path.parent / read(path)["$schema"]).resolve(): path
                for path in (catalog / "decorators").glob("*/*.decorator.json")}
    result = {"STD": [], "DEC": []}
    for path in sorted((catalog / "standards").rglob("*.standard.json")):
        schema = read(path)
        standard, name = schema["title"].split(" ", 1)
        if related.get(standard) not in known:
            raise ValueError(f"RELATED_CONTROL needs a control of the catalog for {standard}")
        result[standard[:3]].append({
            "id": standard, "name": name, "use": schema["description"], "control": related.pop(standard),
            "file": path.relative_to(catalog / "standards").as_posix(),
            "kind": schema["allOf"][0]["$ref"].split("/")[-1], "example": examples.get(path.resolve())})
    if related:
        raise ValueError(f"RELATED_CONTROL has entries without a standard: {sorted(related)}")
    return [sorted(items, key=lambda item: item["id"]) for items in result.values()]


def main_index(controls, groups, patterns, standards, decorators):
    parts = [MAIN_INTRO, "## Controls\n"]
    for group, items in controls.items():
        lines = [f"### {CONTROL_GROUPS[group]}\n", f"[controls/{group}/index.md](controls/{group}/index.md)\n"]
        for priority in ("P1", "P2", "P3"):
            names = [f"{item['id']} {item['name']}" for item in items if item["priority"] == priority]
            lines += [f"- {priority}: {'; '.join(names)}"] if names else []
        parts.append("\n".join(lines) + "\n")
    parts.append("## Patterns\n")
    for group, items in patterns.items():
        parts.append(f"### {groups[group]['title']}\n\n[patterns/{group}/index.md](patterns/{group}/index.md)\n\n"
                     + "".join(f"- {item['id']} {item['name']}: {item['use']}\n" for item in items))
    parts.append("## Standards and decorators\n\nOnly for CALM files: [standards](standards/index.md) for parts of a "
                 "model, [decorators](decorators/index.md) for information that changes.\n\n"
                 + "".join(f"- {'; '.join(item['id'] + ' ' + item['name'] for item in items)}\n"
                           for items in (standards, decorators)))
    return "\n".join([*parts, MAIN_END])


def control_index(group, items):
    head = ["ID", "Priority", "Control", "Requirement", "First check", "Second check", "Source"]
    rows = [[f"[{item['id']}]({item['file']})", item["priority"], item["name"], item["requirement"], *item["checks"],
             item["source"]] for item in items]
    return f"# {CONTROL_GROUPS[group]}\n\n{CONTROL_INTRO}\n{table(head, rows)}"


def pattern_index(group, items):
    head = ["ID", "Use when", "Cost or limitation", "Verify beyond the diagram", "Related controls", "Reference"]
    rows = [[f"[{item['id']} {item['name']}]({item['file']})", item["use"], item["cost"], item["verify"],
             ", ".join(item["controls"]), f"[{item['reference']['name']}]({item['reference']['url']})"] for item in items]
    return (f"# {group['title']}\n\n**{group['decision']}** {group['choose-differently-when']}\n\n{PATTERN_INTRO}\n"
            f"{table(head, rows)}")


def standard_index(standards):
    rows = [[f"[{item['id']} {item['name']}]({item['file']})", item["kind"].capitalize(), item["use"], item["control"]]
            for item in standards]
    return f"{STANDARD_INTRO}\n{table(['ID', 'Applies to a', 'Use', 'Related control'], rows)}"


def decorator_index(catalog, decorators):
    rows = []
    for item in decorators:
        if item["example"] is None:
            raise ValueError(f"no example decorator for {item['id']}")
        rows.append([f"[{item['id']} {item['name']}]({item['example'].relative_to(catalog / 'decorators').as_posix()})",
                     f"[Standard](../standards/{item['file']})", item["use"], item["control"]])
    return f"{DECORATOR_INTRO}\n{table(['ID and example', 'Standard', 'Use', 'Related control'], rows)}"


def build(catalog=CATALOG):
    """Path below the catalog -> text of every index."""
    catalog = Path(catalog).resolve()
    controls = load_controls(catalog)
    groups, patterns = load_patterns(catalog, controls)
    standards, decorators = load_standards(catalog, controls)
    return {
        "index.md": main_index(controls, groups, patterns, standards, decorators),
        **{f"controls/{group}/index.md": control_index(group, items) for group, items in controls.items()},
        **{f"patterns/{group}/index.md": pattern_index(groups[group], items) for group, items in patterns.items()},
        "standards/index.md": standard_index(standards),
        "decorators/index.md": decorator_index(catalog, decorators),
    }


def problems(catalog, files):
    found = []
    for path, text in files.items():
        size, limit = len(text.encode("utf-8")), MAX_MAIN if path == "index.md" else MAX_GROUP
        if size >= limit:
            found.append(f"{path}: {size} bytes, but it has to stay under {limit}. Shorten names or texts, or split a group.")
        file = Path(catalog, path)
        if not file.is_file() or file.read_bytes() != text.encode("utf-8"):
            found.append(f"{path}: stale or missing. Run: python tools/build_indexes.py")
    for file in sorted(Path(catalog).rglob("index.md")):
        if file.relative_to(catalog).as_posix() not in files:
            found.append(f"{file.relative_to(catalog).as_posix()}: no group belongs to it. Remove it.")
    return found


def main(arguments, catalog=CATALOG):
    if arguments not in ([], ["--check"]):
        print(__doc__)
        return 1
    try:
        files = build(catalog)
    except (OSError, ValueError, KeyError) as error:
        print(f"ERROR {type(error).__name__}: {error}")
        return 1
    if not arguments:
        for path, text in files.items():
            Path(catalog, path).write_bytes(text.encode("utf-8"))
    found = problems(catalog, files)
    for problem in found:
        print(f"ERROR {problem}")
    print(f"{len(files)} index files, the main one with {len(files['index.md'].encode('utf-8'))} bytes: "
          + (f"{len(found)} problems" if found else "OK"))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
