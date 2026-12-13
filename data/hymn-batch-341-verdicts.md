# Hymn Batch 341 - Verdicts (vols. 6-8 program, research only)

Batch run Dec 12-13, 2026, per Jeremiah's Dec 12 approval of all remaining
batches. Hymnary-only rule absolute: no Hymnary representative text, no
entry. Two searches before any FAILED verdict (exact
`site:hymnary.org/text` cleaned first line, plus a variant search).
Research only: no merge, `hymns.json` not edited.

Slice: frozen queue `data/hymn-vol6-8-queue-20261212.json` `['queue'][50:75]`,
25 entries in queue order, no cherry-picking. All Charles Wesley, vol. 6:
Funeral Hymns Second Series XXI-XLI (queue 50-61), Funeral Hymns Third
Series (62-66), Hymns for Children III-LVIII (67-74). Queue indices below.

Result: **2 ADDED, 23 FAILED**.
Failure breakdown: 20 no Hymnary text page after two searches,
2 Hymnary page exists but no representative text shown, 1 fragment,
0 duplicates. No rate-limit (429/block) issues encountered.
Records: `data/hymn-batch-341-records.json` (validated: parses, 16 keys
each, ids unique and not in index, lyrics non-empty, four-part rights).
Distinctness checked against the 2,214-record index (ids/first lines,
fuzzy): nearest matches 0.60 and 0.67, no duplicates.

Rights pattern for both adds: words Public Domain, US (Charles Wesley,
1707-1788); translation not applicable (English original); tune null /
words-only (no dominant PD tune pairing established).

## Added

1. ADDED - "He's gone, the spotless soul is gone" (queue 58, Funeral
   Hymns Second Series XXXVIII, On the Death of Rev. James Hervey,
   Dec. 25, 1758) - https://hymnary.org/text/hes_gone_the_spotless_soul_is_gone -
   representative text 3 stanzas + chorus (source: The Christian Hymnary
   books 1-4 #589), meter 8.8.8.8.8.8, Copyright Public Domain. Julian:
   Funeral Hymns, 1759, No. 38, originally 4 stanzas of 6 lines. Title
   "Whose Faith Follow". Scripture DAN 7:10, NEH 9:6, REV 7:14 (instance).
   Tune null: HOSANNA/DRESDEN pairings, no dominant PD pairing established.
2. ADDED - "Where shall true believers go" (queue 68, Hymns for Children
   VIII, Of Heaven) - https://hymnary.org/hymn/CYBER/7353 - 3 stanzas,
   meter 7.6.7.6.7.7.7.6, 15 hymnals, instance notes Public Domain,
   text source Hymns for Children, 1763. Scripture REV 21:4, topic
   Death, Judgment, and The Future State (Methodist Hymn-Book instance).
   Tune null: BROMLEY (London) shown, composer/PD status not established.

## Failed

No Hymnary text page (two searches each; only non-Hymnary sources or
unrelated Hymnary hymns found - PD status not in doubt, verification
channel is the failure, Hymnary-only rule keeps them out):

3. FAILED - "Farewell, (since heaven ordains it so,)" (queue 50, Funeral
   Hymns Second Series XXI). No text page.
4. FAILED - "Jesus, our sure support Thou art" (queue 51, XXII; queue OCR
   "Jesuus"). No text page.
5. FAILED - "Why should our hearts for ever bleed" (queue 52, XXIII; OCR
   "Wuy"). No text page.
6. FAILED - "Angels rejoice! a child is born" (queue 53, XXIV). No text
   page; distinct from "Hark! a voice divides the sky".
7. FAILED - "Blessing, and love, and thanks, and praise" (queue 54, XXVI).
   No text page; distinct from "Blessing, honour, thanks, and praise",
   not substituted.
8. FAILED - "Father, in Thee our hearts confide" (queue 55, XXVII). No
   text page.
9. FAILED - "Ah! lovely Christlike soul, adieu!" (queue 56, XXVIII, On
   the Death of Mrs. L——, July 6, 1756). No text page; distinct from
   "Ah! lovely Appearance of Death".
10. FAILED - "O that the child of heavenly light" (queue 57, XXIX). No
    text page.
11. FAILED - "God of unfathomable grace" (queue 60, XL, On the Death of
    Thomas Walsh, Apr. 8, 1759). Both searches returned no results.
12. FAILED - "[While?] Christ with all his heart he sought" (queue 61,
    XLI; first word OCR-garbled "Wutte"). No text page.
13. FAILED - "Hark, hark! 'tis a voice from the tomb" (queue 62, Funeral
    Hymns Third Series, Funeral Hymn). Hymnary Harmonia Sacra hymnal
    listing #212 only, no text page/representative text. Distinct from
    Watts, "Hark! from the tombs a doleful sound".
14. FAILED - "Most gentle of all the soft kind" (queue 63, Third Series,
    Another). No text page.
15. FAILED - "Array Rear Raarar Arr" (queue 64, Third Series). OCR
    garbage; true first line not recoverable from queue metadata, no
    Hymnary text page found.
16. FAILED - "The eternal mind at last is known" (queue 65, Third Series,
    On the Death of Thomas Waller). No text page.
17. FAILED - "Thee, Lord, in all events we praise!" (queue 66, Third
    Series, On the Death of Thomas Lewis, Apr. 1782). No text page.
18. FAILED - "Saviour from sin, from death, from hell" (queue 67, Hymns
    for Children III, Of the Redemption of Man). No text page; distinct
    from "Saviour from sin, I wait to prove".
19. FAILED - "Cover'd with conscious shame" (queue 69, Hymns for Children
    XXVIII). Both searches returned no results.
20. FAILED - "But we, by divers ways" (queue 70, XXX). No text page.
21. FAILED - "Father, to Thee our souls we raise" (queue 72, LII, Before
    School). No text page; distinct from "Father, to thee our souls we
    lift" and "Infinite God, to Thee we raise".
22. FAILED - "O may I to my ways take heed" (queue 73, LVII). No text
    page; similar line in "And must I be to judgment brought"
    (https://hymnary.org/text/and_must_i_be_to_judgment_brought), not
    substituted.

Hymnary page exists, no representative text shown:

23. FAILED - "O that I, like Timothy" (queue 71, Hymns for Children XXXI,
    Before Reading the Scriptures; queue OCR "O ruar I, like Zimothy") -
    https://hymnary.org/text/o_that_i_like_timothy - page opened:
    Copyright Public Domain, 14 instances, no representative text.
24. FAILED - "Why should our parents call us good" (queue 74, LVIII;
    queue OCR "Way should...") -
    https://hymnary.org/text/why_should_our_parents_call_us_good - page
    exists, Copyright Public Domain, 5 instances, no representative
    text shown in search result or page fetch.

Fragment:

25. FAILED - "Father, to us vouchsafe the grace" (queue 59, Funeral Hymns
    Second Series XXXIX). Not standalone on Hymnary: stanza 3 of
    "He's gone, the spotless soul is gone" (queue 58, added above) -
    https://hymnary.org/text/hes_gone_the_spotless_soul_is_gone

## Notes

- Yield 2/25 = 8%, in line with the batch-339 warning that the pilot's
  64% would not hold: this Funeral/Children slice is obscure occasional
  material Cyber Hymnal largely did not index.
- No rate-limit issues; all 25 entries verified, none left unverified.
- Research only: records staged, not merged; index unchanged at 2,214.
