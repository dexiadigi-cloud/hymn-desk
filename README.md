# Hymn Desk - public-domain hymn index + matcher

Hymn Desk is a seed index plus a deterministic matcher. It is
NOT a built API server: there is no HTTP server, no OpenAPI
spec, no API-key auth, and no hosted URL. Flockpath calls
scripts/match_hymn.py locally. (Design intent was a separate
API from Phos, because scripture rights and hymn rights
differ; that server has not been built.)

A hymn has four separately copyrightable parts, US law only:
1. music (melody), 2. setting (arrangement/harmony),
3. words (original language), 4. translation.
A hymn ships ONLY if all parts that apply are Public Domain
in the US, with the setting named explicitly. Where no PD
tune is established for a text, the entry ships words only
(tune: null) rather than naming an unverified tune.

## Index: 2,242 hymns (vols. 6-8 program closed Dec 12, 2026)

- data/hymns.json: 2,242 records. Verification program
  completed Nov 17, 2026 (batches 1-319, Hymnary-only rule:
  no Hymnary text page, no entry) at 2,195; batch 338 added
  3 parent hymns (2,198). Vols. 6-8 program Dec 12, 2026
  (batches 339-357, frozen queue 452) added 44, giving 2,242.
  Close-out: data/hymn-vol6-8-closeout-20261212.md.
- Sources: Watts, Wesley (6,843 worklist entries across the
  three books, most failed verification and stayed out),
  Winkworth/Neale, plus the original seed hymns.
- Words: public domain stated on all records
  (wordsYear 1529-1923). Translation PD or not applicable
  on all but 15 records where the field is null.
- Tunes: only 243 records (11%) carry a named tune, and
  every one of those states PD music. The other 1,999 are
  words-only entries (meter given, no tune named). This is
  a product limitation, not a rights risk: lyrics are safe
  to print; most packs will not name a tune.
- Scripture refs: 2,968 refs, none malformed; 268 records
  (12%) have no scriptureRefs and can only match on topic.
- Spanish index: data/hymns-es.json, 15 hymns.

Full audit: data/HYMN-DESK-AUDIT-2026-12-12.md.

## Matching

scripts/match_hymn.py, deterministic, no model choice.
Scripture match (book + chapter agree, verse intervals
overlap, so ranges match in both directions) +10, topic
overlap +5 each, curated theme table +5. Ranking is
score-first; on an equal score (after first-topic and
primary-theme tie-breaks) a hymn with a named tune ranks
above a words-only hymn, in match() and related() alike
(Jeremiah, Dec 12, 2026). Top match
auto-picks, top 3 offered to the pastor to swap. No score
above 0 falls back to related() (topic/book/title-word
relatedness, top 5, never auto-picked); if that is empty
too, the pack has no song section.
Tests: python3 scripts/test_match_hymn.py (31 cases,
including the Nov 17 verse-range fix, the Dec 12, 2026
book-code alias fix: JAM/JAS, PHI/PHP, SNG/SON, MAR/MRK,
JDE/JUD, EZK/EZE, JOL/JOE, and the Dec 12, 2026
tune-bearing tie-break).

## Flockpath integration

Flockpath's generate_sections.py passes pack refs verbatim
to match_hymn.py --json. The song page is lyrics only by
design (9-page pack cap), with PD notes, tune where named,
author, lyrics, and source URL.

## Remaining queues (not verification - decision/recovery)

- 477 vols. 6-8 additions: DONE Dec 12, 2026. Frozen queue
  452, batches 339-357, 44 added / 408 failed under the
  Hymnary-only rule. Verdicts data/hymn-batch-339..357.
- 5 failed parent hymns stay out under the Hymnary-only
  rule; texts extracted, ready only if Jeremiah relaxes
  the rule. See data/hymn-remaining-items-20261116.md.
- Live-browser re-check (42) and Google Books recovery
  (148) queues rebuilt Dec 12, 2026 from batch verdicts:
  data/hymn-queue-*-20261212.md. 27 proposed extras truly
  lost, dropped. Hymnary-only rule still gates entry.
- Sheet music / MIDI: lyrics-only stands (Jeremiah,
  Dec 12, 2026). Not built.
