# Layout Recipes (what "nice" looks like)

Use this reference when you must decide the **structure** of a screen, not just style it. Pick the closest recipe, then adapt. A recipe is a starting composition with proven hierarchy; the tokens (color, type, shape) come from the other references.

Spacing numbers are px/dp on a 4-step rhythm. "Margin" = distance from window edge to content.

---

## 1. Start / hero input screen (one thing to paste, search or pick)

Use for: URL downloaders, converters, search-first tools, "drop a file" tools.

```
            (  logo mark 72  )
               App name          <- Headline Small, centered
        One-line helper sentence  <- Body Medium, onSurfaceVariant, centered
 [  rounded input (pill, surfaceContainer)  ] [ Primary ]
              status / error line (inline)
```

- Content is vertically centered with flexible space above and below. Nothing else on screen.
- Input: 44 to 48 high, fully rounded (search-bar style), `surfaceContainer` fill, no border until focus, 2 px `primary` border on focus. The primary button sits beside it, same height, disabled until the input is valid.
- The logo mark is a simple icon in a `primaryContainer` circle. It gives identity without imagery.
- Errors appear in the status line under the input (container + icon + text), never in a dialog.
- Autofocus the input. Enter submits.
- Pitfall: adding recent items, tips and settings here. Put history in a secondary view.

## 2. Media detail / "configure then act" screen

Use for: video/audio/file preview with options, import review, export options.

```
 [<- Back]                                   [Secondary text action]
 +---------------- card (surfaceContainer, radius 16) ----------------+
 |  [ thumbnail, rounded 12, fills card width ]                       |
 |  Title (Title Medium, wraps to 2 lines)                            |
 |  Metadata (Body Medium, onSurfaceVariant)                          |
 +--------------------------------------------------------------------+
 [ Option A | Option B ]            <- segmented control, 2 to 5 options
 Label
 [ select ............................ v ]
 Optional advanced  v                <- text button toggle, collapsed
 [        PRIMARY ACTION (full width, 48)        ]
 status line / progress
```

- One **card** is justified here: it contains one object (the item being acted on). Do not card the options.
- Top row: Back on the left (text button), one low-emphasis action on the right.
- Mutually exclusive 2 to 5 choices use a **segmented button**, not a dropdown. Longer lists use a select.
- Advanced controls collapse behind a text-button toggle, and values apply **only when expanded**.
- Primary action is the only filled button on screen. While busy it becomes a Cancel button (error-container role) and progress replaces the status line in the same spot.
- Pitfall: placing the thumbnail beside the title in a tiny size. A full-width thumbnail is what makes the screen feel designed.

## 3. Settings

```
 Settings                              <- Headline Small
 Section label                         <- Label Medium, primary
  Row title                      [switch]
  Supporting text (onSurfaceVariant)
  ----------------------------------   <- outlineVariant divider, optional
 Section label
  Row title                         value >
```

- Group rows by section label. Dividers only between logically different groups; spacing does most of the work.
- Switch for immediate on/off. Select/segmented for choice. Never a checkbox + "Apply" for something that can apply instantly.
- Row height 56 (one line) to 72 (two lines). Whole row is the hit target.
- Destructive actions (reset, delete data) go in their own last section, outlined/text style in the error color, with confirmation.

## 4. List-detail (desktop and wide windows)

```
 +------------------+--------------------------------------+
 | Search           |  Detail title                        |
 | item             |  detail content, max readable width  |
 | item (selected)  |                                      |
 | item             |  [Primary action]                    |
 +------------------+--------------------------------------+
   list 280 to 360            detail flexible
```

- Selected list item uses `secondaryContainer`; hover uses an 8% state layer.
- Under about 600 wide collapse to one pane with a Back navigation.
- Keyboard: arrow keys move selection, Enter opens, Esc returns.
- Pitfall: stretching a one-column form across a wide window. Cap reading width (about 560 to 720) and center or pane it.

## 5. Form / wizard

- One column, labels above fields, 16 gap between fields, 24 between groups.
- Required info first; optional info collapsed or on a later step.
- Validate on blur and on submit. Show the error under the field with an icon and text, and keep the typed value.
- One filled primary button at the bottom (or right in a dialog), cancel as text button.
- Multi-step: show "Step 2 of 4" as text and a thin progress indicator, not tabs.

## 6. Overview / dashboard

- Lead with the 1 to 3 numbers or states the user came for (large Display/Headline values with a Label Medium caption).
- Group secondary content into at most 2 to 3 sections with section labels.
- Use `surfaceContainer` tiles only for metrics that stand alone. A table or list needs no card.
- Every chart needs a direct label or legend and a text/table alternative.

## 7. Empty, loading and error states (any screen)

- **Empty:** illustration or icon (optional), one sentence saying what belongs here, one primary action to fill it.
- **Loading:** show the layout skeleton or a progress indicator in the exact place content will appear. Determinate progress when the amount is known.
- **Error:** what happened in plain words, what to do next, and a retry action. Inline, near the cause.

## 8. Confirmation dialog

Use only for decisions that are hard to undo or that block. Title states the action ("Delete 3 files?"), body states the consequence, buttons are specific verbs ("Delete", "Keep"), not "OK/Cancel". Never use a dialog for routine success.

---

## Choosing a recipe quickly

| The screen is mostly...            | Recipe |
|------------------------------------|--------|
| one input that starts the task     | 1 Start / hero |
| one item plus a few options        | 2 Media detail |
| many independent preferences       | 3 Settings |
| browsing many items with a preview | 4 List-detail |
| collecting structured input        | 5 Form / wizard |
| monitoring numbers/status          | 6 Overview |

## Making a recipe feel designed, not generic

1. One focal element per screen (the hero input, the thumbnail card, the primary button).
2. Generous margins (24 to 32) and consistent 12/16 gaps. Crowding reads as cheap.
3. Two surface levels only: page `surface` and one `surfaceContainer` tier.
4. One accent role (primary) used sparingly. If everything is tinted, nothing is.
5. Real content in the mock (a real-length title, real data) so wrapping and truncation are visible.
