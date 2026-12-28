# Status — 1.1.0

Migration build candidate, not released. Canonical engine 1.7.1. Local deterministic checks are required by the CI workflow. Native host acceptance and GitHub Actions execution are outstanding. Original source code delivery behavior and eight eval cases are retained. The legacy Custom GPT-only distribution was retired; six current targets are configured.

## Local verification
- Builder self-test: PASS.
- Canonical lint: zero errors, one intentional warning (the existing plan-placeholder behavior, not an unfinished instruction).
- Original instruction-adherence contract: all eight cases present and validated.
- Six runtime builds and canonical distribution validation: PASS.
- Domain projection regression and generated delivery checks: PASS.
- Actual language-model execution, host ZIP operations and GitHub CI: unverified.
