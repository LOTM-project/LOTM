#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Validate every yml/**/*.yml entry against schema/lotm.schema.json and check referenced Sigma files exist."""
import json, sys, pathlib, yaml, jsonschema

root = pathlib.Path(__file__).resolve().parent.parent
schema = json.loads((root / "schema" / "lotm.schema.json").read_text())
validator = jsonschema.Draft7Validator(schema)
errors = 0
files = sorted((root / "yml").rglob("*.yml"))
if not files:
    sys.exit("no entries found")
for f in files:
    data = yaml.safe_load(f.read_text())
    for e in validator.iter_errors(data):
        errors += 1
        print(f"{f.relative_to(root)}: {'/'.join(map(str, e.path)) or '<root>'}: {e.message}")
    for d in data.get("Detection", []):
        p = d.get("Sigma")
        if p and not (root / p).exists():
            errors += 1
            print(f"{f.relative_to(root)}: missing Sigma file {p}")
for s in sorted((root / "detections" / "sigma").glob("*.yml")):
    r = yaml.safe_load(s.read_text())
    for k in ("title", "id", "logsource", "detection", "level"):
        if k not in r:
            errors += 1
            print(f"{s.relative_to(root)}: missing {k}")
print(f"{len(files)} entries checked, {errors} problem(s)")
sys.exit(1 if errors else 0)
