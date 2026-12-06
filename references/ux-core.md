# UX Core: Review, Writing, Structure

Three short UX tools in one file. Jump to the section you need.

## Heuristics and laws (review checklist)

Use to review a screen or flow. Score each finding with the severity scale at the bottom.

### Nielsen's 10 usability heuristics (quick checks)

1. **Visibility of system status:** is there feedback for every action (loading, progress, done)?
2. **Match with the real world:** plain words the user uses, not internal names.
3. **User control and freedom:** can they cancel, undo, go back, escape?
4. **Consistency and standards:** same thing looks and acts the same; follows platform conventions.
5. **Error prevention:** disable or constrain invalid actions; confirm only destructive ones.
6. **Recognition rather than recall:** options visible; defaults and recents; labels not memory.
7. **Flexibility and efficiency:** shortcuts, defaults, paste/drop for experts without hurting novices.
8. **Aesthetic and minimalist design:** every element earns its place.
9. **Help users recover from errors:** plain message, cause if known, next step, retry.
10. **Help and documentation:** rarely needed; contextual and short when it is.

### Laws worth applying

| Law | Meaning | Use |
|---|---|---|
| Hick | More choices, slower decisions | limit options, group, default the common one |
| Fitts | Bigger and closer targets are faster to hit | large primary button, edges/corners for frequent actions |
| Jakob | Users expect your app to work like others they know | follow platform and common patterns |
| Doherty | Feedback within about 0.4 s keeps flow | show progress or skeleton immediately |
| Progressive disclosure | Show advanced options on demand | collapsed sections (apply values only when open) |
| Peak-end | Users remember the high point and the end | make completion clear and pleasant |
| Von Restorff | The different item is remembered | one filled primary action |
| Cognitive load | Working memory is small | chunk, label, reduce simultaneous choices |

### Review procedure

1. List the user's task and walk the screens as that user.
2. For each screen, check the 10 heuristics; write findings as "where, what, why it hurts".
3. Rate severity, then fix in order of severity and frequency.

Severity: 0 not a problem, 1 cosmetic, 2 minor, 3 major (fix before release), 4 blocker.

### Critique template

`Screen | Finding | Heuristic | Severity | Fix`

## UX writing

Words are UI. Use for labels, messages, empty states, confirmations, onboarding.

### Rules

- Say what the user can do or what happened, in plain words. No internal jargon, no codes first.
- Buttons: verb + object ("Download video", "Save as...", "Delete 3 files"). Avoid "OK", "Submit", "Yes/No".
- Errors: **what happened + why if known + what to do now**, with a retry action. No blame, no "Oops", no all caps.
- Keep one idea per sentence; front-load the important word; 5 to 12 words for messages.
- Sentence case everywhere; consistent terms (pick "video" or "clip", not both).
- Do not build sentences by concatenating pieces (breaks translation).
- Empty state: what belongs here + one action to fill it.
- Destructive confirm: title states the action and object; body states the consequence; buttons name the actions.
- Tone: calm, direct, friendly; no humor in errors.
- Never rely on color alone: prefix status with a symbol or word ("Error:", ✓).

### Before / after

| Before | After |
|---|---|
| Download failed. | Couldn't download this video. Check your connection and try again. |
| Error | Couldn't load formats for this link. Check the URL and try again. |
| Please paste a video URL. | Paste a video link to continue. |
| Invalid input | Enter a time like 00:01:30. |
| Are you sure? OK / Cancel | Delete 3 files? This can't be undone. [Delete] [Keep] |
| No data | No downloads yet. Paste a link to start. |
| Submit | Save settings |

### Length and layout

- Buttons 1 to 3 words. Labels 1 to 3 words. Helper text one line.
- Allow 30%+ growth for translation (see localization.md).
- Truncate long dynamic text (titles) with an ellipsis and give the full text in a tooltip.

## Information architecture and navigation

Use when deciding what content/features exist, how they are grouped, named and reached.

### Method

1. List every feature/content item the user needs (from the discovery job statements).
2. Group by the user's task, not by your code structure. Card sorting with 5 users beats guessing.
3. Name groups with user words. Test names: could someone guess what is inside?
4. Order by frequency and importance; the common path needs the fewest steps.
5. Choose navigation by item count and depth.

### Choosing navigation

| Situation | Pattern |
|---|---|
| One task, few steps | single screen or short flow, no nav |
| 2 to 5 equal top-level areas | tabs or segmented control (desktop: sidebar or tabs) |
| 4 to 8 areas, desktop/wide | navigation rail/sidebar |
| Many items to browse | list-detail with search and filters |
| Rare settings | one Settings screen, grouped by section label |

### Rules

- Keep depth to 2 levels for small tools; 3 is the practical maximum.
- Put the primary task on the first screen. Do not hide it behind a menu.
- One place for each thing. Duplicate entry points confuse.
- Show where the user is (title, selected item) and how to go back.
- Search when there are more than about 20 items.
- Settings are for things set once; do not bury common actions there.

