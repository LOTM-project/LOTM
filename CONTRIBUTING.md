# Contributing

1. Add `yml/Agents/<Tool>.yml` following `schema/lotm.schema.json` (copy `ClaudeCode.yml` as a template).
2. Quote dates (`'2026-12-28'`) so YAML keeps them as strings.
3. Fill `Preconditions` honestly: account type, policy toggles, prompts that need a terminal. Realistic
   preconditions are what let defenders judge risk.
4. Set `Verification.Status` truthfully. Use `tested` only if you ran it and describe the environment in `Basis`.
5. Every entry needs at least one detection note and one mitigation, and every link must be `https://`.
6. Cite vendor documentation. Mark single-source or disputed claims as such in `Basis`.
7. Run `python3 scripts/validate.py` before opening a pull request.
