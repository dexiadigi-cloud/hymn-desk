# Hymn Batch 342 - Verdicts (vols. 6-8 program, RESEARCH ONLY)

Run Dec 12-13, 2026, per Jeremiah's Dec 12 approval of all remaining
vols. 6-8 batches. Hymnary-only rule ABSOLUTE: no Hymnary representative
text, no entry; non-Hymnary sources (Duke, archive.org, CPDL, etc.) were
never used for text, even where snippets showed lyrics. Two searches
before any FAILED verdict (site:hymnary.org/text exact cleaned first
line, plus a variant search). No merge; hymns.json untouched (2,214
records at check).

Slice: hymn-vol6-8-queue-20261212.json ['queue'][75:100], 25 entries,
queue order, no cherry-picking. Mostly the tail of Hymns for Children
(vol. 6) plus the start of Hymns for the Use of Families (vol. 7).
Queue indices below are 75-99; worklist indices in parentheses.

Result: **2 ADDED, 23 FAILED**.
Failure breakdown: 14 no Hymnary text page after two searches;
8 Hymnary page/instance but no representative text;
1 duplicate/ambiguous truncated line; 0 fragment.
No rate-limit / 429 / block encountered. One page fetch (queue 78)
returned only a support/ad-blocker banner on two attempts; recorded
below, not treated as a rate limit.

Rights pattern for both adds: words Public Domain, US (Charles Wesley,
1707-1788); translation not applicable (English original); tune null /
words-only (no dominant PD pairing established).

## Added

1. ADDED - "And am I born to die?" (queue 75, worklist 80, Hymns for
   Children #59) -
   https://hymnary.org/text/and_am_i_born_to_die?extended=false -
   4 stanzas of 8 lines + Amen, meter 6.6.8.6, Copyright Public Domain,
   Author Charles Wesley (1753), text source Hymns for Children, 1763.
   Scripture HEB 9:27, ECC 12:7, 2CO 5:10. Distinct from indexed
   "And am I only born to die?" (id and-am-i-only-born-to-die, Hymn
   LXIV). Competing tunes IDUMEA / ABER / DIADEMATA / AYLESBURY;
   tune null, words only.
2. ADDED - "Let all that breathe, Jehovah praise" (queue 91, worklist
   96, Hymns for Children #95; queue OCR "Ler all that breathe") -
   https://hymnary.org/text/let_all_that_breathe_jehovah_praise -
   4 stanzas, meter LM (8.8.8.8), Copyright Public Domain, Source
   The Cyber Hymnal #3563, Hymns for Children, 1763.
   Scripture PSA 150:6, GEN 1:1, JHN 1:3, COL 1:16. Cyber instance
   https://hymnary.org/hymn/CYBER/3563 pairs WARD (arr. Lowell Mason,
   1830); single-instance pairing only, tune null, words only.

## Failed - Hymnary page/instance but no representative text (8)

- queue 76 (wi 81) "O Happy state of infancy!" -
  https://hymnary.org/text/o_happy_state_of_infancy opened: First Line
  "O happy state of infancy", Charles Wesley, Copyright Public Domain,
  1 instance, no Representative Text section.
- queue 77 (wi 82) "Come, let us our good God proclaim" - Hymnary text
  authority come_let_us_our_good_god_proclaim, instance in Hymns and
  Sacred Poems WHSP1742 #200; searches returned instance/browse
  listings only, no representative lyrics.
- queue 78 (wi 83) "Lover of little children, Thee" -
  https://hymnary.org/text/lover_of_little_children_thee - page exists
  (First Line "Lover of little children! thee", Charles Wesley,
  Copyright Public Domain, 8 instances per search), but two fetches
  returned only the support/ad-blocker banner; no representative text
  obtainable. Re-check candidate if fetch improves.
- queue 79 (wi 84) "Jesus, Son of David, hear" - Hymnary instance
  listing only (#d389); distinct from J. E. Hall refrain "Jesus, Son
  of David, hear, O hear my call" and from "When the heart is sad
  within". No representative text.
- queue 90 (wi 95) "To God, the Creator of all" -
  https://hymnary.org/text/to_god_the_creator_of_all opened: Charles
  Wesley, Copyright Public Domain, 3 instances, no Representative Text.
- queue 93 (wi 98) "The Judge of all shall soon come down" (queue OCR
  "Tue Judge") - text authority the_judge_of_all_shall_soon_come_down,
  5 instances, e.g. https://hymnary.org/hymn/HSSS1842/d194 and
  https://hymnary.org/hymn/HSFS1857/54, Public Domain notes, instance
  pages only, no representative lyrics.
- queue 94 (wi 99) "Happy beyond description he" - separate Hymnary
  text authority happy_beyond_description_he_who_in_the_p ("Happy
  beyond description, he who in the paths of piety"), 6 instances,
  e.g. https://hymnary.org/hymn/HSSS1842/d81 and
  https://hymnary.org/hymn/HCYP1822/d46, Public Domain notes, no
  representative lyrics. Note: the line is also stanza 2 of indexed
  "Happy the man who finds the grace" (happy-the-man-who-finds-the-
  grace); the separate children's text authority is why this is
  page-no-representative-text, not fragment.
- queue 95 (wi 100) "Thou the great, eternal Lord" - ambiguous
  authorities "Thou, the eternal Lord" (thou_the_eternal_lord, 11
  instances) and "Thou, the great, eternal God" (9 instances); no
  representative text for the exact queue line; forms not conflated.

## Failed - duplicate / ambiguous truncated line (1)

- queue 83 (wi 88) "All glory to God, |" - truncated first line; both
  completions already in index: all-glory-to-god-in-the-sky ("All
  glory to God in the sky", Hymns for the Nativity, 1744/1745) and
  all-glory-to-god-and-peace-upon-earth ("All glory to God, and peace
  upon earth", https://hymnary.org/text/all_glory_to_god_and_peace_upon_earth?extended=true).
  Cannot be safely assigned; neither re-added.

## Failed - no Hymnary text page after two searches (14)

Each: site:hymnary.org/text exact-line search plus a variant
(hymnary + line + Wesley) search; only non-Hymnary hits (Duke
Hymns for Children / Family Hymns PDFs, archive.org, CPDL) or
unrelated Hymnary texts. Non-Hymnary lyrics not used.

- queue 80 (wi 85) "The children in their earliest days"
- queue 81 (wi 86) "Jesus His own disciples chid" (first search: no
  results; variant found only "See, Jesus, thy disciples, see")
- queue 82 (wi 87) "Thee, Jesus, the Son" (first line appears truncated)
- queue 84 (wi 89) "Thou, whom angel-choirs/quires proclaim" (queue
  OCR "Tuhovu, whom angel-choirs proclaim")
- queue 85 (wi 90) "Lord, that I may sing to Thee" (distinct from
  indexed lord-that-i-may-learn-of-thee)
- queue 86 (wi 91) "When Jesus darts His glorious light"
- queue 87 (wi 92) "In vain are children taught to pray"
- queue 88 (wi 93) "O might I in my youthful days" (queue OCR
  "O micut I..."; Hymnary "O may I spend my youthful days" is a
  different line, not confirmed same hymn)
- queue 89 (wi 94) "Children have a right to sing"
- queue 92 (wi 97) "Who shall join the acclamation" (queue OCR "Wuo")
- queue 96 (wi 101) "O Father, I am but a child"
- queue 97 (wi 102) "To me Thy compassion extend"
- queue 98 (wi 103) "Come, Son of Abraham and of God" (queue OCR
  "Adraham"; vol. 7 Families #7)
- queue 99 (wi 104) "Jesus, full of pity, see" (vol. 7 Families #12;
  distinct from indexed "Jesus, let Thy pitying eye")

## Validation

hymn-batch-342-records.json parses; 2 records, each exactly 16 keys;
ids and-am-i-born-to-die and let-all-that-breathe-jehovah-praise unique
and not in the 2,214-record index; lyrics non-empty. Distinctness
checked by fuzzy first-line match against all index records (closest:
queue 75 vs and-am-i-only-born-to-die at 0.89, verified a different
hymn; all other non-duplicate candidates at or below 0.73, except
queue 83/94 handled above). hymns.json not edited.
