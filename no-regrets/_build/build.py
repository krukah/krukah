"""Turn the extractor's raw declarations into atlas/data.json: sources, dependencies, and their closures."""
import json
import pathlib
import re
import subprocess
import sys

# mccfr holds the theory and the guide; nlhe holds §15, the program and its cast proofs (Compute/, Cast/).
root = pathlib.Path(sys.argv[1])
nlhe = pathlib.Path(sys.argv[2])
raw = json.load(open(sys.argv[3]))
out = sys.argv[4]
COMPUTING = 15

AUXILIARY = {
    "casesOn", "rec", "recOn", "below", "brecOn", "binductionOn", "ibelow", "ind", "noConfusion", "noConfusionType",
    "ctorIdx", "ctorElim", "elim", "injEq", "inj", "sizeOf_spec", "ext_iff", "ext",
}
TYPES = ("structure", "class")


def read_review(path):
    """Chapters, file notes and headlines, all from docs/review.md, so the atlas follows the guide."""
    text = path.read_text()
    chapters, notes, current, last = [], {}, None, None
    for line in text.split("\n"):
        if m := re.match(r"^## (\d+) · (.+)$", line):
            current = {"n": int(m[1]), "title": m[2], "files": []}
            chapters.append(current)
        elif line.startswith("## "):
            current = None
        elif current is not None and line.startswith("  ") and last is not None and line.strip():
            # A wrapped bullet: its text continues the note, and any file it links joins the chapter.
            notes[last] = (notes[last] + " " + line.strip()).strip()
            for link in re.findall(r"\]\(\.\./src/(Mccfr/[^)]+\.lean)\)", line):
                if link not in current["files"]:
                    current["files"].append(link)
                    notes.setdefault(link, "")
        elif current is not None:
            last = None
            for link, note in re.findall(r"\]\(\.\./src/(Mccfr/[^)]+\.lean)\)(?::\s*(.*))?", line):
                current["files"].append(link)
                notes[link] = (note or "").strip()
                last = link
    headlines = re.findall(r"^#print axioms (\S+)$", text, re.M)
    return chapters, notes, headlines


chapters, notes, headlines = read_review(root / "docs/review.md")
headlines += re.findall(r"^#print axioms (\S+)$", (nlhe / "src/Axioms.lean").read_text(), re.M)
chapter_of = {f: c["n"] for c in chapters for f in c["files"]}


def src(path):
    """Where a module's file lives: nlhe for the program and its casts, mccfr for the rest."""
    return (root if path.startswith("Mccfr/") else nlhe) / "src" / path


decls = [d for d in raw if d["kind"] != "recursor" and d["name"].split(".")[-1] not in AUXILIARY]
by = {d["name"]: d for d in decls}

# Members of a type: fields and constructors sit inside its source range; a structure's `mk` is dropped.
for d in decls:
    parent = by.get(d["name"].rsplit(".", 1)[0]) if "." in d["name"] else None
    if not parent or parent["module"] != d["module"] or not parent["line"] <= d["line"] <= parent["end"]:
        continue
    d["parent"] = parent["name"]
    if d["kind"] == "constructor" and d["name"].endswith(".mk") and parent["kind"] in TYPES:
        d["drop"] = True
    elif parent["kind"] in TYPES:
        d["kind"] = "field"
decls = [d for d in decls if not d.get("drop")]
by = {d["name"]: d for d in decls}

sources = {}
for d in decls:
    path = d["module"].replace(".", "/") + ".lean"
    lines = sources.setdefault(path, src(path).read_text().split("\n"))
    d["file"] = path
    d["source"] = "\n".join(lines[d["line"] - 1 : d["end"]]).rstrip()
    d["states"] = sorted(n for n in set(d["states"]) if n in by and n != d["name"])
    d["proof"] = sorted(n for n in set(d["proof"]) if n in by and n != d["name"] and n not in d["states"])
    if d["file"] in chapter_of:
        d["chapter"] = chapter_of[d["file"]]
    elif not path.startswith("Mccfr/"):
        d["chapter"] = COMPUTING
    if d["name"] in headlines:
        d["headline"] = True

users = {d["name"]: set() for d in decls}
for d in decls:
    for n in d["states"] + d["proof"]:
        users[n].add(d["name"])


def closure(name, step):
    seen, stack = set(), [name]
    while stack:
        for n in step(stack.pop()):
            if n not in seen:
                seen.add(n)
                stack.append(n)
    return seen


for d in decls:
    d["usedBy"] = sorted(users[d["name"]])
    d["depth"] = len(closure(d["name"], lambda n: by[n]["states"] + by[n]["proof"]))
    d["reach"] = len(closure(d["name"], lambda n: users[n]))


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True).stdout.strip()


def version(repo):
    return git(repo, "log", "-1", "--format=%h") + ("+" if git(repo, "status", "--porcelain", "--", "src") else "")


computing = next(c for c in chapters if c["n"] == COMPUTING)
for f in sorted({d["file"] for d in decls if d.get("chapter") == COMPUTING}):
    computing["files"].append(f)
    notes.setdefault(f, "")

commit = f"{version(root)} · nlhe {version(nlhe)}"
decls.sort(key=lambda d: (d["file"], d["line"]))
json.dump(
    {"commit": commit, "chapters": chapters, "notes": notes, "decls": decls},
    open(out, "w"),
    ensure_ascii=False,
    separators=(",", ":"),
)
print(f"{len(decls)} declarations -> {out}")
