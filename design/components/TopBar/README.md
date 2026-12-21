# TopBar

The sticky top bar: name on the left, lowercase section links and the theme switch on the right, over one hairline.

- Background is `bg`, so the page scrolls under it; the rule is `line`, 1px.
- Links are `dim`, 12px Fragment Mono at 0.05em tracking (`nav` style); hover turns them `hot` with a `hot` underline.
- The current page is `ink` with a `line2` underline (`aria-current="page"`).
- The switch is a 14px half-filled circle in `currentColor`; it stamps `data-theme` on `<html>` and saves the choice to localStorage.
- The consumer provides the links and the name. Nav labels stay lowercase.
