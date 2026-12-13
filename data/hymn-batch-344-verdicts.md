# Hymn Batch 344 - Verdicts (vols. 6-8 program, research only)

Batch run Dec 12, 2026. Slice: `data/hymn-vol6-8-queue-20261212.json`
`['queue'][125:150]`, 25 entries in queue order. All 25 are Charles Wesley,
vol. 7, *Hymns for the Use of Families, and on Various Occasions* (1767).
Research only: nothing merged, `data/hymns.json` not edited (index held
2,221 hymns at check).

Hymnary-only rule absolute: ADDED only with Hymnary representative (or
instance) text and public-domain copyright. Non-Hymnary sources found in
searches confirm a hymn exists and its year/source only; they never supply
shipped text. Two Hymnary searches before any FAILED verdict:
(1) `site:hymnary.org/text` plus the exact cleaned first line, and
(2) a variant search (`hymnary.org "exact phrase" Wesley`, a distinctive
shorter phrase, or an alternate spelling).

Distinctness: fuzzy first-line comparison of all 25 cleaned first lines
against all 2,221 index first lines found no exact or near duplicates
(highest similarity 0.79, queue 140, see its note). Distinctness was not
the blocker for any entry; the failures below are all Hymnary text
availability failures.

Result: **0 ADDED, 25 FAILED**.
Breakdown: 22 no Hymnary page, 3 Hymnary page/instance exists but no
representative text shown, 0 fragment, 0 duplicate.
Records file `data/hymn-batch-344-records.json` is therefore an empty
JSON list.

## Per-entry verdicts (queue order)

1. FAILED (no Hymnary page) - queue 125, "Sing to the Prince of life and
   peace," (Another). Two searches; nearest Hymnary hit is Doddridge's
   different hymn "Hail to the Prince of life and peace". No Hymnary page
   for this text.
2. FAILED (no Hymnary page) - queue 126, "God of love, with pity see,"
   (Oblation of a Sick Friend). Two searches; nearest hit "See, gracious
   Lord, with pitying eyes" is a different Wesley hymn.
3. FAILED (no Hymnary page) - queue 127, "Lover, Friend of human kind,"
   (Another). Two searches, no matching Hymnary text page.
4. FAILED (page, no representative text) - queue 128, "O Thou, whose wise
   paternal love" (For One Visited With Sickness). Hymnary text authority
   "Helpless, yet happy", appears in 11 hymnals, topics Means of Grace /
   The Closet, instance scripture Psalm 107:12:
   https://hymnary.org/text/o_thou_whose_wise_paternal_love
   Page fetched Dec 12: no representative text shown (page scans and
   metadata only; the text-results listing shows no Lyrics field or meter
   for this entry, unlike neighbouring entries with transcribed text).
   Instances checked via
   https://hymnary.org/search?qu=%20textAuthNumber%3A%22%5Eo_thou_whose_wise_paternal_love%24%22%20in%3Ainstances
   (The Baptist Harp #103, 1849; Hymns of the Ages #d117, 1859; The Heart
   and Voice #256b, 1865; New Hymn and Tune Book #293e; also titled
   "I am like a broken vessel"). No instance lyrics transcribed on
   Hymnary, so no entry under the Hymnary-only rule.
5. FAILED (no Hymnary page) - queue 129, "Welcome incurable disease,".
   Two searches; nearest hit "O God, to whom in flesh reveal'd" contains
   "My sin's incurable disease" as a stanza and is a different hymn.
6. FAILED (no Hymnary page) - queue 130, "Giver of every good," (For the
   Morning). Two searches; nearest hits "Father of lights, in whom there
   is no shadow" and "Giver and guardian of our sleep" are different
   hymns.
7. FAILED (no Hymnary page) - queue 131, "And let this gross corporeal
   clay". Two searches, no matching Hymnary text page.
8. FAILED (no Hymnary page) - queue 132, "O Thou, whose kind compassion".
   Two searches, no matching Hymnary text page (nearest index neighbour
   "O Thou, who, when I did complain," is a different hymn already in the
   index).
9. FAILED (no Hymnary page) - queue 133, "No more amused by earthly
   things,". Two searches, no matching Hymnary text page.
10. FAILED (page/instances, no representative text) - queue 134, "Let the
    redeem'd give thanks and praise" (queue OCR "Ler the redeem'd...").
    Hymnary instances exist (Methodist Hymn-Book #310 listing; The Heart
    and Voice #138a; Hymn Book of the Methodist Protestant Church #332):
    https://hymnary.org/hymn/HVSP1865/138a and
    https://hymnary.org/hymn/HBMP1859/332
    Instance page fetched Dec 12: no lyrics shown. Further Hymnary
    searches surfaced no text-authority page and no transcribed instance
    lyrics for this hymn (only different Psalm 107 hymns). Non-Hymnary
    copies of the text exist but cannot be used under the Hymnary-only
    rule.
11. FAILED (no Hymnary page) - queue 135, "Most sensibly declining,".
    Two searches, no matching Hymnary text page.
12. FAILED (no Hymnary page) - queue 136, "Weary of this daily dying,".
    Two searches, no matching Hymnary text page.
13. FAILED (no Hymnary page) - queue 137, "With sin and grief beginning,"
    (queue OCR "Wirh..."). Two searches on the corrected line, no
    matching Hymnary text page.
14. FAILED (no Hymnary page) - queue 138, "Bending beneath the burden"
    (queue OCR "Benpinc..."; other listings spell it "Bending beneath
    the burthen"). Two searches including the "burthen" spelling, no
    results on Hymnary.
15. FAILED (no Hymnary page) - queue 139, "Father, Thy gracious warning".
    Two searches, no matching Hymnary text page.
16. FAILED (no Hymnary page for this form) - queue 140, "Thou God who
    hear'st the prayer". Two searches found no Hymnary page for this
    exact form. The nearest Hymnary text, "God of Love, That/Who Hearest
    Prayer" (84 hymnals, meter 7.7.7.7), is a cento from "God of Love
    That Hear'st the Prayer..." in *Hymns for Those That Seek...* (1747),
    and both cento forms are already in the index
    (`god-of-love-who-hearst-the-prayer`,
    `god-of-love-that-hearst-the-prayer`). Not counted as a duplicate:
    the queue form itself has no Hymnary page.
17. FAILED (no Hymnary page) - queue 141, "Sleep that soothingly
    restores" (For Sleep). Two searches, no matching Hymnary text page.
18. FAILED (no Hymnary page) - queue 142, "Saviour, Thou hast deliverance
    sent," (On His Recovery). Two searches; non-Hymnary contents listings
    confirm it as CVII in *Hymns for the Use of Families*, but no
    Hymnary page was found.
19. FAILED (no Hymnary page) - queue 143, "O might he live before Thee"
    (queue OCR "O Micut he live..."). Two searches on the corrected line;
    non-Hymnary listings confirm the hymn (1767a), no Hymnary page found.
20. FAILED (no Hymnary page) - queue 144, "God of my thoughtless
    infancy," (Father's Prayer for His Son). Two searches; non-Hymnary
    listings confirm the hymn (1767a), no Hymnary page found.
21. FAILED (no Hymnary page) - queue 145, "Weary, why should I farther
    go," (On Going to a New Habitation). Two searches; non-Hymnary
    listings confirm the hymn (1767a), no Hymnary page found.
22. FAILED (instance, no representative text) - queue 146, "O that I
    first of love possess'd," (queue OCR "O ruat I first..."). Hymnary
    instance exists: *A Collection of Hymns, for the Use of the People
    Called Methodists, with a Supplement* #124, "O That I, first of love
    possess'd":
    https://hymnary.org/hymn/CHUP1874/124
    Instance page fetched Dec 12: no lyrics shown. Further Hymnary
    searches (including the "possessed" spelling) surfaced no
    text-authority page and no transcribed instance lyrics. Non-Hymnary
    copies exist but cannot be used under the Hymnary-only rule.
23. FAILED (no Hymnary page) - queue 147, "The Son of man supplies".
    Two searches; nearest Hymnary hit "Servant of God, and Son of Man"
    is a different Wesley hymn.
24. FAILED (no Hymnary page) - queue 148, "Jesus, my faithful Guide,".
    Two searches; nearest Hymnary hits "Jesus, my Truth, my Way",
    "Jesus, my Saviour, Brother, Friend", and I. I. Isbell's "Jesus is
    my faithful Guide" are different hymns. Non-Hymnary listings confirm
    the Wesley hymn (1767a).
25. FAILED (no Hymnary page) - queue 149, "What matters it to me,".
    Two searches; non-Hymnary listings confirm the hymn (1767a) and
    distinguish it from "What matters it to pray" (1763a). No Hymnary
    page found.

## Notes

- Yield 0/25. This slice is obscure *Hymns for the Use of Families*
  occasional material (sickness, recovery, sleep, new habitation), the
  low-yield end of the queue that batch 339's verdicts warned about.
  The three hymns Hymnary does index (128, 134, 146) are indexed as
  metadata/page scans only, with no transcribed text, so the
  Hymnary-only rule keeps all three out despite their public-domain
  status not being in doubt.
- No rate-limit (429) or block was hit; all 25 entries were verified
  with two searches each, plus page fetches for the three hits.
- Validation: records JSON parses as an empty list; no ids to check
  against the index; no lyrics shipped. `hymns.json` untouched.
