#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Build the deployable site into dist/ (or the directory given as the first argument).

This is the single build step used by the GitHub Pages workflow (.github/workflows/pages.yml).
Validation needs jsonschema and runs separately in validate.yml.
"""
import pathlib, shutil, subprocess, sys

root = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else root / "dist"
for s in ("build.py", "build_single.py"):
    subprocess.run([sys.executable, "-I", str(root / "scripts" / s)], check=True)
shutil.rmtree(out, ignore_errors=True)
out.mkdir(parents=True)
shutil.copy(root / "site" / "lotm.html", out / "index.html")
shutil.copytree(root / "site" / "entries", out / "entries")
shutil.copytree(root / "api", out / "api")
shutil.copy(root / "assets" / "lotm-social-preview.png", out / "social-preview.png")
(out / ".nojekyll").write_text("")
print(f"site written to {out}")
