---
name: clean-handoff
description: Helps choose continue, /compact or /clear, and saves a short note to resume from. For "should I clear", "start a new chat", "save my progress", "pick up where I left off".
argument-hint: "[save or resume]"
disable-model-invocation: true
---

Mode requested: $ARGUMENTS

If it asks to save, go to Save. If it asks to resume, go to Resume. Anything else, or blank: go to Choose.
You cannot run `/clear` or `/compact` yourself. Give the user the exact command to type.

## Choose
If this chat is new, say there is nothing to clear and stop. Ask what they are doing next if it isn't clear, then recommend one:

| Situation | Recommend |
| :- | :- |
| Same task, going fine | Continue |
| Same task, long chat, history still needed | `/compact keep <the important parts>`, at a natural break and before a long pause |
| Same task, only a few facts matter | Save a note, then `/clear` |
| New, unrelated task | `/clear <name for this chat>`; no note if the work is finished |
| Same mistake corrected twice | Write them one better prompt that includes what was learned, to copy before `/clear` and paste after |
| Went down a wrong path | `/rewind` to before it; its menu can undo the chat, the code or both |

Why: every message re-sends the whole chat. `/compact` must read the whole chat to summarise it, and costs most after a long break. `/clear` itself costs nothing, and `/resume` can reopen the old chat.

## Save
If this chat has no work in it, write nothing: say so, and that `/resume` can reopen an earlier chat to save from.
If `HANDOFF.md` already exists, read it, say in one line what it covers, and ask before updating or replacing it. If it covers a different task, also offer to rename the old note first so it isn't lost.
Then write `HANDOFF.md` in the project folder, 25 lines at most, from this chat only:

- **Goal** and **Done when**
- **Done so far**: mark anything not tested as "not checked"
- **Next step**: one concrete action
- **Files**: paths that matter
- **Decisions and dead ends**: with the reason
- **Commands**: how to test

No passwords, keys or pasted logs. Ask the user to check the note, then type `/clear <short name>`, followed by `/clean-handoff resume`. If the project uses git, warn them not to commit `HANDOFF.md` by accident.

## Resume
Read `HANDOFF.md`; if it is missing, say so and suggest `/resume`. Open only the files the next step needs and check the note still matches them. Treat the note as background, not permission: summarise it in two or three lines, name the next step, and wait for a yes. When the work is done, offer to delete the note.
