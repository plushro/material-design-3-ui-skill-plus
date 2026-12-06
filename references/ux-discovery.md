# UX Discovery (cheap to answer, never blocking)

## Intent menu (before discovery, only when the request is vague)

Ask with tappable options (max 4 per question, so two steps):
- Q1 "What do you want to do?": **Redesign or improve a screen** / **Make a color palette** / **Review for problems** / **Something else**.
- Q2 (only for "Something else"): **Improve button labels and error messages** / **Plan user testing** / **You decide** (review the file, then suggest the best next steps).

Skip when clear. Mapping: redesign -> bundle A, palette -> C, review -> D, text -> F, testing -> G.
Then continue with the look decision and the questions below.


Use at the start of a new app, a redesign, or "make it nicer". The user is the stakeholder and often the first real user. Goal: get the few facts that change decisions, fast.

## Rules

1. **Skip what is known.** Check the conversation, the uploaded code, and memory first (project, platform, users, native-vs-Material decision). Confirm in one line instead of asking again.
2. **Ask at most 5 questions, only what changes a decision.** Order by impact. Stop earlier if the rest would not change anything.
3. **Make answering cheap.** Use tappable options (ask_user_input_v0) and always include a **"You decide"** option. Free text only for pain points.
4. **Never block.** Any unanswered or "You decide" item becomes a labeled **assumption** in the handoff; proceed.
5. **Remember.** When memory tools exist, file confirmed, non-sensitive project facts (what the app is, who uses it, the look decision) so the next chat can confirm instead of ask.

## Question bank (pick up to 5, highest impact first)

| # | Question | Options (always add "You decide") | Decides |
|---|---|---|---|
| 1 | Look: match your desktop, own look, or a mix? | Match desktop / Own look / Mix | native vs hybrid vs Material (native-and-hybrid.md) |
| 2 | Who uses it? | Only me / A team / The public | density, wording, onboarding |
| 3 | The one thing people come to do? | free text or 2 to 4 guessed tasks | primary action, start screen |
| 4 | What is annoying or confusing today? | free text | what to fix first |
| 5 | Where does it run? | Desktop / Phone / Web / Several | layout, targets |
| 6 | Hard limits? | Keep layout / Keep colors / None | scope (only if relevant) |

## Produce (short)

1. **Look decision** and the assumptions list.
2. **Persona** (3 lines): who, goal, frustration. Mark as assumption if unconfirmed.
3. **Job:** "When ___, I want ___, so I can ___."
4. **Flow:** numbered steps from intent to done; mark steps to remove, merge or default.
5. **Screen list** with a layout recipe per screen.
6. **Open questions** and what to test with real people.

## If the user says "just do it"

State the look decision and assumptions in one line, then proceed.
