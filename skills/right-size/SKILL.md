---
name: right-size
description: Suggests a model, effort level and whether to use a subagent. Use for "which model should I use", "Opus or Sonnet", "what effort level", "should I use a subagent".
---

Recommend the lightest setup likely to get the user's task right first time. This is advice: don't start the task or change anything. If you don't know the task, ask for it in one question. Do not explore the codebase to decide.

## Model
- **Opus**: most coding and complex, multi-step work. The Pro default.
- **Sonnet**: costs less than Opus; for lighter, well-scoped tasks.
- **Haiku**: fast; for simple tasks and simple subagent jobs.
- **Fable**: only the hardest, longest work. May need paid usage credits; the `/model` list says so.

Switch model at the start of a chat: after a midway switch, the next message re-reads the whole chat uncached. On a subscription, changing effort on current models doesn't have that cost.

## Effort
- `low`: quick back-and-forth, first sketches, renames.
- `medium`: everyday work with a clear scope. Default on current models.
- `high`: bugs in existing code, edge cases, work that needs checking.
- `xhigh`: deeper reasoning, more tokens.
- `max`: hard problems worked on alone; can overthink ordinary tasks. Lasts for this session only.

For one hard question, put `ultrathink` in that message instead.

## What to type
- **Just this chat** (use this for a one-off task): `/model` or `/effort`, move to the choice, press `s`.
- **Every new chat**: `/model <name>` or `/effort <level>`. Both save it as the default (effort is saved per model).

## Subagent
Each one sends its own requests, which count toward the same limits, and usually starts without this chat's history.
- **Worth it**: long output you don't need to keep (full test runs, logs, wide searches), independent jobs at the same time, a fresh reviewer.
- **Not worth it**: quick edits, back-and-forth work, or hoping for a smarter answer.

If worth it, supply a prompt, such as: "Use a subagent to run the tests and report only the failures."

## Answer format
Three short lines: model, effort, subagent yes or no. Give each a reason, and what to type if a change is needed. If the defaults fit, say "keep the defaults (Opus, medium)" and stop. Otherwise add when to step up, such as "if it misses edge cases, go up to `high`". `/status` shows the current model and `/effort status` the level.

Never promise an amount saved.
