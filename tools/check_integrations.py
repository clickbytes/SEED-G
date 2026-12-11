#!/usr/bin/env python3
"""Check declared pins against .gitmodules and Git's index; no network or writes."""

from __future__ import annotations

import configparser
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def manifest_errors(manifest: dict, modules: str, staged: str) -> list[str]:
    errors = []
    if manifest.get("schema_version") != "seed-g.integrations/1":
        return ["unsupported integration manifest version"]
    entries = manifest.get("submodules")
    if not isinstance(entries, list) or not entries:
        return ["submodules must be a non-empty list"]
    parser = configparser.ConfigParser(interpolation=None)
    try:
        parser.read_string(modules)
    except configparser.Error as error:
        return [f"invalid .gitmodules: {error}"]
    declared = {}
    for section in parser.sections():
        path = parser.get(section, "path", fallback="")
        if path in declared:
            errors.append(f"duplicate .gitmodules path: {path}")
        declared[path] = parser.get(section, "url", fallback="")
    gitlinks = {}
    for line in staged.splitlines():
        metadata, separator, path = line.partition("\t")
        fields = metadata.split()
        if separator and fields and fields[0] == "160000":
            if len(fields) != 3 or fields[2] != "0":
                errors.append(f"unmerged gitlink: {path}")
            else:
                gitlinks[path] = fields[1]
    seen = set()
    for item in entries:
        path, sha, url = item.get("path", ""), item.get("commit", ""), item.get("url", "")
        if path in seen:
            errors.append(f"duplicate manifest path: {path}")
        seen.add(path)
        if not path.startswith("related/") or ".." in Path(path).parts:
            errors.append(f"invalid integration path: {path}")
        if not re.fullmatch(r"[0-9a-f]{40}", sha):
            errors.append(f"{path}: requires a full immutable commit SHA")
        if declared.get(path) != url:
            errors.append(f"{path}: .gitmodules URL differs from manifest")
        if gitlinks.get(path) != sha:
            errors.append(f"{path}: gitlink differs from manifest or is absent from the index")
    if seen != set(declared) or seen != set(gitlinks):
        errors.append("manifest, .gitmodules and indexed gitlink paths must be identical")
    return errors


def main() -> int:
    try:
        manifest = json.loads((ROOT / "integrations/manifest.json").read_text(encoding="utf-8"))
        modules = (ROOT / ".gitmodules").read_text(encoding="utf-8")
        result = subprocess.run(["git", "ls-files", "--stage"], cwd=ROOT, text=True,
                                capture_output=True, check=True)
        errors = manifest_errors(manifest, modules, result.stdout)
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        for item in manifest["submodules"]:
            path = ROOT / item["path"]
            if (path / ".git").exists():
                head = subprocess.run(["git", "-C", str(path), "rev-parse", "HEAD"],
                                      text=True, capture_output=True, check=True).stdout.strip()
                if head != item["commit"]:
                    print(f"{item['path']}: checked-out HEAD differs from pin", file=sys.stderr)
                    return 1
        print("Integration pins agree with .gitmodules and the indexed gitlinks; initialized HEADs agree.")
        return 0
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        print(f"Integration check failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
