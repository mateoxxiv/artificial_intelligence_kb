#!/usr/bin/env python3
"""Strict, read-only audit of vault notes against the templates and CLAUDE.md.

Scope: permanent notes in 01-05 and literature notes in 07-resources.
Links are resolved against the whole vault. Stdlib only.

Usage (from the vault root):
    python .claude/skills/vault-audit/audit.py [all | <folder> | <note.md>]

Exit code 1 if any FAIL is found, 0 otherwise.
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path

VAULT = Path(__file__).resolve().parents[3]

PERMANENT_ROOTS = ["01-foundations", "02-machine-learning", "03-deep-learning", "04-llms-and-agents", "05-mlops"]
LITERATURE_ROOT = "07-resources"
SKIP_FILES = {"study-roadmap.md"}
SKIP_DIRS = {".git", ".obsidian", ".claude", "node_modules"}

SUBFOLDERS = {
    "01-foundations": {"linear-algebra", "calculus", "probability-and-statistics", "algorithms-and-data-structures", "databases"},
    "02-machine-learning": {"supervised", "unsupervised", "ensemble-methods", "feature-engineering", "evaluation"},
    "03-deep-learning": {"fundamentals", "cnns", "rnns", "transformers", "training-techniques"},
    "04-llms-and-agents": {"architectures", "fine-tuning", "rag", "prompt-engineering", "agent-frameworks",
                           "apis-and-services", "tooling-ecosystem", "integration-patterns"},
    "05-mlops": {"deployment", "monitoring", "ci-cd", "infrastructure"},
}
PERMANENT_DOMAINS = {"linear-algebra", "calculus", "probability", "algorithms", "databases",
                     "ml", "deep-learning", "llms", "mlops", "data-engineering"}
LITERATURE_DOMAINS = PERMANENT_DOMAINS | {"people-analytics"}
LITERATURE_TYPES = {"paper", "blog", "video", "course", "book"}
STATUS_VALUES = {"seed", "growing", "evergreen"}

PERMANENT_KEYS = {"tags", "related", "domain", "sources"}
LITERATURE_KEYS = {"tags", "type", "domain", "sources", "author", "date_read"}
PERMANENT_SECTIONS = ["Intuition", "Mechanics", "In ML", "Exercises"]
EXERCISE_LABELS = ["Basic", "Intermediate", "Advanced"]
TLDR_PREFIX = "> **TL;DR** — "
TABLE_HEADER = "| Property | Formula | Why it matters |"

MAX_NOTE_LINES = 70
MAX_CODE_LINES = 20

WIKILINK = re.compile(r"\[\[([^\]]*)\]\]")
FILENAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SENTENCE_END = re.compile(r"[.!?](?=\s|$)")
PLAIN_SEE = re.compile(r"\bsee [A-Z]")
BOLD_LABEL = re.compile(r"^\*\*[^*]+\*\*")

# Leftovers from templates/*.md. Any match is a FAIL.
PLACEHOLDERS = [
    (re.compile(r"\[\[\s*\]\]"), "empty wikilink [[]]"),
    (re.compile(r'""'), 'empty quoted value ""'),
    (re.compile(r"<domain>|<linear-algebra \|"), "template placeholder left in frontmatter"),
    (re.compile(r"One sentence\. The one thing|Plain English\. Analogy first|Derivations where they build"),
     "template guidance text left in note"),
    (re.compile(r"2-4 sentences: what this|Personal reaction\. What surprised|Ch / Class"),
     "template guidance text left in note"),
    (re.compile(r"\| \.\.\. \|"), "template table placeholder"),
    (re.compile(r"# short illustrative snippet|NOT production code"), "template code placeholder"),
    (re.compile(r"\*\*Connection \d\*\* — \.\.\."), "template connection placeholder"),
    (re.compile(r"<!--"), "HTML comment left from template"),
    (re.compile(r"note-slug|\[\[note\]\]|\[\[code/\]\]|what it covers in one line|what's missing and why"),
     "template link or text placeholder"),
    (re.compile(r'^> "\.\.\."'), "template quote placeholder"),
    (re.compile(r"^\d+\.\s*$"), "empty numbered item"),
]


class Note:
    def __init__(self, path: Path, kind: str) -> None:
        self.path = path
        self.kind = kind  # "permanent" or "literature"
        self.rel = path.relative_to(VAULT).as_posix()
        self.lines = path.read_text(encoding="utf-8").splitlines()
        self.fm = parse_frontmatter(self.lines)
        self.mask = fence_mask(self.lines)
        self.secs = sections(self.lines, self.mask)


class Report:
    def __init__(self) -> None:
        self.by_note: dict[str, list[tuple[str, int, str, str]]] = defaultdict(list)

    def add(self, note: Note, sev: str, line: int, rule: str, msg: str) -> None:
        self.by_note[note.rel].append((sev, line, rule, msg))


def unquote(s: str) -> str:
    s = s.strip()
    if len(s) >= 2 and s[0] == s[-1] and s[0] in "\"'":
        s = s[1:-1]
    return s


def parse_frontmatter(lines: list[str]) -> dict | None:
    """Minimal YAML reader: top-level scalars and '  - item' lists. Returns None if absent."""
    if not lines or lines[0].strip() != "---":
        return None
    try:
        end = lines.index("---", 1)  # 0-based index of closing fence
    except ValueError:
        return None
    fm: dict = {}
    key = None
    for n in range(2, end + 1):  # 1-based line numbers inside the block
        raw = lines[n - 1]
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", raw)
        if m:
            key = m.group(1)
            fm[key] = {"value": unquote(m.group(2)), "line": n, "items": []}
        elif raw.startswith("  - ") and key is not None:
            fm[key]["items"].append((unquote(raw[4:]), n))
    return fm


def fence_mask(lines: list[str]) -> set[int]:
    """1-based line numbers that sit inside fenced code blocks (fence lines included)."""
    inside: set[int] = set()
    open_at = None
    for n, t in enumerate(lines, 1):
        if open_at is None:
            if t.strip().startswith("```"):
                open_at = n
                inside.add(n)
        else:
            inside.add(n)
            if t.strip() == "```":
                open_at = None
    return inside


def sections(lines: list[str], mask: set[int]) -> list[tuple[str, int, list[tuple[int, str]]]]:
    """H2 sections as (title, heading_line, [(line_no, text), ...]) ignoring code fences."""
    out: list[tuple[str, int, list[tuple[int, str]]]] = []
    for n, t in enumerate(lines, 1):
        if n in mask:
            if out:
                out[-1][2].append((n, t))
            continue
        if t.startswith("## "):
            out.append((t[3:].strip(), n, []))
        elif out:
            out[-1][2].append((n, t))
    return out


def code_blocks(lines: list[str]) -> list[tuple[int, int, str]]:
    """(start_line, body_length, language) for each fenced block."""
    blocks = []
    start = None
    lang = ""
    for n, t in enumerate(lines, 1):
        s = t.strip()
        if start is None:
            if s.startswith("```"):
                start, lang = n, s[3:].strip()
        elif s == "```":
            blocks.append((start, n - start - 1, lang))
            start = None
    return blocks


def scalar(note: Note, key: str) -> str:
    f = note.fm.get(key) if note.fm else None
    return f["value"] if f else ""


def items(note: Note, key: str) -> list[tuple[str, int]]:
    f = note.fm.get(key) if note.fm else None
    return f["items"] if f else []


def section(note: Note, title: str):
    for s in note.secs:
        if s[0] == title:
            return s
    return None


def sentence_count(text: str) -> int:
    return len(SENTENCE_END.findall(text))


def check_common(note: Note, rep: Report) -> None:
    for n, t in enumerate(note.lines, 1):
        for pat, msg in PLACEHOLDERS:
            if pat.search(t):
                rep.add(note, "FAIL", n, "placeholder", msg)
        if n not in note.mask:
            if t.startswith("# "):
                rep.add(note, "FAIL", n, "h1", "no H1: the filename is the title")
            if "Forward link" in t:
                rep.add(note, "FAIL", n, "forward-link", "'Forward link' is banned; use a [[wikilink]] in context")
            if PLAIN_SEE.search(t):
                rep.add(note, "WARN", n, "plain-see", "plain-text 'see X' reference; use a [[wikilink]]")
    if not FILENAME.match(note.path.stem):
        rep.add(note, "FAIL", 1, "filename", "filename must be lowercase kebab-case")
    if note.fm is None:
        rep.add(note, "FAIL", 1, "frontmatter", "missing YAML frontmatter block")


def check_status_and_domain(note: Note, rep: Report, domains: set[str], tag_values: set[str]) -> None:
    status = [v[len("status/"):] for v, _ in items(note, "tags") if v.startswith("status/")]
    if len(status) != 1 or status[0] not in STATUS_VALUES:
        rep.add(note, "FAIL", note.fm["tags"]["line"], "tags",
                f"exactly one status/<seed|growing|evergreen> tag required; found {status}")
    domain = scalar(note, "domain")
    if domain not in domains:
        rep.add(note, "FAIL", note.fm["domain"]["line"], "domain", f"domain '{domain}' not in allowed list")


def check_permanent(note: Note, rep: Report) -> None:
    fm = note.fm
    for key in sorted(PERMANENT_KEYS - fm.keys()):
        rep.add(note, "FAIL", 1, "frontmatter", f"missing key '{key}'")
    for key in sorted(fm.keys() - PERMANENT_KEYS):
        rep.add(note, "FAIL", fm[key]["line"], "frontmatter", f"unexpected key '{key}'")
    if PERMANENT_KEYS - fm.keys():
        return

    tag_values = {v for v, _ in items(note, "tags")}
    check_status_and_domain(note, rep, PERMANENT_DOMAINS, tag_values)
    domain = scalar(note, "domain")
    if domain and domain not in tag_values:
        rep.add(note, "FAIL", note.fm["tags"]["line"], "tags", f"tags must include the domain tag '{domain}'")

    valid_related = 0
    for v, n in items(note, "related"):
        if WIKILINK.fullmatch(v):
            valid_related += 1
        else:
            rep.add(note, "FAIL", n, "related", "related entries must be [[wikilinks]]")
    if valid_related < 2:
        rep.add(note, "FAIL", fm["related"]["line"], "related", f"needs at least 2 related links; found {valid_related}")

    sources = [(v, n) for v, n in items(note, "sources") if v]
    if not sources:
        rep.add(note, "FAIL", fm["sources"]["line"], "sources", "sources is empty; cite a URL or a literature note")
    for v, n in sources:
        if not (v.startswith(("http://", "https://")) or WIKILINK.search(v)):
            rep.add(note, "WARN", n, "sources", f"source '{v}' is neither a URL nor a [[link]]")

    tldr = [(n, t) for n, t in enumerate(note.lines, 1) if t.startswith(TLDR_PREFIX)]
    if len(tldr) != 1:
        rep.add(note, "FAIL", 1, "tldr", f"needs exactly one TL;DR line; found {len(tldr)}")
    else:
        n, t = tldr[0]
        text = t[len(TLDR_PREFIX):]
        if sentence_count(text) != 1:
            rep.add(note, "FAIL", n, "tldr", "TL;DR must be exactly one sentence")

    titles = [s[0] for s in note.secs]
    if titles != PERMANENT_SECTIONS:
        line = note.secs[0][1] if note.secs else 1
        rep.add(note, "FAIL", line, "sections",
                f"sections must be {PERMANENT_SECTIONS} in order; found {titles}")

    mech = section(note, "Mechanics")
    if mech and not any(t.strip() == TABLE_HEADER for _, t in mech[2]):
        rep.add(note, "FAIL", mech[1], "mechanics", f"Mechanics needs the table header '{TABLE_HEADER}'")

    ml = section(note, "In ML")
    if ml:
        labeled = [n for n, t in ml[2] if BOLD_LABEL.match(t)]
        if not 2 <= len(labeled) <= 3:
            rep.add(note, "FAIL", ml[1], "in-ml", f"In ML needs 2-3 bold-labeled paragraphs; found {len(labeled)}")

    ex = section(note, "Exercises")
    if ex:
        positions = []
        for label in EXERCISE_LABELS:
            hits = [n for n, t in ex[2] if t.startswith(f"**{label}** — ")]
            if len(hits) != 1:
                rep.add(note, "FAIL", ex[1], "exercises", f"exercise '{label}' must appear exactly once; found {len(hits)}")
            else:
                positions.append(hits[0])
        if positions != sorted(positions):
            rep.add(note, "FAIL", ex[1], "exercises", "exercises must be ordered Basic, Intermediate, Advanced")

    for start, length, lang in code_blocks(note.lines):
        if lang == "python" and length > MAX_CODE_LINES:
            rep.add(note, "FAIL", start, "code", f"inline snippet is {length} lines; max {MAX_CODE_LINES}")

    count = len(note.lines)
    if count > MAX_NOTE_LINES:
        rep.add(note, "FAIL", 1, "length", f"{count} lines; max {MAX_NOTE_LINES}")
    elif count > MAX_NOTE_LINES - 10:
        rep.add(note, "WARN", 1, "length", f"{count} lines; close to the {MAX_NOTE_LINES}-line limit")


def check_literature(note: Note, rep: Report, today: date) -> None:
    fm = note.fm
    for key in sorted(LITERATURE_KEYS - fm.keys()):
        rep.add(note, "FAIL", 1, "frontmatter", f"missing key '{key}'")
    for key in sorted(fm.keys() - LITERATURE_KEYS):
        rep.add(note, "FAIL", fm[key]["line"], "frontmatter", f"unexpected key '{key}'")
    if LITERATURE_KEYS - fm.keys():
        return

    tag_values = {v for v, _ in items(note, "tags")}
    if "literature" not in tag_values:
        rep.add(note, "FAIL", fm["tags"]["line"], "tags", "literature note needs the 'literature' tag")
    check_status_and_domain(note, rep, LITERATURE_DOMAINS, tag_values)

    ltype = scalar(note, "type")
    if ltype not in LITERATURE_TYPES:
        rep.add(note, "FAIL", fm["type"]["line"], "type", f"type '{ltype}' must be one of {sorted(LITERATURE_TYPES)}")

    if not any(v.startswith(("http://", "https://")) for v, _ in items(note, "sources")):
        rep.add(note, "FAIL", fm["sources"]["line"], "sources", "sources needs a source URL")
    if not scalar(note, "author"):
        rep.add(note, "FAIL", fm["author"]["line"], "author", "author is empty")

    raw_date = scalar(note, "date_read")
    try:
        d = datetime.strptime(raw_date, "%Y-%m-%d").date()
        if d > today:
            rep.add(note, "FAIL", fm["date_read"]["line"], "date", f"date_read {raw_date} is in the future")
    except ValueError:
        rep.add(note, "FAIL", fm["date_read"]["line"], "date", f"date_read '{raw_date}' must be YYYY-MM-DD")

    book_like = ltype in {"book", "course"}
    required = ["Summary"]
    if book_like:
        required += ["Chapter / Class Map", "All Topics at a Glance"]
    required += ["Key Takeaways", "My Thoughts", "Permanent Notes Created", "Gaps — Notes Still to Create"]
    actual = [s[0] for s in note.secs if s[0] != "Quotes / Important Passages"]
    if actual != required:
        line = note.secs[0][1] if note.secs else 1
        rep.add(note, "FAIL", line, "sections", f"sections must be {required} in order; found {actual}")

    summ = section(note, "Summary")
    if summ:
        text = " ".join(t for _, t in summ[2] if t.strip())
        k = sentence_count(text)
        if not 2 <= k <= 4:
            rep.add(note, "FAIL", summ[1], "summary", f"Summary must be 2-4 sentences; found {k}")

    kt = section(note, "Key Takeaways")
    if kt:
        takeaways = [t for _, t in kt[2] if re.match(r"^\d+\. \S", t)]
        if not 3 <= len(takeaways) <= 5:
            rep.add(note, "FAIL", kt[1], "takeaways", f"Key Takeaways needs 3-5 numbered items; found {len(takeaways)}")

    pnc = section(note, "Permanent Notes Created")
    if pnc and not any(WIKILINK.search(t) for _, t in pnc[2]):
        rep.add(note, "FAIL", pnc[1], "permanent-notes", "Permanent Notes Created needs at least one [[link]]")

    if ltype == "course" and "Role in the vault" not in "\n".join(note.lines):
        rep.add(note, "FAIL", 1, "course-caveat",
                "course notes need a 'Role in the vault' caveat (practical courses are implementation companions)")


def check_location(note: Note, rep: Report) -> None:
    parts = note.path.relative_to(VAULT).parts
    top = parts[0]
    if len(parts) < 3 or parts[1] not in SUBFOLDERS.get(top, set()):
        rep.add(note, "FAIL", 1, "location",
                f"permanent note must live in one of the subfolders of {top}: {sorted(SUBFOLDERS.get(top, []))}")


def check_links(note: Note, rep: Report, names: set[str]) -> None:
    for n, t in enumerate(note.lines, 1):
        for m in WIKILINK.finditer(t):
            target = m.group(1).split("|")[0].split("#")[0].strip()
            if not target:
                continue  # reported as an empty-wikilink placeholder above
            if target.endswith("/"):
                rep.add(note, "FAIL", n, "link", f"[[{target}]] points to a folder; name a file")
            elif "/" in target:
                base = VAULT / target
                if not (base.with_suffix(".md").is_file() or base.with_suffix(".py").is_file()
                        or base.is_file()):
                    rep.add(note, "FAIL", n, "link", f"[[{target}]] does not match any file")
            elif target.lower() not in names:
                rep.add(note, "FAIL", n, "link", f"unresolved wikilink [[{target}]]")


def skipped(p: Path) -> bool:
    return bool(set(p.relative_to(VAULT).parts[:-1]) & SKIP_DIRS)


def load_all() -> list[Note]:
    notes: list[Note] = []
    for root in PERMANENT_ROOTS:
        base = VAULT / root
        if base.exists():
            notes += [Note(p, "permanent") for p in sorted(base.rglob("*.md"))]
    base = VAULT / LITERATURE_ROOT
    if base.exists():
        notes += [Note(p, "literature") for p in sorted(base.rglob("*.md")) if p.name not in SKIP_FILES]
    return notes


def build_incoming() -> dict[str, set[str]]:
    incoming: dict[str, set[str]] = defaultdict(set)
    for p in VAULT.rglob("*.md"):
        if skipped(p):
            continue
        for line in p.read_text(encoding="utf-8").splitlines():
            for m in WIKILINK.finditer(line):
                target = m.group(1).split("|")[0].split("#")[0].strip().split("/")[-1].lower()
                incoming[target].add(p.stem.lower())
    return incoming


def select(all_notes: list[Note], arg: str) -> list[Note]:
    if arg == "all":
        return all_notes
    target = (VAULT / arg).resolve()
    if target.is_file():
        return [n for n in all_notes if n.path.resolve() == target]
    if target.is_dir():
        return [n for n in all_notes if target in n.path.resolve().parents]
    print(f"Not found in vault: {arg}")
    sys.exit(2)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    arg = sys.argv[1] if len(sys.argv) > 1 else "all"

    all_notes = load_all()
    scope = select(all_notes, arg)
    names = {p.stem.lower() for p in VAULT.rglob("*") if p.suffix in {".md", ".py"} and not skipped(p)}
    incoming = build_incoming()
    permanent_by_stem = {n.path.stem.lower(): n for n in all_notes if n.kind == "permanent"}
    today = date.today()
    rep = Report()

    for note in scope:
        check_common(note, rep)
        if note.fm is None:
            continue
        if note.kind == "permanent":
            check_location(note, rep)
            check_permanent(note, rep)
            stem = note.path.stem.lower()
            if not (incoming.get(stem, set()) - {stem}):
                rep.add(note, "WARN", 1, "orphan", "no other note links to this one")
            for v, n in items(note, "related"):
                m = WIKILINK.fullmatch(v)
                if not m:
                    continue
                other = permanent_by_stem.get(m.group(1).strip().lower())
                if other and stem not in {x.group(1).strip().lower() for x in
                                          (WIKILINK.fullmatch(rv) for rv, _ in items(other, "related")) if x}:
                    rep.add(note, "WARN", n, "reciprocal",
                            f"[[{m.group(1)}]] does not link back to this note")
        else:
            check_literature(note, rep, today)
        check_links(note, rep, names)

    checked = 0
    clean = 0
    fails = warns = 0
    for note in scope:
        checked += 1
        findings = rep.by_note.get(note.rel, [])
        if not findings:
            clean += 1
            continue
        print(note.rel)
        for sev, line, rule, msg in sorted(findings, key=lambda f: (f[0] != "FAIL", f[1])):
            print(f"  {sev:<4} line {line:<4} [{rule}] {msg}")
            fails += sev == "FAIL"
            warns += sev == "WARN"
        print()

    print(f"Scanned {checked} notes: {clean} clean, {checked - clean} with findings. "
          f"Totals: {fails} FAIL, {warns} WARN.")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
