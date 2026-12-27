# Claude Code Starter Pack

Five small, free [skills](https://code.claude.com/docs/en/skills) that help you spend fewer tokens and less time in Claude Code.

**Who it's for:** people new to Claude Code, especially on a Pro plan, who keep hitting limits or aren't sure what to type.

**Status: beta.** The advice follows the official docs, but nobody has measured how much this pack saves. See [Limitations](#limitations).

| Skill | What it does | Can Claude start it for you? |
| :- | :- | :- |
| `/usage-checkup` | Explains your `/usage` screen and names up to three fixes | Yes |
| `/right-size` | Suggests a model, an effort level, and whether a subagent is worth it | Yes |
| `/ask-it-right` | Turns a vague request into goal, files, limits and "done when" | No, you type it |
| `/lean-setup` | Writes or trims a short CLAUDE.md and flags unused extras | No, you type it |
| `/clean-handoff` | Helps you continue, `/compact` or `/clear`, with a note to resume from | No, you type it |

They are plain text instructions: no scripts, no network calls, no reading of environment variables.

## Install

**Mac or Linux.** Run this in your normal terminal, not inside Claude Code:

```bash
git clone https://github.com/Relisheddd/claude-code-starter-pack.git
cd claude-code-starter-pack
mkdir -p ~/.claude/skills
for s in usage-checkup lean-setup ask-it-right clean-handoff right-size; do
  if [ -e ~/.claude/skills/"$s" ] || [ -L ~/.claude/skills/"$s" ]; then
    echo "SKIPPED $s: you already have a skill with that name"
  else
    cp -R "skills/$s" ~/.claude/skills/"$s" && echo "installed $s"
  fi
done
```

**Windows (PowerShell).** Not tested yet:

```powershell
git clone https://github.com/Relisheddd/claude-code-starter-pack.git
cd claude-code-starter-pack
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
foreach ($s in "usage-checkup","lean-setup","ask-it-right","clean-handoff","right-size") {
  if (Test-Path "$HOME\.claude\skills\$s") { "SKIPPED ${s}: you already have a skill with that name" }
  else { Copy-Item -Recurse "skills\$s" "$HOME\.claude\skills\$s" -ErrorAction Stop; "installed $s" }
}
```

An existing skill with the same name is never overwritten. To update a skill later, run `git pull` inside `claude-code-starter-pack`, delete the skill's old folder from `~/.claude/skills/`, then run only the loop again from there (skip the `git clone` and `cd` lines).

To check it worked, type `/skills` in Claude Code. If the new skills are missing, run `/reload-skills` or restart. Personal skills load in every project on that computer, but not in cloud sessions.

**Remove:** delete that skill's folder from `~/.claude/skills/`.

## Use

Type the command at the **start** of your message.

| You want to | Type |
| :- | :- |
| Find out why you hit a limit | Run `/usage`, copy or screenshot it, then `/usage-checkup` and paste |
| Pick a model | `/right-size rename a function across 6 files` |
| Turn a rough idea into a clear request | `/ask-it-right the login page is broken` |
| Set up a project, or trim its CLAUDE.md | `/lean-setup` |
| Decide whether to clear the chat | `/clean-handoff` |
| Save a note before clearing | `/clean-handoff save` |
| Pick up again after clearing | `/clean-handoff resume` |

`/usage-checkup` and `/right-size` can also start from plain questions, such as "why am I hitting my limit?" or "Opus or Sonnet for this?"

The skills can't run `/usage`, `/clear`, `/compact`, `/model` or `/effort` for you. They tell you what to type. They also need Claude to reply, so if a limit has already locked you out, wait for the reset time in the message first.

## Why some skills only run when you type them

Claude normally keeps each skill's name and description in its context so it knows when to use it. The full skill loads only when it is used.

Three skills set `disable-model-invocation: true`, which keeps even the description out of context.

- **Gain:** no context used until you type the command, and no surprise starts. `/lean-setup` and `/clean-handoff` can write files, and `/ask-it-right` could otherwise interrupt any loosely worded message.
- **Cost:** Claude won't suggest or start them. You have to remember the command, or find it by typing `/`.

The other two only give advice, and beginners tend to ask those questions in plain words, so their short descriptions stay in context. To change that, add `disable-model-invocation: true` to the top section of the skill's `SKILL.md`. To let Claude start one of the other three, remove the line.

## You may not need a skill

Using a skill uses tokens too. These are built in:

- `/clear` between unrelated tasks. You don't need `/clean-handoff` if there is nothing to carry over.
- Press `f` inside `/usage`, when the hint appears, to have Claude Code act on the recommendations it can (v2.1.305 or later). Effort changes apply straight away; Claude shows you other changes first.
- `/doctor` checks your setup, including CLAUDE.md and unused extras, and asks before changing anything.
- `/init` creates a first CLAUDE.md by analysing your codebase.

## Limitations

- **Savings are not measured.** Results depend on your project and habits, and the skills themselves cost tokens to run.
- **They are instructions, not enforced rules.** The skills tell Claude to ask before editing, but Claude can make mistakes. Keep permission prompts on and read changes before you approve them.
- `/usage-checkup` only knows what you paste. The `/usage` breakdown is approximate and leaves out claude.ai and your other devices.
- `/clean-handoff` writes `HANDOFF.md` in your project. It is a summary, so check it before you clear, and don't commit it by accident.
- Models, defaults and commands change. This pack was written from docs saved in December 2026. Some commands need a recent version; run `claude update` to upgrade.

## Source docs

This is an independent project, not an official Anthropic one. It is based on these Claude Code docs:
[costs](https://code.claude.com/docs/en/costs) ·
[skills](https://code.claude.com/docs/en/skills) ·
[commands](https://code.claude.com/docs/en/commands) ·
[memory and CLAUDE.md](https://code.claude.com/docs/en/memory) ·
[model configuration](https://code.claude.com/docs/en/model-config) ·
[prompt caching](https://code.claude.com/docs/en/prompt-caching) ·
[context window](https://code.claude.com/docs/en/context-window) ·
[subagents](https://code.claude.com/docs/en/sub-agents) ·
[best practices](https://code.claude.com/docs/en/best-practices)

## Contributing

Run `python3 tests/check.py` before sending a change. It checks each skill's format and size, and that this README lists it.

[MIT licensed](LICENSE). Copyright (c) 2026 Ben Hersh.
