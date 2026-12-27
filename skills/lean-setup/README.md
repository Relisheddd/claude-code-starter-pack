# Lean Setup: Write or Trim Your CLAUDE.md

Writes or trims a short CLAUDE.md and asks before changing anything.

**Who it's for:** new users with no CLAUDE.md or a bloated one. **Status: beta.** Savings are not measured, and it has not yet been tried as an installed skill in a live session.

- Reads your CLAUDE.md, README and build file.
- Proposes a shorter version with reasons.
- Edits only after you approve.

## Install

Copy this `lean-setup` folder into `~/.claude/skills/` (Windows: `$HOME\.claude\skills\`). Don't overwrite an existing skill with the same name. It works on its own.

## Use

```
/lean-setup
```

**Files:** Reads CLAUDE.md, AGENTS.md, README and the build file. Writes CLAUDE.md after approval. No scripts or network calls.

**Limit:** Check the proposed changes before approving. /doctor and /init overlap with this.

MIT licensed. Part of the Claude Code Starter Pack. Not an official Anthropic project.
