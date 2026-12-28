#!/usr/bin/env python3
"""Build the deployable site into dist/ (or the directory given as the first argument).

This is the single build step for static hosting (for example Cloudflare Pages):
    build command:    pip install pyyaml && python3 scripts/build_pages.py
    output directory: dist
Validation needs jsonschema and runs in CI (validate.yml), not here, so the host build stays minimal.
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
if (root / "_headers").exists():
    shutil.copy(root / "_headers", out / "_headers")
print(f"site written to {out}")
