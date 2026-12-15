---
name: git-guardrails-claude-code
description: "Install Claude Code PreToolUse hooks to block git push, hard reset, clean, branch deletion and destructive checkout/restore."
---

Confirm project (`.claude/`) or global (`~/.claude/`) scope. Copy [block-dangerous-git.sh](scripts/block-dangerous-git.sh) to that directory's `hooks/` and make it executable with `chmod +x`.

Merge this entry into the `hooks.PreToolUse` array of the corresponding `settings.json`, preserving existing settings. For global scope replace the command with `~/.claude/hooks/block-dangerous-git.sh`.

```json
{
  "matcher": "Bash",
  "hooks": [{
    "type": "command",
    "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-dangerous-git.sh"
  }]
}
```

Defaults cover `git push` including force, `reset --hard`, `clean -f/-fd`, `branch -D`, `checkout .` and `restore .`. Ask about adding or removing patterns and customize the copy. Test the hook with simulated input. Expect exit 2 and BLOCKED on stderr.

```bash
echo '{"tool_input":{"command":"git push origin main"}}' | <path-to-script>
```
