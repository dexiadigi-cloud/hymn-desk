# Hymn Desk audit - Dec 12, 2026

Scope: ~/workspace/hymn-desk/ (data/hymns.json, scripts/match_hymn.py,
scripts/test_match_hymn.py, README, remaining-items note, worklist
files). Audit only: no hymn records were deleted or rewritten. One
safe mechanical fix was made in the matcher (book-code aliases, below)
with tests. Hymn Desk is a seed index + matcher, not a built API
server; nothing in this audit claims an API exists.

## Count: 2,198 exactly, and the +3 is explained

data/hymns.json holds exactly 2,198 records (5.7 MB, modified
Nov 17, 2026). The verification program (batches 1-319) closed
Nov 17 at 2,195. The difference is documented in
data/hymn-remaining-items-20261116.md: Jeremiah decided "Add the
parents" for the 8 missing parent hymns, supplementary batch 338
added 3 (in-the-ending-of-the-year, of-the-glorious-body-telling,
to-the-name-that-brings-salvation - all three verified present in
the index) and 5 failed (no Hymnary text page). 2,195 + 3 = 2,198.
No unexplained drift. Spanish index data/hymns-es.json: 15 records
(not audited in depth).

## Schema and data quality

All 2,198 records carry the same 16 keys: id, title, first_line,
author, authorYears, wordsYear, tune, tuneComposer, meter, topics,
scriptureRefs, lyrics, rights, sourceUrl, sourceNote, wordsSource.

- Duplicate ids: 0. Duplicate lyrics (exact): 0.
- Duplicate titles: 77 title groups, 161 extra records (e.g. "The
  Passion and Exaltation of Christ" x3). These are distinct
  Watts/Wesley texts sharing a title, not duplicate records; ids
  and first lines differ. Risk is only pastor confusion in the
  swap list, where title + tune are shown and tune is often null.
- Duplicate first lines: 12 groups, 14 extra records.
- Empty fields: title, first_line, author, meter, topics, lyrics,
  sourceUrl, sourceNote, wordsSource: 0 empty anywhere.
  - tune null: 1,957 (89%). tuneComposer null: 1,961. This is by
    design: words-only entries where no PD tune pairing was
    established. Only 241 records name a tune.
  - scriptureRefs empty: 263 (12%, e.g. a-living-and-dead-faith).
    These can only match on topic, never on scripture.
- Scripture refs: 2,874 total, 0 malformed by format. 402 are
  verse ranges across 345 records. Book-code variants were the
  one real defect: index refs use JAM (8), PHI (27), SNG (31),
  MAR (2), JDE (1), EZK (11, alongside EZE 12) while Flockpath
  pack refs use JAS, PHP, SON, MRK, JUD, EZE - plain book
  equality in the matcher silently missed those 80 refs.
  FIXED Dec 12 in match_hymn.py: _BOOK_ALIASES canonicalizes
  JAM->JAS, EZK->EZE, MAR->MRK, PHI->PHP, SNG->SON, JDE->JUD,
  JOL->JOE on parse, both sides, in match() and related().
  Adds matches only; data untouched. 4 tests added.
- Topics: 1,041 distinct tags; 111 tags are not lowercase
  (matcher lowercases both sides, cosmetic only).
- sourceUrl: 2,097 point at hymnary.org; 101 point elsewhere
  (eighteenthcenturypoetry.org 29, Duke HSP PDFs 27, archive.org
  Neale text 14, Wikisource and others). sourceUrl is the text
  source; the Hymnary verification evidence lives in the batch
  verdict files, so these 101 cannot be confirmed as
  Hymnary-checked from the record alone. No record was found
  that contradicts the Hymnary-only rule, but that is absence
  of evidence in the record, not proof for those 101.
- Shortest lyrics: 68 chars (with-all-thy-soul-love-god-above);
  a handful of very short Wesley fragments exist. Not a rights
  problem; a pack song page could look thin.
- author "Unknown": 4 records; authorYears "Unknown": 21.

## Rights

- Words: "Public Domain" stated on 2,198/2,198. wordsYear range
  1529-1923, none after 1929.
- Translation: PD stated 411, not applicable 1,772, null 15
  (e.g. when-quiet-in-my-house-i-sit, come-thou-conqueror-of-
  the-nations). The 15 nulls are English-original Wesley texts
  by their source notes, but the field itself is unverified
  as stored; fill or verify before claiming four-part checks
  on those 15.
- Music: PD stated 291 (241 with a named tune + 50 words-only
  where a PD melody exists but no pairing ships), not
  applicable 49, "no tune shipped - words only" 1,857, and
  1 null (come-thou-conqueror-of-the-nations, whose sourceNote
  explains no tune ships; its rights.music/setting/translation
  are null and rights.words is bare "Public Domain").
- Setting: PD stated 230, not applicable 102, "no setting
  shipped" 1,865, 1 null (same record as above).
- All four parts PD-or-not-applicable: 332 records. The rest
  are words-only by design, which is rights-safe for printing
  lyrics: nothing copyrighted ships because no tune/setting
  is named.
- Two records explicitly warn against copyrighted tune
  pairings and ship no tune: psalm-21-christ-exalted-to-the-
  kingdom-lm (LAMB OF GOD, Twila Paris) and jesus-thy-saving-
  name-i-bless (FRANCES, McGranahan 1901). Safe as-is; do not
  pair those tunes without a separate rights check.
- Every record that names a tune (241) states PD music. No
  record found that should be pulled from Flockpath packs on
  rights grounds, provided packs print lyrics + named PD tune
  only and never add a modern harmonization.

## Matcher

- scripts/test_match_hymn.py: 24/24 passed before the audit fix,
  28/28 after (4 alias cases added). The Nov 17 verse-range fix
  is present and working: ISA 55:6 top-matches the Isaiah 55
  hymn (score 15, scripture ISA 55:1-12 + topic invitation);
  pack ROM 5:6-8 scripture-matches a ROM 5:8 hymn; negatives
  ISA 55:20 / ISA 56:1 correctly do not scripture-match.
- Smoke tests Dec 12: "ISA 55:6" invitation -> Isaiah 55 hymn
  top, HAMBURG, score 15. "ROM 3:23" grace -> Amazing Grace
  top on topic only (score 5; no hymn carries ROM 3:23).
  "PSA 23" shepherd -> three Psalm 23 settings at score 15,
  one of them tune-null in second place: the matcher does not
  prefer tune-bearing hymns, so a words-only hymn can be
  auto-picked over an equally scored tune-bearing one
  depending on tie-breaks. Product decision for Jeremiah,
  not a bug.
- "8 missing parent hymns": RESOLVED Nov 17 (see Count above).
  3 parents added, 5 failed and stay out under the
  Hymnary-only rule. Not still open, unless Jeremiah relaxes
  the rule for the 5 (O quam glorificum, Omnis fidelis,
  Redeundo per gyrum, Aestimavit hortolanum, Tandem fluctus).

## Remaining queues

- 477 vols. 6-8 additions: LOCATED. data/hymn-worklist-vol6-8-
  rebuilt.json, additions list, exactly 477 entries. Raw OCR
  (first lines garbled, e.g. "Wue_re have I been so long",
  "ForGiIve me, O Thou jealous God,"). Next: OCR cleaning,
  dedupe against the index, then per-hymn Hymnary verification
  before any entry is added. This is the only queue with a
  verified count and file.
- Live-browser re-check list, Google Books recovery list,
  27 proposed extras: NOT FOUND as files in ~/workspace/
  hymn-desk/ at this audit. They exist only in the Nov 17
  close note in memory. The five .bak-20261117-429recheck
  verdict backups (batches 277, 288, 294, 299, 300) suggest
  some re-checking already happened that day. Counts for
  these three queues are unverified; next step is locating
  the lists (coordinator files, flockpath output) or
  rebuilding them from batch verdicts before any work is
  scheduled on them.
- Sheet music in PDF and per-hymn MIDI/audio: still open,
  not built (README updated to say so).

## README updated

~/workspace/hymn-desk/README.md rewritten Dec 12: title no
longer claims an API; index count 17 -> 2,198 with the
2,195 + 3 explanation; verification complete Nov 17;
words-only/tune numbers; scripture-ref coverage; matcher
range + alias fixes and 28 tests; remaining queues with the
477 located and the other three flagged unverified; sheet
music/MIDI still open. The old per-hymn seed list was removed
(it described 3 of 17 hymns and read as the whole index).

## Verdict: safe for Flockpath packs, with two caveats

Rights-safe as-is for lyrics plus named PD tunes. Caveat 1
(product): 89% of the index is words-only, so most packs get
a hymn text and meter but no named tune; decide whether the
matcher should prefer tune-bearing hymns. Caveat 2 (evidence):
101 records have non-Hymnary sourceUrls and 15 have null
translation rights; neither blocks shipping, but four-part
verification for those rests on batch verdict files, not the
records themselves.

## Decisions still owed by Jeremiah

1. Prefer tune-bearing hymns in matcher ranking, or keep
   pure score/tie-break order?
2. Clean and verify the 477 vols. 6-8 additions, or leave
   the index at 2,198?
3. Relax the Hymnary-only rule for the 5 failed parents
   (and any recovered queue items), or keep it absolute?
4. Locate/rebuild the three unverified queues, or drop them?
5. Sheet music / MIDI in packs: build, or lyrics-only stands?
