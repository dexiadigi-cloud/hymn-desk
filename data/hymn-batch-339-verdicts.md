# Hymn Batch 339 - Verdicts (pilot, vols. 6-8 program)

Pilot batch run Dec 12, 2026, per Jeremiah's decision ("Run pilot batch 339,
then decide on the rest"). Hymnary-only rule absolute (locked Dec 12): no
Hymnary representative text, no entry. Two searches before any FAILED verdict.

## Stage 2 prep (frozen queue)

Builder: `data/build-vol6-8-queue-20261212.py`; frozen queue:
`data/hymn-vol6-8-queue-20261212.json`. Queue order is worklist order
(volume/work order: vol. 6 works first, then vol. 7, then vol. 8). Pilot =
first 25 queue entries, no cherry-picking.

- Worklist additions: 477 (vol. 6: 103, vol. 7: 212, vol. 8: 162)
- Excluded: 25
  - 8 exact index duplicates (worklist indices 5, 149, 263, 268, 276, 292, 311, 356)
  - 7 fuzzy duplicates adjudicated out (160, 262, 305, 360, 447, 471, 425)
  - 3 within-worklist second copies (162, 264, 289; 292 counted once)
  - 7 blocked: placeholder "Another." (59, 60, 65, 66) and missing first
    line (451, 470, 473). True first lines not recoverable from metadata-only
    body parts; recorded with reasons, excluded from frozen queue.
- Frozen queue: **452** candidates (stage-1 estimate was about 456)
- OCR confusion dictionary applied for searchability (Gop/God, Lorp/Lord,
  Hoty/Holy, Tuou/Thou, case flips, etc.). OCR affects finding the Hymnary
  page only; shipped text is Hymnary representative text.
- Script asserts no remaining exact normalized first-line duplicate vs index.
  Fuzzy 0.82-0.89 candidates kept, to be checked for distinctness at
  verification.

Pilot entries (worklist indices): 0,1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,
17,18,19,20,21,22,23,24,25 (index 5 excluded as exact duplicate). These are
Hymns for a Protestant, Hymns for New Year's Day 1750, Earthquake Hymns
1750, Hymns for the Year 1756, and the head of Hymns of Intercession.

Result: **16 ADDED, 9 FAILED**. Index 2,198 -> 2,214. Backup before merge:
`data/hymns-backup-20261212-before-batch339.json`. Build script:
`data/build-batch-339.py`. Post-merge: 0 duplicate ids, 0 duplicate lyrics,
all 2,214 records 16 keys, matcher tests 31 passed / 0 failed.

Rights pattern for all 16: words Public Domain, US (Charles Wesley,
1707-1788); translation not applicable (English original); tune null /
words-only except Stand the Omnipotent Decree (FALKIRK, Arne 1710-1778, PD
melody only, no modern harmonization). Modern/single-instance/competing
tune pairings never shipped.

## Added

1. ADDED - "Come, let us anew our journey pursue" (idx 4) -
   https://hymnary.org/text/come_let_us_anew_our_journey_pursue_roll -
   3 stanzas, meter 10.5.11.10.5.11, Copyright Public Domain, No. 5 of 7 in
   Hymns for New Year's Day, 1750. Scripture JAS 4:14, MAT 25:14-30,
   2TI 4:7-8.
2. ADDED - "Sing to the great Jehovah's praise!" (idx 6) -
   https://hymnary.org/text/sing_to_the_great_jehovahs_praise_all -
   3 stanzas (representative form), meter 8.6.8.6, Public Domain.
   Scripture PSA 65:11, LAM 3:22-23.
3. ADDED - "And are Thy plagues and mercies, Lord" (idx 8) -
   https://hymnary.org/text/and_are_thy_plagues_and_mercies_lord -
   9 stanzas, Cyber Hymnal #8927, Earthquake Part 2, 1750.
4. ADDED - "Ah! Whither would ye fly" (idx 10) -
   https://hymnary.org/text/ah_whither_would_ye_fly - 10 stanzas,
   Cyber #8930, meter 6.6.8.6 D.
5. ADDED - "How vain, great God, and worse than vain" (idx 11) -
   https://hymnary.org/hymn/CYBER/8931 - 10 stanzas, meter 8.8.6 D,
   Earthquake Part 2, 1750.
6. ADDED - "Righteous Lord, Thy people spare!" (idx 12) -
   https://hymnary.org/text/righteous_lord_thy_people_spare - 6 stanzas,
   Cyber #8932, meter 7.7.7.7.7.7. Scripture EZE 33:11 (canonical code).
7. ADDED - "Righteous, O Lord, are all Thy ways!" (idx 13) -
   https://hymnary.org/text/righteous_o_lord_are_all_thy_ways - 5 stanzas,
   Cyber #8933.
8. ADDED - "Rise every soul in Jesus' name" (idx 14) -
   https://hymnary.org/hymn/CYBER/8934 - 4 stanzas, CM, Copyright Public
   Domain. KENT/ST. ANNE competing, tune null. Scripture LAM 3:22.
9. ADDED - "How weak the thoughts, and vain" (idx 15) -
   http://bach.calvin.edu/text/how_weak_the_thoughts_and_vain?extended=false
   (mirror of Hymnary record how_weak_the_thoughts_and_vain) - 7 stanzas,
   Cyber #2592, 12 hymnals, meter 6.6.7.7.7.7. Scripture PSA 94:11 etc.
10. ADDED - "Lord of hosts, we bow before Thee" (idx 16) -
    https://hymnary.org/text/lord_of_hosts_we_bow_before_thee - 4 stanzas,
    Cyber #8936. Instance tune is 20th-century, not shipped.
11. ADDED - "Ye servants of the Lord" (Wesley, idx 17) -
    https://hymnary.org/hymn/CYBER/8937 - 6 stanzas, meter 6.6.6.6.8.8.
    Distinct from Doddridge's hymn with same first line; id
    ye-servants-of-the-lord-in-jesus-praises.
12. ADDED - "The sinners how blest, who pardon receive!" (idx 18) -
    https://hymnary.org/text/the_sinners_how_blest_who_pardon - Cyber #8938,
    meter 10.10.10.10; representative stanza numbering 1,2,3,5,6 as shown.
13. ADDED - "Come, Desire of nations, come!" (idx 19) -
    https://hymnary.org/text/come_desire_of_nations_come - 5 stanzas,
    Public Domain, 44 hymnals, Earthquake hymns 1750 (Julian). Distinct
    from the Hark-the-herald stanza. Scripture HAG 2:7.
14. ADDED - "Righteous God, whose vengeful vials" (idx 21) -
    https://hymnary.org/text/righteous_god_whose_vengeful_vials - 4 stanzas,
    Cyber #5796, 33 instances. Modern instance tune not shipped.
15. ADDED - "Stand the omnipotent decree!" (idx 22) -
    https://hymnary.org/text/stand_the_omnipotent_decree?extended=true -
    4 stanzas of 8 lines, Hymns for the Year, 1756 (Julian), 62 hymnals,
    lyrics via Cyber #6354 instance. Tune FALKIRK shipped (Arne,
    1710-1778, PD). Scripture 2PE 3:10, 2TH 1:7-8.
16. ADDED - "How happy are the little flock" (idx 23) -
    https://hymnary.org/text/how_happy_are_the_little_flock?extended=true -
    3 stanzas representative form, Public Domain, 65 hymnals, Hymns for
    the Year 1756. Longer instance forms exist; representative shipped.

## Failed

No Hymnary text page (two searches each; only non-Hymnary sources found -
Duke Wesley Center, Poetical Works, hymnsandcarolsofchristmas - PD status
not in doubt, verification channel is the failure, Hymnary-only rule keeps
them out):

17. FAILED - "Where have I been so long" (idx 0, Hymns for a Protestant I,
    1745). Searches: site:hymnary.org/text exact first line; hymnary.org
    first line + Wesley. No text page.
18. FAILED - "Forgive me, O Thou jealous God" (idx 1, Protestant II).
    Same two-search pattern. No text page.
19. FAILED - "O Thou who seest what is in man" (idx 2, Protestant III).
    No text page (distinct from "O Thou, who know'st what is in man").
20. FAILED - "All praise to the Lord whose trumpet we hear" (idx 3,
    New Year's Day IV, 1750). No text page (distinct from "Blow ye the
    trumpet, blow").
21. FAILED - "Relieve whoe'er Thy succour need" (idx 24, For the
    Fatherless Children, Intercession). No text page.
22. FAILED - "Who hunt our souls with cruel scorn" (idx 25, For Our
    Enemies, Persecutors, and Slanderers, Intercession). No text page.

Fragment:

23. FAILED - "Now, only now, against that hour" (idx 7). Not a standalone
    hymn: stanza 5 of "Woe to the men on earth who dwell" /
    stanza 14 of "By faith we find the place above" (Earthquake hymns).
    Neither parent is in the index (checked Dec 12). Parent is a recoverable
    candidate for a future batch under the batch-338 parent precedent, but
    was not substituted into the pilot, to keep pilot yield honest.

Hymnary page exists, no representative text shown:

24. FAILED - "Father, and God of Abraham, hear" (idx 9) -
    https://hymnary.org/text/father_and_god_of_abraham_hear - page opened:
    "Representative text cannot be shown for this hymn due to copyright"
    despite Copyright: Public Domain field; 1 instance (Cyber #8929).
    No lyrics obtainable from Hymnary, so no entry under current standard.
25. FAILED - "Ye servants of God, acknowledge him near" (idx 20) -
    https://hymnary.org/text/ye_servants_of_god_acknowledge_him_near -
    page opened: no representative text, 1 instance, Copyright Public
    Domain. Distinct from "Ye servants of God, your Master proclaim".

## Pilot yield and extrapolation

- Yield: **16/25 = 64%**, far above the stage-1 estimate of 5-15%.
- Failure breakdown: 6 no Hymnary page, 2 page-but-no-representative-text,
  1 fragment.
- WARNING: pilot is NOT representative of the remaining queue. 13 of the
  16 adds come from the Earthquake/New Year/1756 cluster that Cyber Hymnal
  indexed sequentially (Cyber #8927-8938, #5796, #6354, #2592). Later queue
  is dominated by Hymns on the Trinity (92), Hymns for the Use of Families
  (68), Psalm paraphrases (65), Hymns and Prayers to the Trinity (50) -
  obscure material where November batches often ran 0-5 of 25. The 6
  no-page failures here were already the obscure end (Protestant tract
  hymns, Intercession occasional hymns).
- Honest extrapolation: do not project 64% across 427 remaining candidates
  (that would claim about 273 hymns). A blended expectation is nearer
  15-35% overall if early Intercession/Funeral/Children material behaves
  like the pilot head and Trinity/Families/Psalms behave like November
  obscure batches: roughly 65-150 more hymns over about 17 batches of 25.
  The next 2-3 batches (rest of Intercession into Funeral Hymns) will
  discriminate between those cases far better than this pilot can.
- Effort observed: about 25 Hymnary searches + 6 second searches + 18 page
  opens + record build/merge/test for one batch. Search/open phase is the
  bulk; merge/test is minutes once lyrics are captured. Budget roughly
  1.5-2.5 agent-hours per batch at this verification depth, less when yield
  is low (fewer records to build), more when many pages need instance-level
  lyric capture.
- Recommendation: continue, but re-decide after batch 341 or 342 with
  Intercession/Funeral yield in hand, before committing to the Trinity
  block. The pilot proves the pipeline and rights handling; it does not
  prove the tail yield. Batch 340 not started, per instructions.
