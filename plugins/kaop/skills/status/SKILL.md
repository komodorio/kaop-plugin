---
name: status
description: Answer "Is KAOP working?" on this laptop. Shows who is signed in to KAOP, whether KAOP answers, whether the gateway route is on, when the last session was sent, how many wait to be sent and the plugin version. Use when someone asks whether KAOP works, whether they are signed in, or why their sessions are missing. Claude Code only.
---

Run this command and show its answer as it is, then say in one sentence what to do next if something is wrong.

```sh
"${CLAUDE_PLUGIN_ROOT}/program/kaop" status --data-dir "${CLAUDE_PLUGIN_DATA}"
```

In PowerShell, put `& ` before the command.

The command only reads, and always succeeds, even when KAOP cannot be reached. In Codex it is not available: say so.
