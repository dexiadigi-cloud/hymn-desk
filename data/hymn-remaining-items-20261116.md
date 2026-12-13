# Hymn Desk — two items awaiting Jeremiah's call (Nov 16, 2026)

Findings only. No code or index entries were changed for either item.

## 1. "8 missing parent hymns"

**What "parent" means.** In Neale's *Mediaeval Hymns and Sequences*
(1867), some items are a single stanza lifted out of a longer hymn.
The workers correctly refused to add a lone stanza as a standalone
hymn, so those 8 items FAILED in batch 45. The "parent" is the full
hymn the stanza comes from — and the parent itself is what is
missing from the index.

**The 8, all from `data/hymn-batch-045-verdicts.md`:**

| # | Batch 45 item | Stanza of (parent hymn) | Parent status |
|---|---|---|---|
| 1 | Item 4, "Wherefore let our choir to-day" | *In hoc anni circulo* ("In the ending of the year", German, 12th c.), final stanza | MISSING — not in index, not in worklist |
| 2 | Item 13, "Word made Flesh, by Word He maketh" | *Pange lingua gloriosi* ("Of the glorious body telling", Aquinas), stanza 4 | PRESENT BUT INCOMPLETE — index has "Sing, my tongue, the glorious battle" (11 stanzas) with no "Word made Flesh"/"Very Bread" stanza in its lyrics |
| 3 | Item 17, "Woe is me! what is existence below?" | *O quam glorificum* ("O what the blessedness, dwelling alone", German, 15th c.), stanza 4 | MISSING — not in index, not in worklist |
| 4 | Item 19, "To all He showed that gentle Face:" | *Omnis fidelis gaudeat* ("Let every faithful heart rejoice", Meissen Breviary), stanza 3 | MISSING — not in index, not in worklist |
| 5 | Item 20, "'Tis the Name for adoration," | *Gloriosi Salvatoris* ("To the Name that brings Salvation", German, 15th c.), stanza 3 | MISSING — not in index, not in worklist. Parent Hymnary record: https://hymnary.org/text/to_the_name_that_brings_salvation |
| 6 | Item 21, "Day of calm serenity," | *Redeundo per gyrum* ("As the circling year rolls on", Prose on the Theban Legion), stanza 3 | MISSING — not in index, not in worklist |
| 7 | Item 23, "She to Jesus, Jesus weepeth," | *Aestimavit hortolanum* (Pange lingua Magdalenae, "As the Gardener, Him addressing"), stanza 3 | MISSING — not in index, not in worklist |
| 8 | Item 24, "Satan, gnashing, sees it flashing" | *Tandem fluctus, tandem luctus* ("Storm and terror, grief and error", Advent, 15th c.), stanza 4 | MISSING — not in index, not in worklist |

Count check: `grep -c "NOT a standalone hymn" hymn-batch-*-verdicts.md`
finds exactly these 8, all in batch 45, nowhere else.

**What the decision is.** Seven parents would need new worklist
entries plus the usual per-hymn Hymnary check (words, music,
translation each PD) before entering the index; their full texts are
in the staged book (`data/raw_direct_20261114/winkworth-neale-hymns/
ia-medivalhymnsand00nealgoog-1867_djvu.txt`). The eighth (Pange
lingua) needs a separate call: add the stanza-4 text to the existing
"Sing, my tongue" entry, or leave that entry as it stands. The
alternative is to leave all 8 out — nothing is lost from the index,
since the stanzas were never in it; the cost is that a pastor whose
pack verse is e.g. the Eucharist (Pange lingua) gets no parent hymn
to match on.

**RESOLVED Nov 17, 2026 — Jeremiah decided "Add the parents".**
Supplementary batch 338: 3 ADDED, 5 FAILED (no Hymnary text page),
index 2,195 → 2,198. CORRECTION to the call above: Pange lingua was
NOT grafted onto "Sing, my tongue, the glorious battle" — that entry
is Fortunatus's Passion hymn (*Pange lingua gloriosi proelium
certaminis*), a different hymn from Aquinas's Eucharistic *Pange
lingua* (*corporis mysterium*), which had no index entry; it was
added as its own entry ("Of the glorious body telling") and the
Fortunatus entry is untouched. The 5 failed parents (O quam
glorificum, Omnis fidelis, Redeundo, Aestimavit, Tandem fluctus)
stay out per the Hymnary-only rule; texts extracted and ready if the
rule is relaxed. Files: `hymn-batch-338.json`,
`hymn-batch-338-verdicts.md`, `hymn-worklist-parents-20261117.json`.

## 2. "Matcher range fix"

**What is wrong.** `scripts/match_hymn.py`, line 206, scores a
scripture match by plain string comparison:

```python
if r == hr or r.startswith(hr + ":"):
```

where `r` is a pack ref and `hr` is a hymn's `scriptureRefs` entry.
That handles exact equality and the chapter-prefix case (hymn
"PSA 23" vs pack "PSA 23:1"), but it cannot see inside a verse
range, in either direction:

- Hymn range vs pack verse: hymn "ISA 55:1-12" vs pack "ISA 55:6"
  does not match (neither equal nor a prefix). The hymn can only
  score on topic.
- Pack range vs hymn verse: pack "ROM 5:6-8" vs hymn "ROM 5:8"
  does not match either.
- Chapter prefix is one-way only: pack "PSA 23" vs hymn "PSA 23:1"
  does not match (the `startswith` test only runs one way).

**Scale.** Index 1,374 entries: 266 (19%) carry at least one range
ref (e.g. "1CO 13:2-7", "HEB 11:1-40", "ISA 55:1-12"); 203 carry
no `scriptureRefs` at all (unaffected); zero multi-chapter ranges
exist, so a same-chapter fix covers everything on file.

**Live proof (run Nov 17).** The Isaiah 55 hymn carries
"ISA 55:1-12" and the topic "invitation":

- `match_hymn.py "ISA 55:6" "invitation" --json` — the Isaiah hymn
  does NOT appear in the top 3; it scores 5 on topic only and loses
  to other invitation hymns. A pack built on Isaiah 55:6 does not
  get its own Isaiah 55 hymn.
- `match_hymn.py "ISA 55:1-12" "invitation" --json` — the same hymn
  scores 15 (scripture +10, topic +5) and is the top match.

The caller is Flockpath's `scripts/generate_sections.py`,
`match_hymns()` (lines 231-260), which passes the pack's refs
verbatim to `match_hymn.py --json` — and pack refs include ranges
(the demo pack itself carries "ROM 3:9-12"). So both directions of
the bug are live in production packs, not theoretical.

**The fix.** Parse each ref into book + chapter + verse interval
("ISA 55:6" → 6-6; "ISA 55:1-12" → 1-12; "PSA 23" → whole
chapter), and score +10 when book and chapter agree and the verse
intervals overlap. Exact equality and the chapter-prefix case are
both subsumed by overlap, so the fix only ADDS matches — it never
removes one a pack gets today. One consideration, not a blocker: a
broad-range hymn (e.g. the 85-stanza Hebrews 11 paraphrase,
"HEB 11:1-40") would then match any pack verse in Hebrews 11,
which is correct (the hymn is about that passage), but the +10
could outrank a tighter single-verse match; the existing tie-breaks
(first topic, primary theme, title) still apply. `related()` is
unaffected (it compares books only). No dedicated tests exist for
`match_hymn.py` (only smoke calls in
`flockpath/scripts/test-app-fixes.mjs`); the fix should ship with a
small test set, e.g. ISA 55:6 vs ISA 55:1-12, 1CO 13:4 vs
1CO 13:2-7, pack ROM 5:6-8 vs hymn ROM 5:8.
