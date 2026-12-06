# Web / CSS Recipes (not render-tested in this skill)

Patterns for web. Generate tokens with `python scripts/palette.py palette SEED --format css`, then verify in a real browser (screenshots at 360, 768, 1280 wide, light and dark).

```css
:root { /* light roles from palette.py */ --md-primary:#006874; --md-on-primary:#fff; --md-surface:#f5fafb; --md-on-surface:#171d1e; --md-surface-container:#e9eff0; --md-outline:#6f797a; --md-error-container:#ffdad6; --md-on-error-container:#410002; }
@media (prefers-color-scheme: dark) { :root { /* dark roles */ } }
body { background:var(--md-surface); color:var(--md-on-surface); font:400 16px/1.5 system-ui, sans-serif; }
.btn { min-height:40px; padding:0 24px; border-radius:20px; border:2px solid transparent; font-weight:500; }
.btn--filled { background:var(--md-primary); color:var(--md-on-primary); }
.btn--filled:hover { background:color-mix(in srgb, var(--md-primary) 92%, var(--md-on-primary)); }
.btn:focus-visible { outline:2px solid var(--md-on-surface); outline-offset:2px; }
.card { background:var(--md-surface-container); border-radius:16px; padding:16px; }
.field { background:var(--md-surface-container); border:2px solid transparent; border-radius:24px; min-height:44px; padding:0 20px; }
.field:focus-visible { border-color:var(--md-primary); outline:none; }
@media (prefers-reduced-motion: reduce) { * { animation:none !important; transition:none !important; } }
```

Rules: semantic variables only; `:focus-visible` rings; relative units (rem) for type; min target 44 to 48 px on touch; container queries or media queries for layout; a visible label for every field; test with keyboard only.
