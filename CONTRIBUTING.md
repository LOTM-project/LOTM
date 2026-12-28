# Contributing

1. Add `yml/Agents/<Tool>.yml` following `schema/lotm.schema.json` (copy `ClaudeCode.yml` as a template).
2. Quote dates (`'2026-12-28'`) so YAML keeps them as strings.
3. Fill `Preconditions` honestly: account type, policy toggles, prompts that need a terminal. Realistic
   preconditions are what let defenders judge risk.
4. Set `Verification.Status` truthfully. Use `tested` only if you ran it and describe the environment in `Basis`.
5. Every entry needs at least one detection note and one mitigation, and every link must be `https://`.
6. Cite vendor documentation. Mark single-source or disputed claims as such in `Basis`.
7. Run `python3 scripts/validate.py` before opening a pull request.

## Pull requests from outside the organization

1. Fork the repository, create a branch, and open the pull request against `main`.
2. CI runs `scripts/validate.py` on your pull request without access to any secrets. Run it locally first: `pip install pyyaml jsonschema && python3 scripts/validate.py`.
3. Only document features the vendor documents. Do not include exploit code, credential theft, evasion techniques or unpublished vulnerabilities (see `NOTICE.md`).
4. Do not submit or cite material that appears to be leaked or obtained without authorization.
5. A new tool needs a link to the vendor documentation that describes the remote access feature. If you tested the behavior yourself, set `Verification.Status` to `tested` and describe your environment in `Basis`.
6. Sigma rules go in `detections/sigma/` and should compile with pySigma. Mark them `experimental` until tested against real telemetry.
