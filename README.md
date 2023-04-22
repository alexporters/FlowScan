FlowScan
========

FlowScan is a lightweight CLI that scans local folders and Git repos to map simple "flows": which files call which, rough data movement, and basic TODOs. It’s meant to be a solo, weekend-friendly tool for getting quick intuition about a codebase without running it.

Status: super early. Expect rough edges.

Why
- I often jump into small repos and forget where to start.
- I want a zero-deps script that I can toss into any folder and get a quick sketch.

What it does (for now)
- Walks a directory and parses source files for import/require/use statements
- Builds a tiny graph of file-to-file references
- Prints a concise summary and a few suggestions

Planned
- Output Graphviz `.dot`
- Optional HTML report
- Smarter language hints (Python/TS/Rust/Go)

License
MIT (to be added later)


Usage
-----

- Run `python -m flowscan.cli .` for a summary
- Add `--dot` to print Graphviz


Roadmap
-------
- Validate on a few public repos
- Add `--max-files` limit for quick scans
- Emit JSON summary for scripting

Install
-------
- Clone the repo and run it directly; packaging later
