# Material Design 3 UI/UX Skill (Plus)

An Agent Skill that helps an AI design, redesign and review UIs with Material Design 3, **plus** UX discovery, a color toolkit,
a render-and-verify process, and a "native vs hybrid vs Material" decision for desktop apps.

> Based on [skydashnet/material-design-3-ui-skill](https://github.com/skydashnet/material-design-3-ui-skill) (MIT). See `NOTICE.md`.
> Unofficial; not affiliated with Google or Anthropic. **Experimental**: see "Status and limits".

## What it does

- **Asks first.** If your request is vague it offers a menu (redesign a screen, make a color palette, review, improve UI text, plan user testing, or "you decide"), then asks one required question: match your desktop, own look, or a mix.
- **Design:** layout recipes (start, detail, settings, list-detail, form, dashboard, states), a core numbers cheat card, native / hybrid / full-Material approaches, a visible-change gate so "make it nicer" is actually visible.
- **Colors:** generate a full light/dark scheme from one seed color with contrast checks, harmony, gradients, status colors, chart palettes, color-blind simulation.
- **UX:** discovery questions, usability heuristics, UX writing, information architecture, a 3 to 5 person usability test kit with a printable sheet.
- **Verification:** headless Qt screenshots (light and dark), a hostile-content stress test, and a source audit.

## Platform support

The design, UX and color guidance (layout recipes, UX discovery, heuristics, UX writing, color rules, usability test kit) is platform-independent. The maintainer has used the skill on web (HTML/CSS/React), Android (Compose) and Flutter, iOS (SwiftUI), other desktop frameworks (Electron, GTK, Windows, Mac) and Qt/PySide6. `palette.py` exports colors as CSS, JSON, Python and Compose values for any stack. `render_qt.py`, the automated screenshot tool, works only with PySide6 apps.

## Compared with the original

| | Original v1.1.1 | This version |
|---|---|---|
| Focus | Material 3 rules, Android-oriented | Material 3 + UX + color tools + verification, for web, mobile and desktop |
| Files | SKILL.md + 13 references | SKILL.md, INDEX.md, ~28 references, 3 scripts, examples |
| Tools | static validator | `palette.py` (colors for any platform), `audit.py` (code scan), `render_qt.py` (screenshots for PySide6 apps) |
| Routing | table in SKILL.md | task bundles + INDEX.md + intent menu |
| Examples | none | before/after screenshots and a native/hybrid example app |

## Install

- **Claude (claude.ai):** download the `.skill` file from Releases, then in **Plugins > Skills** use **Add** (new) or **Upload a new version** (update). Rename `.zip` to `.skill` if your browser changed it.
- **Claude Code and similar agents:** clone into the skills folder:
  `git clone https://github.com/plushro/material-design-3-ui-skill-plus ~/.claude/skills/material-design-3-ui`

## Use

Say "make this UI nicer", "make a color palette from #00BCD4", "review this UI", or just upload a file and answer the menu.

Tools (Python 3.8+; PySide6 only for `render_qt.py`):

```
python scripts/palette.py palette "#00BCD4"          # scheme + contrast report
python scripts/audit.py path/to/app.py               # literal colors, fixed sizes, dialogs, names
python scripts/render_qt.py app.py --class Window    # light/dark screenshots (PySide6)
```

## Screenshots

`assets/examples/` has before/after screens of a PySide6 app and the hybrid (native controls + system palette) version.

## Status and limits (honest)

- Used on web, mobile and desktop projects by the maintainer. The most systematic testing (screenshots, stress tests, example code) was done on a PySide6 app, so the example code and screenshot tooling are Qt-only for now.
- Settings, list-detail, form and dashboard recipes are wireframes; the web CSS patterns are starting points, not rendered examples. Contributions for other stacks are welcome.
- Automatic triggering by the host agent is untested. The `description` is kept under 200 characters for claude.ai uploads.
- Native-platform notes (KDE, GNOME, Windows, macOS) are general orientation, not checked against current guidelines.
- `palette.py` approximates Google's color generator; confirm release-critical brand colors in Material Theme Builder.
- The UX guidance is standard practice written without review by a professional designer. Numbers such as the "3 of 5" gate are rules of thumb.

Issues are welcome, especially "the skill did not trigger when I asked X".

## License

MIT. See `LICENSE` and `NOTICE.md`.
