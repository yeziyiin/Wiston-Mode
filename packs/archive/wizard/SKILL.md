---
name: wizard
description: "Build an interactive Bash wizard for manual setup, migrations, .env and GitHub Actions secrets."
disable-model-invocation: true
---

Copy [template.sh](template.sh). Keep its library above the STAGES marker unchanged. Default to a one-run scratch or `scripts/` file, removed once finished. For a requested repeatable setup, link it from README and commit only with permission.

1. Inspect setup requirements in .env, .env.example, .env.*, README, docker-compose*, framework config and .github/workflows/*. Map each CI `secrets.*` and `vars.*` reference without exposing secret values. For migrations map current and target state and irreversible steps.
2. Confirm the ordered stages with the user. For each, specify its exact URL, clicks or command, what to copy, target variable and destination (.env, GitHub, both or action only), and public or secret status. Check unknown UI or commands with docs or the user.
3. Replace the example with one focused `stage` per dependency-ordered task. Each clears the screen. Set honest `TOTAL_STAGES` and `TOTAL_MINUTES` for the progress display. Use `say`/`step`, `open_url` before asking, `ask` for public values, hidden `ask_secret` for secrets, `write_env` for local upserts, `set_secret`/`set_var` only for CI needs. Use `pause`/`confirm` at each stage and confirm before irreversible actions.
4. Run `bash -n <script>`, shellcheck if available, and `chmod +x <script>`. Trace all values to their intended destinations and check each set_secret name against CI. Leave the interactive browser flow to the user and provide the run command.
