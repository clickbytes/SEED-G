#!/usr/bin/env python3
"""Optional independent structural validation through the jsonschema package."""

import json
from pathlib import Path

from jsonschema import Draft202012Validator

root = Path(__file__).resolve().parents[1]
schema = json.loads((root / "schemas/graph.schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)
for path in sorted((root / "data/graphs").glob("*.json")):
    validator.validate(json.loads(path.read_text(encoding="utf-8")))
    print(f"JSON Schema structure accepted: {path.name}")
print("This check does not apply the graph instrument's additional reference policies or prove physics.")
