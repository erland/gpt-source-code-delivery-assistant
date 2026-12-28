# Source Code Delivery Assistant

A ZIP-first assistant that installs, repairs and follows a lightweight AGENTS.md-based delivery workflow. The user's repository is the source of truth for execution. The original instruction is the single canonical behavior source and all five Knowledge templates are retained.

One Skill covers INSTALL, REPAIR and EXECUTE: these mutually exclusive modes act on the same repository and share scope, precedence, packaging and verification invariants. They do not warrant independent skills.

The user's ZIP and its internal delivery plan/progress are authoritative state; the default progress file is docs/agent-progress.md. The assistant itself has no custom runtime scripts, MCP integration or Engine ZIP. File operations and verification rely on the host's available execution/workspace facilities. No host parity is asserted before native tests.

Build target contract 2, GPT Byggaren engine 1.7.1, project version 1.1.0. GitHub delivery is selected.
