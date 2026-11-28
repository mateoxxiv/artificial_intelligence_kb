---
name: vault-audit
description: "Strict, read-only audit of vault notes against the permanent-note and literature-note templates and CLAUDE.md rules. Reports FAIL and WARN per file and line; never edits. Argument: all (default), a folder such as 01-foundations, or a note path."
---

Audit the vault notes in scope: $ARGUMENTS

If no scope is given, use `all`.

This skill is **read-only**. Do NOT edit any note. The checks are mechanical and live in `.claude/skills/vault-audit/audit.py`, so run the script rather than re-checking by hand.

## 1. Run the checker

From the vault root, run:

```bash
python .claude/skills/vault-audit/audit.py $ARGUMENTS
```

If no argument was given, run it with no argument (it defaults to `all`). The exit code is 1 when there is at least one FAIL.

## 2. Scope

- **Permanent notes**: `01-foundations/` through `05-mlops/`
- **Literature notes**: `07-resources/`, except `study-roadmap.md`
- Not checked: `00-inbox/`, `06-projects/`, `templates/`, `code/`

Links are resolved against the whole vault, so a note in scope can link to anything.

## 3. Rules the checker enforces

**Permanent notes** (from `templates/permanent-note.md` and CLAUDE.md):
- Frontmatter has exactly `tags`, `related`, `domain`, `sources`. No extra keys.
- Exactly one `status/seed|growing|evergreen` tag. The domain value is also a tag.
- `domain` is in the allowed list. `related` has at least 2 `[[wikilinks]]`. `sources` is not empty.
- Exactly one `> **TL;DR** —` line, and it is one sentence.
- No H1. H2 sections are exactly Intuition, Mechanics, In ML, Exercises, in that order.
- Mechanics contains the properties table header.
- In ML has 2 or 3 bold-labeled paragraphs (a line starting with `**Label**`).
- Exercises has Basic, Intermediate, Advanced, once each, in order.
- Python snippets are at most 20 lines. The note is at most 70 lines (warning at 60).
- Filename is lowercase kebab-case. The file sits in an allowed subfolder from CLAUDE.md.
- No template leftovers, no `Forward link`, every `[[link]]` resolves.
- Warnings: no incoming links (orphan), related link not reciprocal, plain-text `see X`.

**Literature notes** (from `templates/literature-note.md`):
- Frontmatter has exactly `tags`, `type`, `domain`, `sources`, `author`, `date_read`.
- Tags include `literature` and one status tag.
- `type` is paper, blog, video, course or book. `sources` has a URL. `date_read` is a real past date in YYYY-MM-DD.
- Sections are Summary, Key Takeaways, My Thoughts, Permanent Notes Created, Gaps. Book and course notes also need Chapter / Class Map and All Topics at a Glance. Other types must not have them.
- Summary is 2 to 4 sentences. Key Takeaways has 3 to 5 numbered items.
- Permanent Notes Created has at least one link.
- Course notes include a "Role in the vault" caveat.

## 4. Report

Present the script output as-is, grouped by file. Then add:

- **Summary line**: notes scanned, clean notes, total FAIL and WARN.
- **Top problems**: the three rules that fail most often, with the count for each.
- **Next step**: ask which findings to fix. Fix only what the user approves, then re-run the script on the changed files to confirm.

If the checker itself fails to run (for example a Python error), report the traceback and stop. Do not fall back to a manual review and present it as the audit result.
