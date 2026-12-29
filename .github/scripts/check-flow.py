"""Check that the exported flows are intact before someone imports them.

Usage: python3 .github/scripts/check-flow.py [solution folder]
"""

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

FLOW_COMPONENT = "29"
STEP_REFERENCE = re.compile(r"\b(?:outputs|body|actions|result|items)\('([^']+)'\)")


def clean_id(value):
    return value.strip("{}").lower()


def child_scopes(step):
    """Yield each group of steps nested inside a condition, loop, scope, or switch."""
    yield step.get("actions", {})
    yield (step.get("else") or {}).get("actions", {})
    yield (step.get("default") or {}).get("actions", {})
    for case in step.get("cases", {}).values():
        yield case.get("actions", {})


def check_steps(steps, names, problems):
    for name, step in steps.items():
        if name in names:
            problems.append(f"two steps are named '{name}'")
        names.add(name)
        for earlier in step.get("runAfter", {}):
            if earlier not in steps:
                problems.append(
                    f"'{name}' runs after '{earlier}', which isn't beside it"
                )
        for scope in child_scopes(step):
            check_steps(scope, names, problems)


def check_flow(path, declared_connections):
    problems = []
    try:
        properties = json.loads(path.read_text(encoding="utf-8-sig"))["properties"]
        definition = properties["definition"]
        steps = definition["actions"]
    except (ValueError, KeyError) as error:
        return [f"not a readable flow: {error!r}"]

    for name, reference in properties.get("connectionReferences", {}).items():
        logical_name = reference.get("connection", {}).get(
            "connectionReferenceLogicalName"
        )
        if logical_name not in declared_connections:
            problems.append(
                f"connection '{name}' uses '{logical_name}', which customizations.xml doesn't declare"
            )

    names = set()
    check_steps(steps, names, problems)
    for name in sorted(set(STEP_REFERENCE.findall(json.dumps(definition))) - names):
        problems.append(f"an expression uses '{name}', but no step has that name")
    return problems


def check_solution(folder):
    try:
        solution = ET.parse(folder / "solution.xml")
        customizations = ET.parse(folder / "customizations.xml")
    except (OSError, ET.ParseError) as error:
        return [f"can't read the solution: {error}"]

    problems = []
    listed = {
        clean_id(component.get("id"))
        for component in solution.iter("RootComponent")
        if component.get("type") == FLOW_COMPONENT
    }
    flows = {
        clean_id(flow.get("WorkflowId")): folder
        / flow.findtext("JsonFileName").lstrip("/")
        for flow in customizations.iter("Workflow")
    }
    connections = {
        reference.get("connectionreferencelogicalname")
        for reference in customizations.iter("connectionreference")
    }

    if not flows:
        problems.append("customizations.xml: lists no flows")
    for flow_id in sorted(listed ^ set(flows)):
        problems.append(
            f"flow {flow_id} is in only one of solution.xml and customizations.xml"
        )
    for path in sorted(
        set((folder / "Workflows").glob("*.json")) - set(flows.values())
    ):
        problems.append(f"{path.name}: not listed in customizations.xml")
    for path in flows.values():
        if path.is_file():
            problems += [
                f"{path.name}: {problem}" for problem in check_flow(path, connections)
            ]
        else:
            problems.append(f"{path.name}: listed in customizations.xml but missing")
    return problems


if __name__ == "__main__":
    found = check_solution(
        Path(sys.argv[1] if len(sys.argv) > 1 else "power-automate/solution")
    )
    for problem in found:
        print(f"::error::{problem}")
    if found:
        sys.exit(1)
    print("Flow checks passed.")
