---
name: v-dev
description: "Run this existing project locally, start the dev stack, show the app or restore localhost. For new projects use v-scaffold."
---

# Start and verify local services

Read project startup instructions, runtime pins, lockfiles, workspace packages and the actual script definitions. Prefer a verified project launcher. Check its effects before execution, especially reseeding, migrations, network exposure or use of production credentials. For Python use the project environment. For native apps identify the actual scheme or executable.

1. Map only required services, ports, health paths and environment key names. Check presence without printing values. Keep local data separate from production. Do not auto-reset databases or overwrite configuration.
2. Check listeners and their working directories (on macOS use lsof -nP -iTCP:PORT -sTCP:LISTEN then lsof -a -p PID -d cwd). Reuse a healthy matching instance. Leave unrelated processes alone. If changing ports, check API origins, proxies and callback URLs together.
3. Start missing services in dependency order on loopback. Track commands, working directories, session handles and owned PIDs. Wait for readiness with bounded retries, inspect the first actionable error on failure and stop retrying unchanged commands. Use v-triage for runtime errors and v-venv-doctor for Python environment failures.
4. Verify an expected response or rendered screen and a representative read-only API request where applicable. An open port alone proves little. Open the requested view when asked. For a temporary check stop only processes started for it. Leave requested development sessions running where supported.

Return usable URLs or app name, service status, verification limits and how to stop owned services. Identify any session lifetime limit.
