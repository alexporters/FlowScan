from pathlib import Path
import re
from typing import Dict, List, Set, Tuple
from .patterns import DEFAULT_EXTS, SKIP_DIRS

IMPORT_PATTERNS = [
    re.compile(r"^\s*import\s+([\w\./\-_'\"]+)", re.IGNORECASE),
    re.compile(r"^\s*from\s+([\w\./\-_'\"]+)\s+import\s+", re.IGNORECASE),
    re.compile(r"^\s*require\(['\"]([\w\./\-_'\"]+)['\"]\)"),
    re.compile(r"^\s*use\s+([\w\./\-_:]+)")
]

def find_references(content: str) -> List[str]:
    # NOTE: simple heuristic-based pass; keep fast and readable
    refs: List[str] = []
    for line in content.splitlines():
        for pat in IMPORT_PATTERNS:
            m = pat.search(line)
            if m:
                refs.append(m.group(1))
    return refs

def scan_dir(root: Path, exts: Tuple[str, ...] = DEFAULT_EXTS) -> Dict[Path, Set[str]]:
    graph: Dict[Path, Set[str]] = {}
    for p in root.rglob("*"):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.is_file() and (p.suffix in exts or (not exts)):
            try:
                content = p.read_text(errors="ignore")
            except Exception:
                continue
            refs = set(find_references(content))
            graph[p.relative_to(root)] = refs
    return graph

