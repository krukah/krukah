# Plate

A plate is the line figure every post and project carries: an inline SVG drawn with classes, so it changes with the theme.

- Classes: `p-l` is a line (`line`), `p-f` a faint line (`faint`), `p-h` the highlighted path (`hot`, `stroke-hot`), `p-j` secondary accents (`hot`, `stroke-fine`), `p-d` a `hot` dot, `p-s` a solid `line` fill, and `p-w` a heavy line.
- Strokes are non-scaling, so the same plate reads at 44px (`.plate`), 56px (post header) and 150px (`.plate--lg`).
- One highlighted path per plate. The rest of the figure stays grey.
- Draw on a 120×120 viewBox. The six plates are rosette, tree, lattice, compass, candles and novig, and an unknown name falls back to rosette.
- Always `aria-hidden`; the plate is decoration beside a title.
