# Claude Code Usage Checkup: Why Am I Hitting My Limit?

Explains your /usage screen in plain words and names up to three fixes.

**Who it's for:** new Claude Code users who keep hitting limits. **Status: beta.** Savings are not measured, and it has not yet been tried as an installed skill in a live session.

- Explains each part of the /usage screen.
- Picks up to three fixes, biggest first.
- Gives the command to type, where there is one.

## Install

Copy this `usage-checkup` folder into `~/.claude/skills/` (Windows: `$HOME\.claude\skills\`). Don't overwrite an existing skill with the same name. It works on its own.

## Use

```
/usage-checkup (then paste your /usage screen)
```

**Files:** Reads only what you paste. Writes nothing. No scripts or network calls.

**Limit:** It cannot run /usage itself.

MIT licensed. Part of the Claude Code Starter Pack. Not an official Anthropic project.
