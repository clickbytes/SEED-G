#!/usr/bin/env python3
"""Validate, inventory or export the explicit SEED-G graph fixtures."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from seed_g.graph import GraphError, load_json, mermaid, summary, validate  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    for name in ("validate", "summary", "export"):
        command = subparsers.add_parser(name)
        command.add_argument("paths", nargs="*", type=Path,
                             help="JSON files; defaults to data/graphs/*.json")
        if name == "export":
            command.add_argument("--format", choices=["mermaid"], default="mermaid")
            command.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    paths = args.paths or sorted((ROOT / "data" / "graphs").glob("*.json"))
    if not paths:
        parser.error("no graph documents selected")
    documents = []
    graph_ids: set[str] = set()
    try:
        for path in paths:
            document = load_json(path)
            problems = validate(document)
            if problems:
                raise GraphError(f"{path}:\n" + "\n".join(f"  {p}" for p in problems))
            if document["id"] in graph_ids:
                raise GraphError(f"duplicate graph id among selected files: {document['id']}")
            graph_ids.add(document["id"])
            documents.append(document)
        if args.command == "validate":
            print(f"Structurally valid: {len(documents)} graph document(s).")
            print("This checks schema, references and declared safeguards; it does not prove physical claims.")
        elif args.command == "summary":
            print(json.dumps([summary(item) for item in documents], indent=2, ensure_ascii=False))
        else:
            output = args.output.resolve()
            if output in {p.resolve() for p in paths} or output.suffix.lower() not in {".mmd", ".md"}:
                raise GraphError("export requires a separate .mmd or .md output path")
            output.parent.mkdir(parents=True, exist_ok=True)
            rendered = mermaid(documents)
            if output.suffix.lower() == ".md":
                rendered = "# Graph instrument view\n\nStructural display; not a physical proof.\n\n```mermaid\n" + rendered + "```\n"
            output.write_text(rendered, encoding="utf-8")
            print(f"Wrote {output}")
    except GraphError as error:
        print(f"Graph validation failed: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
