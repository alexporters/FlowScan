from typing import Dict, Set
from pathlib import Path

def to_dot(graph: Dict[Path, Set[str]]) -> str:
    lines = ["digraph flowscan {"]
    for node in graph.keys():
        safe = str(node).replace("\"", "'")
        lines.append(f'  "{safe}";')
    for node, refs in graph.items():
        for ref in refs:
            lines.append(f'  "{node}" -> "{ref}";')
    lines.append("}")
    return "\n".join(lines)

