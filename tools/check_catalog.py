"""Check the JSON files of the catalog: names, IDs, priorities, schemas, examples and references.

    pip install -r tests/catalog/requirements.txt
    npm ci --ignore-scripts --prefix tests/catalog
    python tools/check_catalog.py [folder with the CALM 1.4 schemas]

Without a folder it takes the schemas from the CALM CLI that the second command installs. The CLI itself is not used
here; tests/catalog/ runs it on every pattern. From scripts/check_examples.py, scripts/build_catalog.py and
tests/catalog.test.mjs of arch-calm. Exit code 0: fine. 1: errors, at most one for each check.

It checks structure. It cannot tell whether evidence exists or a design is good.
"""

import json
import re
import sys
from copy import deepcopy
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker, ValidationError
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "plugins/archtopia/skills/architecture-design/catalog"
META = ROOT / "tests/catalog/node_modules/@finos/calm-cli/dist/calm/release/1.4/meta"
META_URL = "https://calm.finos.org/release/1.4/meta/"
GROUPS = {"architecture": "ARC", "compliance": "CMP", "performance": "PERF", "operational": "OPS", "security": "SEC"}


class Fault(Exception):
    pass


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def need(condition, message):
    if not condition:
        raise Fault(message)


def without_gaps(ids, prefix):
    expected = [f"{prefix}-{number:03}" for number in range(1, len(ids) + 1)]
    need(sorted(ids) == expected, f"{prefix}: the IDs have a gap or a repetition: {sorted(set(ids) ^ set(expected))}")


def sample(schema):
    """A minimal instance from the constants, defaults and types that this catalog uses."""
    if "const" in schema:
        return deepcopy(schema["const"])
    if "default" in schema:
        return deepcopy(schema["default"])
    if "prefixItems" in schema:
        return [sample(item) for item in schema["prefixItems"]]
    if "properties" in schema:
        return {key: sample(schema["properties"][key]) for key in schema["required"]}
    return {"string": "example", "integer": schema.get("minimum")}[schema["type"]]


def reject(rule, cases, name):
    for label, instance in cases.items():
        need(not rule.is_valid(instance), f"{name} accepts {label}")


class Checker:
    def __init__(self, catalog=CATALOG, meta=META):
        self.catalog = Path(catalog)
        schemas = [read(path) for path in sorted(Path(meta).glob("*.json"))]
        if not schemas:
            raise OSError(f"No CALM schemas in {meta}. Run: npm ci --ignore-scripts --prefix tests/catalog")
        self.registry = Registry().with_resources((item["$id"], Resource.from_contents(item)) for item in schemas)

    def files(self, folder, pattern):
        found = sorted((self.catalog / folder).glob(pattern))
        need(found, f"no {pattern} in {folder}/")
        return found

    def rule(self, schema):
        Draft202012Validator.check_schema(schema)
        return Draft202012Validator(schema, registry=self.registry, format_checker=FormatChecker())

    def models(self):
        return {path.resolve(): read(path) for path in self.files("decorators", "examples/*.architecture.json")}

    # Each check returns a short line about what it has seen, or raises Fault.

    def check_names(self):
        """File names and schema IDs agree, no ID is used twice, and numbers have no gaps."""
        seen = {}
        for path in (*self.files("controls", "**/*.requirement.json"), *self.files("patterns", "*/*.pattern.json"),
                     *self.files("standards", "**/*.standard.json")):
            schema_id = read(path)["$id"]
            need(schema_id == path.name, f"{path.name}: the $id is {schema_id!r}. Use the file name.")
            need(schema_id not in seen, f"{path.name} exists twice")
            seen[schema_id] = path
        without_gaps([read(path)["title"].split()[0] for path in self.files("patterns", "*/*.pattern.json")], "PAT")
        without_gaps([read(path)["title"].split()[0] for path in self.files("standards", "*/*.standard.json")], "STD")
        without_gaps([read(path)["title"].split()[0]
                      for path in self.files("standards", "decorators/*/*.standard.json")], "DEC")
        return f"{len(seen)} schemas"

    def check_priorities(self):
        """Every control has its group's prefix, two evidence checks and exactly one priority."""
        by_group = {}
        for path in self.files("controls", "**/*.requirement.json"):
            schema = read(path)
            control = schema["properties"]["control-id"]["const"]
            group = path.relative_to(self.catalog / "controls").parts[0]
            need(control.startswith(GROUPS.get(group, "?") + "-"), f"{path.name}: {control} does not belong in {group}/")
            need(path.name == f"{control.lower()}.requirement.json", f"{path.name}: the control is {control}")
            evidence = schema["properties"]["evidence"]
            need(len(evidence["required"]) == 2 and set(evidence["required"]) == set(evidence["properties"]),
                 f"{control} needs exactly two evidence checks")
            for source in filter(None, schema.get("$comment", "").split("; ")):
                need(re.fullmatch(r"[^:]+: https://\S+", source), f"{control}: the source {source!r} is not 'name: address'")
            by_group.setdefault(group, []).append(control)
        for group, controls in by_group.items():
            without_gaps(controls, GROUPS[group])
        priorities = read(self.catalog / "controls/priorities.json")
        need(list(priorities) == ["P1", "P2", "P3"], "priorities.json needs the groups P1, P2 and P3")
        listed = [control for group in priorities.values() for control in group]
        controls = [control for group in by_group.values() for control in group]
        need(sorted(listed) == sorted(controls),
             f"priorities.json and the controls differ, or one is listed twice: {sorted(set(listed) ^ set(controls))}")
        return f"{len(controls)} controls with a priority"

    def check_controls(self):
        """Each control accepts a complete configuration and rejects a broken one."""
        paths = self.files("controls", "**/*.requirement.json")
        for path in paths:
            schema = read(path)
            rule, config = self.rule(schema), sample(schema)
            rule.validate(config)
            cases = {f"a missing {key}": {k: v for k, v in config.items() if k != key} for key in config}
            cases["a changed ID"] = {**config, "control-id": "XXX-000"}
            cases["a blank owner"] = {**config, "owner": " "}
            cases["an unknown field"] = {**config, "unexpected": True}
            for key in config["evidence"]:
                partial = {k: v for k, v in config["evidence"].items() if k != key}
                cases[f"missing evidence {key}"] = {**config, "evidence": partial}
            reject(rule, cases, path.name)
        return f"{len(paths)} controls"

    def check_patterns(self):
        """Each pattern accepts its own roles, also renamed, and rejects a missing, extra or redirected one."""
        paths = self.files("patterns", "*/*.pattern.json")
        for path in paths:
            schema = read(path)
            # The CALM dialect adds vocabularies; the constraints used here are plain Draft 2020-12.
            rule = self.rule({key: value for key, value in schema.items() if key != "$schema"})
            model = sample(schema)
            rule.validate(model)
            nodes = [node["unique-id"] for node in model["nodes"]]
            edges = [edge["unique-id"] for edge in model["relationships"]]
            need(len({*nodes, *edges}) == len(nodes) + len(edges), f"{path.name} repeats an identifier")
            connected = set()
            for edge in model["relationships"]:
                ends = edge["relationship-type"]["connects"]
                pair = ends["source"]["node"], ends["destination"]["node"]
                need(edge["unique-id"] == "-to-".join(pair),
                     f"{path.name}: {edge['unique-id']} does not match its endpoints")
                connected.update(pair)
            need(connected == set(nodes), f"{path.name} has unknown or unconnected roles")
            renamed = deepcopy(model)
            for item in renamed["nodes"] + renamed["relationships"]:
                item.update({key: "Renamed" for key in ("name", "description") if key in item})
            rule.validate(renamed)
            retyped, redirected = deepcopy(model), deepcopy(model)
            retyped["nodes"][0]["node-type"] = "network"
            redirected["relationships"][0]["relationship-type"]["connects"]["destination"]["node"] = "other"
            reject(rule, {
                "a missing role": {**model, "nodes": model["nodes"][:-1]},
                "an extra role": {**model, "nodes": [*model["nodes"], model["nodes"][0]]},
                "a missing connection": {**model, "relationships": model["relationships"][:-1]},
                "a redirected connection": redirected,
                "a changed type": retyped,
            }, path.name)
        return f"{len(paths)} patterns"

    def check_examples(self):
        """The example architectures and the flow are valid, and their references lead somewhere."""
        attached, models = 0, self.models()
        for path, model in models.items():
            self.rule({"$ref": META_URL + "core.json"}).validate(model)
            for item in (model, *model["nodes"], *model["relationships"]):
                for control in item.get("controls", {}).values():
                    for requirement in control["requirements"]:  # the CALM schema leaves these open
                        schema = read((path.parent / requirement["requirement-url"]).resolve())
                        self.rule(schema).validate(requirement["config"])
                        attached += 1
        need(attached, "no example attaches a control")
        for path in self.files("decorators", "examples/*.flow.json"):
            flow = read(path)
            self.rule({"$ref": META_URL + "flow.json"}).validate(flow)
            model = models.get((path.parent / flow["architecture-url"]).resolve())
            need(model, f"{path.name} names an architecture that is not here")
            edges = {edge["unique-id"] for edge in model["relationships"]}
            for step in flow["transitions"]:
                need(step["relationship-unique-id"] in edges, f"{path.name}: unknown transition {step}")
        return f"{len(models)} architectures with {attached} attached controls"

    def check_standards(self):
        """Each component standard has an example, accepts it, and rejects it without its first field."""
        paths, models = self.files("standards", "*/*.standard.json"), self.models()
        for path in paths:
            schema = read(path)
            key, = schema["required"]
            kind = schema["allOf"][0]["$ref"].split("/")[-1]
            instances = [item for model in models.values() for item in model[kind + "s"] if key in item]
            need(instances, f"no example for {path.name}")
            rule = self.rule(schema)
            for item in instances:
                rule.validate(item)
                incomplete = deepcopy(item)
                field = schema["properties"][key]["required"][0]
                del incomplete[key][field]
                reject(rule, {f"a missing {field}": incomplete}, path.name)
        return f"{len(paths)} component standards"

    def check_decorators(self):
        """Each decorator fits its standard, and its targets and control exist."""
        targets = {path: ("architecture", {item["unique-id"] for item in model["nodes"] + model["relationships"]})
                   for path, model in self.models().items()}
        for path in self.files("decorators", "examples/*.flow.json"):
            targets[path.resolve()] = ("flow", {read(path)["unique-id"]})
        controls = {path.name for path in self.files("controls", "**/*.requirement.json")}
        used, ids, paths = set(), set(), self.files("decorators", "*/*.decorator.json")
        for path in paths:
            instance = read(path)
            schema_path = (path.parent / instance["$schema"]).resolve()
            need(schema_path.is_file(), f"{path.name}: the standard {instance['$schema']} is not here")
            schema = read(schema_path)
            rule = self.rule(schema)
            rule.validate(instance)
            need(schema["properties"]["type"]["const"] == instance["type"], f"{path.name} has another type than its standard")
            need(instance["unique-id"] not in ids, f"{path.name} repeats the ID {instance['unique-id']}")
            ids.add(instance["unique-id"])
            for reference in instance["target"]:
                kind, available = targets.get((path.parent / reference).resolve(), (None, set()))
                need([kind] == instance["target-type"] and set(instance["applies-to"]) <= available,
                     f"{path.name}: the target {reference} or a part of it is not here")
            control = instance["data"].get("control-id")
            need(not control or f"{control.lower()}.requirement.json" in controls, f"{path.name}: unknown control {control}")
            reject(rule, {"another type": {**instance, "type": "wrong-type"},
                          "an unknown field": {**instance, "data": {"unexpected": True}},
                          "no target part": {**instance, "applies-to": []}}, path.name)
            used.add(schema_path)
        unused = {path.resolve() for path in self.files("standards", "decorators/*/*.standard.json")} - used
        need(not unused, f"no example for {sorted(path.name for path in unused)}")
        return f"{len(paths)} decorators"

    CHECKS = (check_names, check_priorities, check_controls, check_patterns, check_examples, check_standards,
              check_decorators)

    def run(self):
        """(name, passed, message) for each check."""
        for check in self.CHECKS:
            try:
                yield check.__name__, True, check(self)
            except Fault as fault:
                yield check.__name__, False, str(fault)
            except ValidationError as error:
                place = "/".join(map(str, error.absolute_path)) or "the top level"
                yield check.__name__, False, f"not valid at {place}: {error.message[:300]}"
            except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
                yield check.__name__, False, f"cannot be read as expected: {type(error).__name__}: {error}"


def main(arguments):
    if len(arguments) > 1:
        print(__doc__)
        return 1
    try:
        results = list(Checker(meta=arguments[0] if arguments else META).run())
    except OSError as error:
        print(f"ERROR {error}")
        return 1
    for name, passed, message in results:
        print(f"{'ok   ' if passed else 'ERROR'} {name.removeprefix('check_')}: {message}")
    return 0 if all(passed for _, passed, _ in results) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
