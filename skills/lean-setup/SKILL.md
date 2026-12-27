---
name: lean-setup
description: Writes or trims a short CLAUDE.md and flags unused MCP servers and plugins. For "set up my project", "make a CLAUDE.md", "my CLAUDE.md is too long".
argument-hint: "[path to a CLAUDE.md, optional]"
disable-model-invocation: true
---

Give this project a short CLAUDE.md and point out setup that costs context for nothing. Propose first; edit only after the user says yes.

## 1. Look, cheaply
- Read the file the user named. Otherwise read `CLAUDE.md`, `.claude/CLAUDE.md` and `AGENTS.md` if they exist.
- For commands, read only the README and the main build file (such as `package.json` or `Makefile`). Check that paths named in CLAUDE.md exist with one quick listing. Do not scan the codebase.
- Never open `.env` or other secret files.
- If you see a password or key in these files, say so in your first reply.
- Ask at most two questions in total, including any about contradictions, such as "What do you keep having to correct?", then wait.

## 2. Decide what belongs
Keep a line only if Claude needs it in every session:
- exact install, test, single-test and lint commands
- decisions and gotchas that are not in the code
- corrections the user has made twice

Fix or flag for removal:
- file layouts, dependency lists and architecture tours
- vague lines ("write good code") and duplicates
- contradictions: ask which one is right
- commands or paths that no longer exist: replace with the real one if the build file shows it
- passwords and keys
- long procedures: suggest a skill, whose full text loads only when used
- rules for one folder: suggest `.claude/rules/` with `paths:`

Aim for about 20 lines; the docs say to stay under 200. Splitting into `@path` imports does not save context. If there is little worth saying yet, write little; don't pad.

**If there is an `AGENTS.md` but no CLAUDE.md:** Claude may already be reading it, and adding a CLAUDE.md stops that. Suggest trimming `AGENTS.md`, or start the new CLAUDE.md with `@AGENTS.md`.

## 3. Show, ask, then edit
Show the full new file, or a before/after of each change, with one short reason each. Ask "Apply these?" and wait. Apply only what is approved.
Afterwards, say that changes to CLAUDE.md load after `/clear`, `/compact` or a restart.

## 4. Extras, only if they added MCP servers or plugins
You cannot run these yourself. Suggest `/skill-doctor` for unused skills and plugins, and `/mcp` for the server list. For anything they don't use, point to `/mcp disable <server>` or the `/plugin` menu. By default MCP tool details load only when needed, so an idle server may cost little; say so.
