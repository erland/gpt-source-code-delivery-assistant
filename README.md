# Source Code Delivery Assistant

Adds, repairs, and executes a lightweight AGENTS.md-based delivery workflow for source-code ZIP files. The repository is the source of truth.

## Runtime usage

Choose one mode: INSTALL workflow files, REPAIR workflow files, or EXECUTE exactly one next incomplete step. Supply the source ZIP and optionally a delivery plan. The assistant must preserve the ZIP root shape, leave application code untouched in INSTALL/REPAIR unless explicitly requested, and return a real updated ZIP.

Six peer distributions are built from the same behavior and five Knowledge templates:

- ChatGPT Chat: attach the Chat ZIP and ask to use START-HERE.md.
- ChatGPT Plugin: install the Plugin package.
- Claude Project: import the Project instructions and knowledge.
- Claude Skills: import the Skill package.
- Claude Plugin: install the Plugin distribution.
- OpenCode: unpack the workspace distribution.

All hosts need real source ZIP access, file editing and ZIP packaging; tests depend on available execution facilities. No custom runtime engine is needed. Native installation and end-to-end operation require host acceptance testing. The old Custom GPT archive is retired.

## Source and build

- gpt-project.yaml: canonical project configuration.
- gpt-instructions.md: authoritative behavior; precedence, mode routing, eight-state EXECUTE workflow and mandatory ZIP delivery.
- conversation-starters/: original starter prompts.
- knowledge/: five workflow templates.
- evals/instruction-adherence/: eight original model-neutral behavior cases.
- docs/development-plan.md and STATUS.md: migration status.
- MIGRATION-REPORT.json: original inventory and migration evidence.

The build tooling is the canonical GPT Byggaren 1.7.1 distribution engine, installed in the source project. Python 3.12 with PyYAML and jsonschema is required.

```bash
export PYTHONDONTWRITEBYTECODE=1
python -m pip install PyYAML jsonschema
python scripts/validate_instruction_adherence.py
python scripts/lint_gpt_project.py --project-root .
python scripts/build_distributions.py --project-root . --version "$(cat VERSION)"
python scripts/validate_distributions.py --project-root .
python scripts/validate_generated_delivery.py --project-root . --require-current-targets --project-zip "dist/source-code-delivery-assistant-project-$(cat VERSION).zip" --dist-dir dist --version "$(cat VERSION)"
python scripts/validate_projected_behavior.py --version "$(cat VERSION)"
```

Run lint in a clean source tree before build. The same workflow builds on pushes, pull requests, manual runs and published GitHub releases. Release tags determine artifact versions; normal builds read VERSION. Each build produces the project ZIP, six runtime ZIPs, SHA256SUMS.txt and DELIVERY-MANIFEST.json.
