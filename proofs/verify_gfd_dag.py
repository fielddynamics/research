"""Verify the GFD dependency manifest, research files, and direct Lean imports."""

import argparse
from graphlib import CycleError, TopologicalSorter
import json
from pathlib import Path
import re
import sys


PROOFS = Path(__file__).resolve().parent
REPO_ROOT = PROOFS.parent
FORMAL_STATUSES = {"T+L", "T", "D"}
OBSERVATIONAL_STATUSES = {"O", "E"}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON property: {key}")
        result[key] = value
    return result


def audit_graph(manifest):
    nodes = {node["id"]: node for node in manifest["nodes"]}
    if not nodes or len(nodes) != len(manifest["nodes"]):
        raise ValueError("The graph must be nonempty with unique node IDs.")
    statuses = set(manifest["status_hierarchy"])
    tiers = set(map(int, manifest["tiers"]))
    graph = {}
    for identifier, node in nodes.items():
        if node["status"] not in statuses or type(node["tier"]) is not int or node["tier"] not in tiers:
            raise ValueError(f"Invalid status or tier: {identifier}")
        deps = node["depends_on"]
        if len(deps) != len(set(deps)):
            raise ValueError(f"Duplicate dependency: {identifier}")
        for dep in deps:
            if dep not in nodes or nodes[dep]["tier"] > node["tier"]:
                raise ValueError(f"Missing dependency or tier inversion: {identifier} -> {dep}")
        graph[identifier] = deps

    try:
        order = list(TopologicalSorter(graph).static_order())
    except CycleError as error:
        raise ValueError(f"Dependency cycle: {error.args[1]}") from error

    ancestors = {}
    for identifier in order:
        upstream = set(graph[identifier])
        for dep in graph[identifier]:
            upstream.update(ancestors[dep])
        ancestors[identifier] = upstream
        if nodes[identifier]["status"] in FORMAL_STATUSES:
            forbidden = sorted(dep for dep in upstream if nodes[dep]["status"] in OBSERVATIONAL_STATUSES)
            if forbidden:
                raise ValueError(f"{identifier} depends on observational or exploratory nodes: {forbidden}")

    proof_nodes = [node for node in nodes.values() if node["kind"] == "proof"]
    totals = {
        "nodes": len(nodes),
        "edges": sum(map(len, graph.values())),
        "proof_packages": len(proof_nodes),
        "primary_checks": sum(node.get("checks", 0) for node in proof_nodes),
        "appendix_checks": sum(node.get("appendix_checks", 0) for node in proof_nodes),
        "lean_formalisations": sum(bool(node.get("lean")) for node in proof_nodes),
        "algebraic_bridges": sum(node["kind"] == "bridge" for node in nodes.values()),
        "research_results": sum(node["kind"] == "research-result" for node in nodes.values()),
    }
    for key, expected in manifest["expected_totals"].items():
        if key not in totals or totals[key] != expected:
            raise ValueError(f"Count mismatch for {key}: found {totals.get(key)}, expected {expected}")
    return proof_nodes, totals


def audit_files(manifest, proof_nodes, repo_root):
    proofs_dir = repo_root / "proofs"
    declared_folders = [node["folder"] for node in proof_nodes]
    if len(set(declared_folders)) != len(declared_folders):
        raise ValueError("Proof folder declarations must be unique.")
    disk_folders = {path.name for path in proofs_dir.iterdir() if (path / "README.md").is_file()}
    pending = manifest.get("unregistered_folders", [])
    if len(set(pending)) != len(pending) or set(pending).intersection(declared_folders):
        raise ValueError("Unregistered folders must be unique and outside the graph.")
    expected = set(declared_folders).union(pending)
    if expected != disk_folders:
        raise ValueError(f"Proof directory mismatch: {sorted(expected ^ disk_folders)}")

    lean_nodes = [node for node in proof_nodes if node.get("lean")]
    modules = {node["lean_module"]: node for node in lean_nodes}
    if len(modules) != len(lean_nodes):
        raise ValueError("Lean module declarations must be unique.")
    import_count = 0
    for name, node in modules.items():
        lean_dir = proofs_dir / node["folder"] / "lean"
        if not (lean_dir / f"{name}.lean").is_file():
            raise ValueError(f"Missing canonical Lean source for {name} in {lean_dir}")
        imported = set()
        for path in lean_dir.glob("*.lean"):
            imported.update(re.findall(r"(?m)^[ \t]*(?:public[ \t]+)?import[ \t]+([\w.]+)", path.read_text(encoding="utf-8")))
        direct = ({module.split(".")[0] for module in imported} & modules.keys()) - {name}
        declared = node["lean_imports"]
        if len(declared) != len(set(declared)) or direct != set(declared):
            raise ValueError(f"{name}: direct Lean imports {sorted(direct)} differ from {declared}.")
        if any(modules[dep]["id"] not in node["depends_on"] for dep in direct):
            raise ValueError(f"{name} is missing a direct Lean dependency in the DAG.")
        import_count += len(direct)

    artifact_count = 0
    for node in manifest["nodes"]:
        artifacts = node.get("artifacts", [])
        if node["kind"] == "research-result" and not artifacts:
            raise ValueError(f"Missing artifacts for research result {node['id']}.")
        for name in artifacts:
            path = (repo_root / name).resolve()
            if not path.is_relative_to(repo_root) or not path.is_file():
                raise ValueError(f"Missing or out-of-repository research artifact: {name}")
            artifact_count += 1
    return import_count, artifact_count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=PROOFS / "dag_manifest.json")
    parser.add_argument("--skip-fs", action="store_true", help="Check graph structure and counts only.")
    args = parser.parse_args()
    try:
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"), object_pairs_hook=unique_keys)
        proof_nodes, totals = audit_graph(manifest)
        output = {**totals, "proof_check_counts": "declared metadata"}
        if not args.skip_fs:
            imports, artifacts = audit_files(manifest, proof_nodes, REPO_ROOT)
            output.update(unregistered_folders=manifest.get("unregistered_folders", []),
                          direct_lean_imports=imports, research_artifact_references=artifacts)
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(json.dumps({"status": "PASS", **output}, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
