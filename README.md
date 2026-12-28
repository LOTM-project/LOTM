# LOTM: Living Off the Model

LOTM is a curated, community-maintainable catalog of legitimate AI agents, coding CLIs and model runtimes whose
built-in features provide **remote access** to an endpoint. It follows the structure of
[LOLBAS](https://lolbas-project.github.io/) (one YAML file per tool, a schema, generated API files) and is aimed at
defenders: every entry carries detection and mitigation guidance next to the documented capability.

## Why it exists

Several AI agents can run shell commands and read files on a host, and some now ship a feature that lets a cloud
account drive that session from a browser or phone. The host only makes outbound HTTPS connections to a
well-known vendor, so the channel looks like normal developer traffic. That is the same property that makes
LOLBins useful to attackers and worth cataloguing for defenders.

## Inclusion criteria

A tool is listed when all of these hold:

1. It is a legitimate, vendor-distributed AI agent, CLI, IDE agent or model runtime.
2. A documented feature lets someone other than the local terminal user reach the agent, its shell or its files
   from another device or network location (relay, tunnel, listener, messaging bridge).
3. The behavior is described in vendor documentation or reproduced and recorded in the entry.

Not listed: malware, jailbreaks, prompt-injection payloads, or model-weight attacks. This project is about abuse of
legitimate product features.

## Layout

| Path | Purpose |
| --- | --- |
| `yml/Agents/*.yml` | One entry per tool |
| `schema/lotm.schema.json` | JSON Schema every entry must satisfy |
| `detections/sigma/` | Sigma rules referenced by entries |
| `candidates/` | Tools under research, not yet listed |
| `scripts/validate.py` | Schema and reference checks |
| `scripts/build.py` | Generates `api/lotm.json`, `api/lotm.csv` and the static site in `site/` |
| `scripts/build_single.py` | Builds the one-file searchable catalog `site/lotm.html` |
| `scripts/build_pages.py` | Single deploy build: writes the whole site to `dist/` |

```bash
pip install pyyaml jsonschema
python3 scripts/validate.py
python3 scripts/build.py
```

## Verification status

Each entry states how it was verified (`Verification.Status`): `tested`, `verified-vendor-docs`,
`vendor-docs-search-summary` or `unverified`. The eight current entries (Claude Code, GitHub Copilot CLI, OpenAI Codex CLI, opencode, OpenClaw, goose, Amp, OpenHands) were written from vendor documentation and have **not**
been executed in a lab. Treat command behavior, hostnames and file paths as unconfirmed until an entry is marked
`tested`.

The site is static and generated from `yml/`. Generated files are not committed.

## Deploying (GitHub Pages)

`.github/workflows/pages.yml` validates the entries, runs `scripts/build_pages.py` and deploys `dist/` on every push to `main`. In the repository settings, Pages must use Source: GitHub Actions.

The repository must be named `lotm-project.github.io` for the site to be served at https://lotm-project.github.io. Links to Sigma rule files follow the repository name automatically (from `GITHUB_REPOSITORY` in CI).

`validate.yml` runs the schema check for every push and pull request.

## Disclaimer

Content is untested unless an entry says otherwise, results may vary, and the project is provided as is. The maintainers are not responsible for the results of use or misuse. All trademarks and registered marks belong to their owners, and the project is not affiliated with them. Read the full text in `NOTICE.md` before using anything here.

See `NOTICE.md` for scope and disclaimers and `CONTRIBUTING.md` for how to add an entry. See `LICENSE` for the license.

## License

Copyright (c) 2026 LOTM-project contributors.

Everything in this repository, including the entries, documentation, Sigma rules and scripts, is licensed under the
GNU General Public License, version 3 only (SPDX: `GPL-3.0-only`). The full text is in `LICENSE`.

In practice, the GPL requires anyone who redistributes this material, or a work based on it, to keep the copyright
notice and license text, to state their changes, and to release the result under the same license with its source.
Using the published website or API files to look something up does not trigger those terms. Whether a particular
product that bundles the data counts as a derived work is a question for the reuser's own counsel.
