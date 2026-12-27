---
name: usage-checkup
description: Explains /usage output and picks the top fixes. Use for "why am I hitting my limit", "what is using my tokens", "explain my usage".
---

Explain the user's `/usage` screen in plain words and name up to three fixes that matter most.

You cannot run `/usage` yourself. If its output is not in the chat, ask the user to run it, press `w` for the last 7 days (in VS Code, choose Week), and paste the text or a screenshot. Then stop and wait. Do not read files or guess at numbers.

## How to read it
- **Plan usage bars**: how much of the plan's limits is used.
- **Session, "Estimated cost"**: not a bill on a Pro plan.
- **Attribution**: share of recent usage from skills, subagents, plugins and MCP servers.
- **Recommendations**: the share is how much usage the row applies to, not how much the fix saves. Rows overlap, so shares can add up to more than the whole.
- The breakdown is approximate and covers this computer only, not claude.ai or other devices.
- "rate limited until..." inside `/usage` means the figures can't be refreshed yet, not that work is blocked.

## Pick fixes
Start with the recommendation rows that have the largest share. If a row names a command, give that exact command. Otherwise use this table, and only for what the output shows:

| It shows | Suggest |
| :- | :- |
| Long context | `/clear` between unrelated tasks; `/compact <what to keep>` to stay on one task |
| Cache misses | Start fresh instead of returning to a big old chat after a long break. Change models at the start of a chat, not midway |
| Large CLAUDE.md | Trim the file the row names, keeping only what every session needs (`/doctor` can help) |
| High effort | `/effort medium`. A typed level becomes the saved default (except `max`), so never suggest a level above what they normally use |
| Subagents | Keep quick or back-and-forth work in the main chat; ask for Haiku on simple subagent jobs |
| A skill, MCP server or plugin | It was used, not idle. Turn it off in `/skills`, `/mcp` or `/plugin` only if they can do without it. `/skills` can't switch off plugin skills (use `/plugin`) |
| Loops | If no longer needed, close the session running it |

No recommendation rows? Say nothing stands out, and don't invent a fix.

If the footer shows an `f to fix` hint, mention it first: reopen `/usage` and press `f`. `/effort` rows run at once, Claude shows other changes before making them, and `run /...` rows are left for the user to type.

## Answer format
1. One or two sentences: what is using the most.
2. Up to three fixes, biggest first, each with the exact command to type, if there is one.
3. Anything important the output does not tell you.

Never promise an amount saved. Change nothing yourself.
