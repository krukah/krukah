# CategoryNode

A node in a type map or network diagram: a filled box whose fill, border and label all come from one hue of the ramp.

- Eight classes: `.cat-red`, `.cat-amber`, `.cat-green`, `.cat-teal`, `.cat-blue`, `.cat-violet` and `.cat-pink` use `<hue>-fill`, `<hue>-line` and `<hue>-ink`. `.cat-slate` is the neutral (`panel`, `line2`, `ink`).
- The border is 1.5px and the corners are square (robopoker's 12px corner is squared to this system).
- For lines and points in charts, use `series-1` … `series-6`. Always give a legend; hue alone never carries meaning.
