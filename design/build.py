#!/usr/bin/env python3
"""Regenerate design/'s derived files from tokens.json, krukah.css and the plates.

    python3 design/build.py

Writes tokens.css (what pages load), atlas.css (the proof atlas's palette), docgen.css (mccfr's API docs), components/bundle.css (krukah.css plus preview.css, for the
design-system cards) and assets/Plates/*.svg (the plates flattened to the light theme, so they show as
images). Edit tokens.json, krukah.css or _includes/plates, never these outputs.
"""

import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
PLATES = HERE.parent / "_includes" / "plates"


def var(value: str) -> str:
    """An alias "{name}" becomes var(--name); anything else is the value as written."""
    m = re.fullmatch(r"\{(.+)\}", value)
    return f"var(--{m.group(1)})" if m else value


def tokens_css(t: dict) -> str:
    themes = [th["id"] for th in t["color"]["themes"]]
    first = themes[0]

    def value(tok: dict, theme: str) -> str | None:
        v = tok["value"]
        if isinstance(v, str):
            # an alias is re-declared in every theme, so a nested [data-theme] re-resolves it
            return var(v) if theme == first or v.startswith("{") else None
        return var(v[theme]) if theme in v else None

    out = [f"/* {t['name']} — generated from tokens.json by build.py; do not edit. */"]
    for theme in themes:
        sel = f':root, [data-theme="{theme}"]' if theme == first else f'[data-theme="{theme}"]'
        decls = [f"  --{k['name']}: {v};" for k in t["color"]["tokens"] if (v := value(k, theme)) is not None]
        shadows = [f"  --{k['name']}: {k['value']};" for k in t.get("shadow", {}).get("tokens", []) if theme == first]
        scheme = [f"  color-scheme: {theme};"] if theme in ("dark", "light") else []
        out += [f"{sel} {{", *scheme, *decls, *shadows, "}"]
    lengths = []
    for family in ("spacing", "radius", "layout", "stroke"):
        lengths += [f"  --{k['name']}: {k['value']};" for k in t[family]["tokens"]]
    lengths += [f"  --font-{key}: {stack};" for key, stack in t["type"]["families"].items()]
    out += [":root {", *lengths, "}"]
    return "\n".join(out) + "\n"


# The proof atlas (no-regrets/_build) keeps its own variable names, one set per theme; this fills them.
ATLAS = {
    "paper": "bg", "ink": "ink", "ink-2": "dim", "ink-3": "faint", "rule": "line", "wash": "panel", "thumb": "line2",
    "a-matching": "blue-ink", "a-normal": "teal-ink", "a-tree": "green-ink",
    "a-cfr": "amber-ink", "a-lottery": "pink-ink", "a-extensive": "red-ink",
}


def atlas_css(t: dict) -> str:
    vals = {k["name"]: k["value"] for k in t["color"]["tokens"] if isinstance(k["value"], dict)}
    fam = t["type"]["families"]
    lines = [f"/* {t['name']} — the atlas palette, generated from tokens.json by build.py; do not edit. */", ":root {"]
    lines += [f"  --font-text: {fam['prose']};", f"  --font-code: {fam['code']};"]
    for theme in ("light", "dark"):
        lines.append("  " + " ".join(f"--{theme}-{a}: {vals[tok][theme]};" for a, tok in ATLAS.items()))
    return "\n".join(lines + ["}"]) + "\n"


# mccfr's API docs (doc-gen4) theme through these variables; the Pages workflow puts docgen.css in front of
# their style.css. Selectors carry :root twice so they outrank doc-gen4's whichever comes first.
DOCGEN = {
    "header-bg": "bg", "body-bg": "bg", "code-bg": "panel", "text-color": "ink", "link-color": "hot",
    "def-color": "teal-fill", "theorem-color": "green-fill",
    "axiom-and-constant-color": "red-fill", "structure-and-inductive-color": "amber-fill",
    "hamburger-bg-color": "panel", "hamburger-active-color": "bg", "hamburger-border-color": "line2",
    "tags-border-color": "line2",
}


def docgen_css(t: dict) -> str:
    vals = {k["name"]: k["value"] for k in t["color"]["tokens"] if isinstance(k["value"], dict)}
    fam = t["type"]["families"]

    def block(sel: str, theme: str) -> str:
        decls = " ".join(f"--{a}: {vals[tok][theme]};" for a, tok in DOCGEN.items())
        return f"{sel} {{ color-scheme: {theme}; {decls} }}"

    return "\n".join([
        # doc-gen4's own @imports stop counting once rules precede them; JuliaMono covers Lean's math glyphs.
        "@import url('https://fonts.googleapis.com/css2?family=Fragment+Mono:ital@0;1&display=swap');",
        "@import url('https://cdnjs.cloudflare.com/ajax/libs/juliamono/0.051/juliamono.css');",
        f"/* {t['name']} — mccfr's API docs in the design system, generated from tokens.json by build.py. */",
        block(":root:root", "dark"),
        "@media (prefers-color-scheme: light) { " + block(":root:root", "light") + " }",
        block(':root:root[data-theme="dark"]', "dark"),
        block(':root:root[data-theme="light"]', "light"),
        f"html body, html h1, html h2, html h3, html h4, html h5, html h6 {{ font-family: {fam['ui']}; }}",
        "html code, html pre, html .decl, html .fn { font-family: " + fam["code"].replace(", ui-monospace", ", JuliaMono, ui-monospace") + "; }",
        "html { font-synthesis-weight: none; }",
        "html body { font-size: 14px; }",
        "html * { border-radius: 0 !important; }",
    ]) + "\n"


def flat_plate(svg: str, light: dict) -> str:
    """Inline the plate classes at the light theme's values, so the file reads on its own as an <img>."""
    style = (
        "<style>.p-l,.p-f,.p-h,.p-j{fill:none;stroke-width:1;vector-effect:non-scaling-stroke}"
        f".p-l{{stroke:{light['line2']}}}.p-f{{stroke:{light['faint']}}}"
        f".p-h{{stroke:{light['hot']};stroke-width:1.3}}.p-j{{stroke:{light['hot']};stroke-width:.9}}"
        f".p-d{{fill:{light['hot']};stroke:none}}"
        f".p-s{{fill:{light['line2']};stroke:{light['line2']};stroke-width:1;vector-effect:non-scaling-stroke}}</style>"
    )
    svg = svg.replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
    return re.sub(r"(<svg[^>]*>)", lambda m: m.group(1) + "\n  " + style, svg, count=1)


def main() -> None:
    t = json.loads((HERE / "tokens.json").read_text())
    (HERE / "tokens.css").write_text(tokens_css(t))
    (HERE / "atlas.css").write_text(atlas_css(t))
    (HERE / "docgen.css").write_text(docgen_css(t))

    bundle = (HERE / "krukah.css").read_text().rstrip() + "\n\n" + (HERE / "preview.css").read_text()
    (HERE / "components" / "bundle.css").write_text(bundle)

    light = {k["name"]: k["value"]["light"] for k in t["color"]["tokens"] if isinstance(k["value"], dict)}
    out = HERE / "assets" / "Plates"
    out.mkdir(parents=True, exist_ok=True)
    for plate in sorted(PLATES.glob("*.svg")):
        (out / plate.name).write_text(flat_plate(plate.read_text(), light))


if __name__ == "__main__":
    main()
