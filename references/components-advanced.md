# Advanced Components

## Data tables
- Align text left, numbers right; use tabular figures; header labels match alignment.
- Row height 40 to 52 (density option for power users); sticky header; hover and selected state (secondaryContainer).
- Sortable columns show direction icon; default sort is meaningful.
- Provide empty, loading (skeleton rows) and error states; pagination for exact navigation, infinite scroll only for feeds.
- Keyboard: arrows move, Space selects, Enter opens. Do not make color the only difference between rows.

## Lists with progress (queues, downloads)
- One row per item: thumbnail/icon, title (2 lines max), status text, progress bar, row actions (cancel, retry, open).
- Show state in words ("Queued", "Downloading 42%", "Done", "Failed: reason") plus an icon.
- Aggregate summary on top ("3 of 5 done"); allow cancel all; keep finished items until cleared.

## Pickers
- Prefer native date/time pickers; allow typed input as a fallback; accept sensible formats and show an example.
- Time ranges: validate end after start and show the error inline.

## Onboarding and empty states
- Prefer a good empty state with one action over a multi-step tour. If a tour is needed: max 3 steps, skippable, never blocks.
- Contextual tips appear next to the feature once, dismissible.

## Notifications
- In-app: inline status or snackbar for non-critical, short, auto-dismiss after about 4 to 10 seconds with an optional action. Errors that need action stay visible.
- System notifications only when the window is not focused and the result matters (task finished).

## Search and filter
- Search field at the top of lists with more than about 20 items; filter chips for a few common facets; show active filters and a clear action.

## Drag to reorder
- Provide a visible handle and a keyboard alternative (move up/down); show drop position clearly.

## Tooltips and context menus
- Tooltips: short, for icon-only controls and truncated text; never the only place for required information.
- Context menus: duplicates of visible actions, not the sole access.

## Undo
- Prefer undo to confirm for reversible actions ("Removed. Undo"); confirm only for irreversible ones.
