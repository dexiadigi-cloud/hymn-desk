# Hymn Batch 357 - Verdicts (vols. 6-8 program, RESEARCH ONLY, final batch)

Run Dec 12, 2026, per Jeremiah's approval of all remaining batches.
Hymnary-only rule ABSOLUTE: ADDED only with Hymnary representative
(or instance) text in original form and public-domain words;
non-Hymnary sources never supply shipped text, and a modernized
alt form is never shipped. Two Hymnary searches before any FAILED
verdict: (1) `site:hymnary.org/text` plus the exact cleaned first
line, and (2) a variant search (`site:hymnary.org` plus a
distinctive phrase, Wesley, and occasion/title terms).
Slice: `data/hymn-vol6-8-queue-20261212.json` `['queue'][450:452]`,
queue 450-451 (worklist 475-476), queue order, no cherry-picking.
This is the final slice of the 452-entry frozen queue.
Both entries are vol. 8, Charles Wesley, *The Protestant
Association, written in the Midst of the Tumults, June 1780*.
Research only: no merge performed, `data/hymns.json` untouched
(index held 2,242 hymns at check, md5
94420c9025743242b5c87aad01e6e138 before and after).

Result: **0 ADDED, 2 FAILED**.
Failure breakdown: 2 no Hymnary text page after two searches,
0 Hymnary page exists but no usable representative/instance text,
0 fragment, 0 duplicate, 0 modernized-alt-only.
No rate-limit / 429 / blocking encountered; nothing unverified.
Near misses named below are different hymns; none was substituted.

## Failed - no Hymnary text page after two searches

1. FAILED - "Why do the christen'd heathens rage" (queue 450,
   worklist 475, No. 10, "A Prayer for King George"; queue OCR
   "Wuy do the christen'd heathens rage,"). Searches:
   (1) `site:hymnary.org/text "Why do the christen'd heathens rage"`;
   (2) `site:hymnary.org "christen'd heathens" Wesley "King George"`.
   No Hymnary text or instance page for this hymn in either search.
   Near misses on the first search are other Psalm 2 paraphrases,
   all different hymns: "Why do the Heathen furious rage" and
   "Why do the Heathen madly rage" (NVPD1752), "Why do heathen
   nations rage?" (Cyber Hymnal #8897), "With restless and
   ungoverned rage" (Cyber Hymnal #7532), "Why did the Jews
   proclaim their rage?" (Cyber Hymnal #7160 / Watts), and
   "Why do the nations move and rage". The second search returned
   only Hymnary person pages (John/Charles Wesley biographies).
   None established as this 1780 Protestant Association hymn,
   none substituted.
2. FAILED - "The humble prayers which pierce the skies" (queue
   451, worklist 476, No. 11, "Another"; queue OCR "Tue humble
   prayers which pierce the skies,"). Searches:
   (1) `site:hymnary.org/text "The humble prayers which pierce the skies"`;
   (2) `site:hymnary.org "humble prayers" "pierce the skies" Wesley`.
   No Hymnary text or instance page for this hymn in either search.
   Near misses are different prayer hymns: "Prayer is the soul's
   sincere desire" (Montgomery), "Sweet Hour of Prayer",
   "Prayer is the breath of God in man", Wesley's "Father of
   faithful Abraham, hear" (Cyber Hymnal #1454), "My heart is
   fixed, O God", "Savior, on me the grace bestow", and
   "God of love, who hearest prayer". None established as this
   hymn, none substituted.

## Validation

- `data/hymn-batch-357-records.json` parses as JSON, 0 records
  (empty list; no candidate met the Hymnary-only standard, so
  no 16-key record was built and no tune/rights/scripture
  fields were fabricated). The 16-key schema (author,
  authorYears, first_line, id, lyrics, meter, rights{words,
  translation, music, setting}, scriptureRefs, sourceNote,
  sourceUrl, title, topics, tune, tuneComposer, wordsSource,
  wordsYear) therefore has no instance to check in this batch.
- Distinctness: vacuous with 0 adds; no id, first-line, or
  lyrics collision possible against hymns.json (2,242 records).
  Pre-check confirmed neither candidate first line is already
  in the index ("heathens rage" and "humble prayers which
  pierce" return no index hits), so both failures are
  no-Hymnary-page failures, not duplicates.
- Research only: hymns.json not edited (md5 unchanged,
  94420c9025743242b5c87aad01e6e138), nothing merged.
