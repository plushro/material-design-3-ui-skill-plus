# Usability Testing Kit

Claude cannot run tests. The user runs them; Claude prepares the sheet and analyzes the notes. Three levels, pick by effort.

| Level | Effort | Strength |
|---|---|---|
| A. 10-minute test, 3 people | 30 min total | good for obvious problems |
| B. Full test, 5 people | 2 to 3 hours | finds most major problems |
| C. Walkthrough, no people | 20 min | **weaker**: finds obvious flaws, not what real users misunderstand |

Printable sheet: `assets/usability-test-sheet.html` (open in a browser, then Print). It has tasks, a notes table for 3 people, and the severity key.

## A. 10-minute test (3 people)

1. Pick **2 or 3 tasks** written as goals ("Save this video as audio in your Music folder"), not clicks.
2. Each person: say "We are testing the app, not you. Think aloud. I will not help." Give task 1, watch silently, note the first hesitation and any error. Repeat for the other tasks.
3. After each task ask: "How easy was that, 1 to 5? What did you expect?"
4. End: "What was most confusing?" Total about 10 minutes.

## B. Full test (5 people)

Same flow with 3 to 5 tasks, a warm-up question ("How do you do this today?"), and 20 to 30 minutes per person. If stuck for about a minute, ask "What are you looking for?" then move on.

## Paste-back template (send this to Claude)

```
App/screen:
Participant 1: Task 1 [done/failed, seconds] | hesitated at ___ | said "___" | rating __/5
Participant 1: Task 2 ...
Participant 2: ...
Participant 3: ...
Top complaints in their words:
```

## How Claude analyzes it

1. Group notes into problems; count how many people hit each one. Seen by 2 or more people = real.
2. Rate severity 0 to 4 (0 none, 1 cosmetic, 2 minor, 3 major, 4 blocker).
3. Priority = severity x number of people. Output: top 5 problems, evidence (quote/time), proposed fix, what to retest.

## C. Walkthrough with no people (weaker)

Walk the flow as a first-time user. For **every step** answer four questions:
1. Will the user know what to do here?
2. Will they see the control that does it?
3. Will they connect that control to their goal?
4. After acting, will they see progress or feedback?
Any "no" is a finding. Then run the heuristics review in `ux-core.md`. Label the result "walkthrough only, not user-tested" in the handoff.
