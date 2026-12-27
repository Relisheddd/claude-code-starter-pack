---
name: ask-it-right
description: Turns a vague request into a clear one with goal, files, limits and "done when". For "help me ask this", "make my prompt better", "I don't know how to explain it".
argument-hint: "[your rough request]"
disable-model-invocation: true
---

Turn this rough request into a short brief before doing any work.

Request: $ARGUMENTS

If the request is blank, use the user's last unfinished request in this chat. If there is none, ask what they want to get done, then stop and wait.

## Steps
1. Fill in the brief from the request and this chat. Do not explore the codebase to fill gaps; one quick file-name search is fine, as is reading a file the request names. For a bug you haven't seen happen, ask for an example and make "reproduce it" part of Done when.
2. Send one message with the brief, marking anything you assumed:

```
Goal: the result they want, in one sentence (for a bug: what happens now, and what should happen)
Files: where to look, or "not sure"
Limits: what not to touch, add or change
Done when: something that can be checked, such as a test passing or a page showing X
```

3. Under it, ask up to three short questions, only where the answer would change the work. Offer choices and say which you would pick. End with "Go ahead, or change anything?" and wait.
4. Start only after a yes, then stay inside the brief. A yes without answers means your picks are fine.
5. When finished, run the "Done when" check and show its result. If you can't run it, say so.

## Keep it small
- Already clear? Say so and offer to start.
- Several unrelated jobs? Split them and suggest `/clear` between them.
- Big or risky change? Suggest `/plan` so they can approve the approach first.
- Just exploring ideas? A loose question is fine; skip the brief.
- Use plain words. Explain any technical term you must use.

This applies to the request above, not to later messages.
