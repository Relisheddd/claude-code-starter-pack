# Clean Handoff: Continue, Compact or Clear?

Helps you choose what to do with a long chat and saves a note to resume from.

**Who it's for:** users who don't know when to clear a chat. **Status: beta.** Savings are not measured, and it has not yet been tried as an installed skill in a live session.

- Recommends continue, /compact or /clear.
- Saves a short HANDOFF.md before you clear.
- Resumes from the note in a new chat.

## Install

Copy this `clean-handoff` folder into `~/.claude/skills/` (Windows: `$HOME\.claude\skills\`). Don't overwrite an existing skill with the same name. It works on its own.

## Use

```
/clean-handoff save
```

**Files:** Reads and writes HANDOFF.md in your project. No scripts or network calls.

**Limit:** It cannot run /clear or /compact itself. Check the note before clearing.

MIT licensed. Part of the Claude Code Starter Pack. Not an official Anthropic project.
