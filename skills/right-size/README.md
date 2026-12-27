# Right-Size: Which Claude Model and Effort Level?

Suggests a model, an effort level and whether a subagent is worth it.

**Who it's for:** new users who aren't sure whether to pick Opus, Sonnet or Haiku. **Status: beta.** Savings are not measured, and it has not yet been tried as an installed skill in a live session.

- Suggests a model for your task.
- Suggests an effort level.
- Says whether a subagent is worth its extra tokens.

## Install

Copy this `right-size` folder into `~/.claude/skills/` (Windows: `$HOME\.claude\skills\`). Don't overwrite an existing skill with the same name. It works on its own.

## Use

```
/right-size rename a function across 6 files
```

**Files:** Reads your task description. Writes nothing. No scripts or network calls.

**Limit:** Model names reflect docs saved December 2026.

MIT licensed. Part of the Claude Code Starter Pack. Not an official Anthropic project.
