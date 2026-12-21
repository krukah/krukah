# Button

A widget button: Fragment Mono 0.9rem, with a hairline border and `radius-2` corners. It appears only inside interactive widgets (`.redex`).

- Default: `panel` ground and `ink` text. Hover goes to `panel`.
- Use `.primary` once per control row: a `hot` border and text that fill with `hot` on hover.
- A disabled button drops to 40% opacity. The focus ring is 2px `hot`.
- A running button reads "Stop" without changing width (`.rdx-stop`), so the row never rewraps.
