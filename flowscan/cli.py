import argparse
from pathlib import Path
from .scan import scan_dir
from .graph import to_dot
from .render import summary


def main() -> int:
    ap = argparse.ArgumentParser(prog="flowscan", description="Quick code flow mapper")
    ap.add_argument("path", nargs="?", default=".")
    ap.add_argument("--dot", dest="dot", action="store_true", help="print Graphviz dot")
    ap.add_argument("--ext", action="append", help="extra file extension(s)")
    args = ap.parse_args()

    root = Path(args.path).resolve()
    extra = tuple(args.ext) if args.ext else tuple()
    g = scan_dir(root, exts=(*(extra or ())))
    if args.dot:
        print(to_dot(g))
    else:
        print(summary(g))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

