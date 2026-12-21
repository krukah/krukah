# krukah

**A line drawing.** Dark is black stock with grey lines; light is the same drawing on white. Colour is kept for the plates, the accent and the data. This system covers krukah.com and the interactive work behind it: robopoker, redex and mccfr.

## Sources

| Repo | What it gave | Commit |
|---|---|---|
| krukah | The spine: the site stylesheet, now `design/krukah.css` (stock, lines, accent, type, layout, every page component), and the six plates | `d365530` |
| redex | Widget controls, the three term colour channels (rule ink, binder hue, highlighter), the radii inside widgets | `81e7a65` |
| mccfr | No UI of its own. Its face is the no-regrets proof atlas, which gave the six `series-*` hues | `de70399` |
| robopoker | Category triplets (fill / stroke / text) for type maps and network diagrams | `4ff773c` |

## Principles

1. **Lines, not surfaces.** Separate things with a 1px hairline (`line`), not with fills, shadows or rounded cards. `panel` is for code and hover only.
2. **One warm accent.** `hot` (amber on black, umber on white) marks links, hover, focus and the one highlighted path in a plate. Spend it on one thing per view.
3. **One mono, one serif, one weight.** Fragment Mono runs the interface and sets code; Newsreader carries the writing. Fragment Mono has a single weight, so hierarchy comes from size, case, tracking and colour, never bold. It reads like a typed page, and nothing like the usual generated-site faces.
4. **Square.** Page elements have no corner radius. The 2–4px radii exist only inside interactive widgets.
5. **Dark first.** The default theme is `dark`. `light` follows the OS or a saved choice, stamped on `<html data-theme>` before first paint.
6. **One ramp for all data.** Seven hues, each with a fill, a line and an ink step. Every data channel (rule ink, binders, highlighters, chart series, categories) is an alias into it, so all the projects draw from the same colours.

## Colour

**Stock and lines.** Use `bg` for the page. `bg2` is a step sunk, `panel` is for code and hover, `line` is every hairline and `line2` is the stronger tick or underline.

**Text.** Text comes in three steps: `ink` for titles and prose, `dim` for secondary text and nav, and `faint` for dates, tags and labels.

**Accent and code.** `hot` is the accent. `green` and `violet` colour code only (strings and inline code, and numbers); they alias `green-ink` and `violet-ink`. `danger` aliases `red-ink` and marks errors and variable capture.

> **Contrast.** The dark `faint` is `#767676`, 4.6:1 on black, so faint text passes AA.

### Data colour: one ramp

There are seven hues: `red`, `amber`, `green`, `teal`, `blue`, `violet` and `pink`. Each has three steps, built in OKLCH at fixed lightness and chroma so the hues sit evenly:

| Step | Dark | Light | Use |
|---|---|---|---|
| `<hue>-fill` | L 0.25 | L 0.945 | grounds: nodes, highlighters, tinted cells |
| `<hue>-line` | L 0.72 | L 0.60 | strokes, chart lines, borders (3.6:1 or better on bg) |
| `<hue>-ink` | L 0.87 | L 0.43 | text and marks (6.6:1 or better on bg and on its fill) |

The channels are aliases into the ramp. Use the channel name in components, so each keeps its one meaning:

| Channel | Tokens | Means | Maps to |
|---|---|---|---|
| Rule ink | `rule-alpha` … `rule-proj` | which reduction rule a badge, edge or step belongs to | violet, blue, teal, red, pink, green, amber `-ink` |
| Binder hue | `binder-0` … `binder-5` | which λ or let a variable belongs to, by depth | blue, pink, green, amber, violet, red `-ink` |
| Highlighter | `mark-1` … `mark-4` and `-edge` | which pattern variable matched (transient) | amber, blue, pink, green `-fill` / `-line` |
| Series | `series-1` … `series-6` | categorical lines and points in charts | amber, red, pink, blue, teal, green `-line` |
| Category | `.cat-<hue>` classes | a node's kind in a type map or network | `-fill` / `-line` / `-ink`; `.cat-slate` is neutral |

Always pair a hue with a label or a legend. `hot` sits outside the ramp: it is the page's accent and never a data colour.

## Type

Two faces, both OFL, from Google Fonts:

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fragment+Mono:ital@0;1&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400&display=swap">
```

- **ui** for the interface, labels and headings: `"Fragment Mono", ui-monospace, Menlo, monospace`
- **prose** for post titles, running text and blurbs: `Newsreader, Georgia, "Times New Roman", serif`
- **code** for code, terms and formulas: the same Fragment Mono stack. Code is told apart by colour and a hairline box, not by a second mono.

Usage:

- The body is 15px Fragment Mono at 1.6 line height.
- The display name (`display`) is 64px at -0.035em with 0.88 leading. Post titles (`title`) are Newsreader 600, the one bold in the system.
- Labels are small and tracked out: `meta` is 11px at 0.08em, `band` is 11px at 0.16em and set in UPPERCASE.
- Use tabular numerals for dates and counts.
- Display, title and prose sizes are fluid `clamp()` values. The tokens hold the maximums, and each style's usage note gives the full clamp.
- Fragment Mono has no bold. Never set `font-weight` above 400 on ui or code text: the browser fakes it. For emphasis use `ink` against `dim`, or italic.

## Space and layout

- The page is `wrap` (50rem) with a 1.5rem gutter (`space-5`). Mono descriptions keep to `measure` (34rem). Prose runs the full width at its larger size.
- Vertical rhythm comes from `space-8` (3rem) above a band, `space-7` (2.5rem) above prose and `space-9` (4rem) above the footer.
- List rows pad 0.9rem and the bar pads 1.1rem. Use those optical in-betweens as written.
- Anchors land below the sticky bar via `bar-offset`.
- The interactive "stage" is a 3:2 grid ruled like a drafting sheet, stacking below 1100px.

## Plates (iconography)

There are no icons and no logo. Each post and project carries a **plate**: a line figure on a 120×120 viewBox, drawn with classes (`p-l`, `p-f`, `p-h`, `p-j`, `p-d`, `p-s`, `p-w`) and non-scaling strokes (`stroke-hair`, `stroke-hot`, `stroke-fine`, `stroke-heavy`). Each plate has one highlighted path in `hot` and draws the rest in grey. Inline the SVG so it follows the theme. The files in Assets › Plates are flattened to the light theme's values for preview. The name is set in plain type, lowercase: "kelechi rock ukah". The favicon (Assets › Marks) is concentric rings on black.

## Motion

Motion stays small and functional. A plate's stroke colour eases over 140ms on hover. In widgets, a highlighter lands over 1.4s and the current graph node pulses. Under `prefers-reduced-motion: reduce`, every duration drops to 0.01ms.

## Voice

- Nav labels are lowercase ("projects", "writing", "about", "code"). Bands are UPPERCASE ("PROJECTS"). Dates are `YYYY.MM`.
- Code comments and docs are plain declarative sentences that say what a thing is and why ("The bar stays at the top of the window; it carries the stock's colour so the page scrolls under it.").
- The site has no exclamation marks, no emoji and no marketing adjectives.

## Using it

This folder in the krukah repo is the source of truth; the design-system artifact mirrors it.

- **Edit** `tokens.json` for values, `krukah.css` for the site's rules, `preview.css` for card-only widget controls. Then run `python3 design/build.py`, which writes `tokens.css`, `atlas.css` (the proof atlas), `docgen.css` (mccfr's API docs), `components/bundle.css` and the flattened plates.
- **On a page**, load the font link above, then `tokens.css`, then `krukah.css` (krukah.com serves both from `/design/`). Class names are the site's own (`.top`, `.band`, `.roll`, `.plate`, `.prose`, `.post__head`, `.foot`). Widget controls live under `.redex`, and category nodes are `.node.cat-*`. There is no JS bundle: the components are HTML and CSS.
- **In another repo**, run `design/sync.sh <dir>` to copy a pinned `tokens.css` (stamped with this commit) and build on it. redex's standalone page does this. Pages that must open as single files (robopoker's visualisations) and apps with their own token scheme (robopoker.io's `data-skin="krukah"`) carry the values inline instead: re-sync them by hand when the tokens change.

## Not synced

- **robopoker's own skin is not adopted.** That covers the slate theme (`#10141c`, accent `#86a6ff`), the Schibsted Grotesk, Atkinson Hyperlegible and JetBrains Mono faces, and the 12px node corners. Its category triplets were Tailwind's stock 200/700 colours; they're replaced by the ramp, with the category names kept.
- **IBM Plex is retired**, and so are the Verdana / Georgia / Menlo system faces tried in between.
- **redex's standalone Lean-docs skin is not adopted.** That covers the white page, `#0073a3`, Source Sans 3 and Source Code Pro. Its widgets are taken as krukah.com re-themes them.
- The no-regrets atlas's own neutrals (`paper`, `ink-2`, `ink-3`, `wash`, `thumb`) are close to the spine's and were folded into it, not added.
- The redex workbench, reduction graph, strategy race and the petri dashboard are too large to show as cards. Only their controls are.
