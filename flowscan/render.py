from typing import Dict, Set
from pathlib import Path

def summary(graph: Dict[Path, Set[str]]) -> str:
    files = len(graph)
    edges = sum(len(v) for v in graph.values())
    tops = sorted(graph.items(), key=lambda kv: len(kv[1]), reverse=True)[:5]
    lines = [
        f"Files scanned: {files}",
        f"Edges found: {edges}",
        "Top talkers (by outgoing refs):",
    ]
    for k, v in tops:
        lines.append(f"- {k} -> {len(v)} refs")
    return "\n".join(lines)

