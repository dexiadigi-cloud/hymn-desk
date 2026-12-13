# Hymn Batch 351 - Verdicts (vols. 6-8 program, RESEARCH ONLY)

Run Dec 12, 2026, per Jeremiah's approval of all remaining batches.
Hymnary-only rule ABSOLUTE: ADDED only with Hymnary representative
(or instance) text and public-domain words; non-Hymnary sources never
supply shipped text. Two Hymnary searches before any FAILED verdict:
(1) `site:hymnary.org/text` plus the exact cleaned first line, and
(2) a variant search (`site:hymnary.org` exact phrase / distinctive
shorter phrase, Wesley, Psalm number). Where the Hymnary text page
itself was opened and showed no usable text, that page check stands
in place of the second search (batch 348 precedent).
Slice: `data/hymn-vol6-8-queue-20261212.json` `['queue'][300:325]`,
queue 300-324 (worklist 317-341), queue order, no cherry-picking.
All 25 are vol. 8, *Versions and Paraphrases of Select Psalms*,
John and Charles Wesley, kind `psalm`. Research only: no merge
performed, `data/hymns.json` untouched (index held 2,229 hymns at
check).

Result: **1 ADDED, 24 FAILED**.
Failure breakdown: 22 no Hymnary text page after two searches,
2 Hymnary page exists but no usable representative/instance text
(1 copyright-blocked, 1 PD but no lyrics displayed), 0 fragment,
0 duplicate.
No rate-limit / 429 / blocking encountered; nothing unverified.

Rights pattern for the add: words Public Domain, US (Charles Wesley,
1707-1788); translation not applicable (English original); tune
null / words-only (listed pairing COMPLETE IN THEE not established
as a dominant PD pairing with a verified pre-1929 composer).

## Added

1. ADDED - "Blest is the man, supremely blest" (queue 316, Psalm
   XXXII) - https://hymnary.org/hymn/CYBER/12600 - Cyber Hymnal
   instance text on Hymnary, 9 stanzas of 8 lines, transcribed
   exactly; text authority blest_is_the_man_supremely_blest, author
   Charles Wesley 1707-1788, meter 8.8.8.8, appears in 5 hymnals,
   scripture Psalm 32 (PSA 32), Hymnary Text Sources: *Hymns for
   Times of Trouble and Persecution* (1744). The representative text
   currently shown on the Hymnary text page is a modernized
   4-stanza alt form from *Hymns and Devotions for Daily Worship*
   #90b (first line "Blest is the soul, supremely blest"); that alt
   form was NOT shipped - the original-form Cyber instance text was
   shipped instead, per batch 339/340/341/344 precedent
   (representative or instance text). Tune COMPLETE IN THEE listed
   but not shipped (composer/dominance not verified PD). Distinct
   from index: no id, normalized first-line, or lyrics match in
   hymns.json (2,229 checked); the indexed Psalm 32 "Blest is the
   man, for ever blest" is Isaac Watts, a different text.

## Failed - Hymnary page exists, no usable text

2. FAILED - "My God, my God! I cry to Thee!" (queue 307, Psalm XXII)
   - https://hymnary.org/text/my_god_my_god_i_cry_to_thee_wesley -
   page opened: paraphraser Charles Wesley (1748), meter
   8.8.6.8.8.6, source MS Psalms, ca. 1748, 1 instance
   (*Hymns and Devotions for Daily Worship* #126a3, alt.), but
   Hymnary states "Representative text cannot be shown for this
   hymn due to copyright" and the instance page shows no lyrics.
   Distinct from the Psalter 1912 / Cyber #4229 "My God, my God, I
   cry to Thee; O why hast Thou forsaken me?" (8.8.8.8, anonymous)
   and from Wesley "My God, my God, to thee I cry" (8.6.8.6, 81
   hymnals); neither substituted.
3. FAILED - "Jesus the good Shepherd is" (queue 308, Psalm XXIII)
   - https://hymnary.org/text/jesus_the_good_shepherd_is - page
   opened: author Charles Wesley, title "Bread of Heaven", meter
   7.7.7.7.7.7, Copyright: Public Domain, 3 instances (Methodist
   Hymn-Book with Tunes; Hymns and Psalms), but no representative
   or instance lyrics displayed, so no exact text to ship under
   the Hymnary-only standard. Non-Hymnary copies (e.g. set to
   GETHSEMANE / BREAD OF HEAVEN) were not used for text.

## Failed - no Hymnary text page after two searches

Near misses named are other authors' versions of the same psalm or
different Wesley hymns; none was substituted.

4. FAILED - "On the Lord my soul is stay'd" (queue 300, Psalm XI).
   Near misses: Wesley "How do Thy mercies close me round",
   "Thou very present Aid", "Jesus, Lover of my soul".
5. FAILED - "Help, O Lord! the faithful fail" (queue 301, Psalm
   XII; queue OCR "Hetp"). Near misses: "Help, Lord, to whom for
   help I fly", "The dreadful day is come", "Cast on the fidelity".
6. FAILED - "How long wilt Thou forget me, Lord?" (queue 302,
   Psalm XIII). Same first line exists on Hymnary in several
   non-Wesley versions (Scottish/Irish Presbyterian 8.6.8.6,
   Tate/Brady-type, Watts-type "must I forever mourn", Psalter
   1934 7.6.7.6 D); no Wesley version identified. Not substituted.
7. FAILED - "O Lord, Thy faithful servant save" (queue 303, Psalm
   XVI; queue OCR "O Lorn"). Near misses: "Savior, we now rejoice
   in hope", "Cast on the fidelity", "Behold the servant of the
   Lord". (Text confirmed in non-Hymnary Wesley collections only;
   not usable for shipped text.)
8. FAILED - "Thee will I love, O Lord, my power!" (queue 304,
   Psalm XVIII). Near misses: Scheffler/John Wesley "Thee will I
   love, my strength, my tower" (different hymn), Watts and
   Scottish "Thee will I love, O Lord, my strength".
9. FAILED - "Our souls the book of nature draws" (queue 305, Psalm
   XIX). Near misses are Watts Psalm 19 versions ("Behold the
   lofty sky", "Great God, the heav'ns well order'd frame", "The
   heavens declare thy glory, Lord") and Wesley "Christ, whose
   glory fills the skies".
10. FAILED - "The soul shall be glad, In Jesus restored" (queue
    306, Psalm XXI). Wesley "Let all men rejoice, by Jesus
    restored" appeared but was not established as the same hymn;
    not substituted. Other near misses: "All glory to God, and
    peace upon earth", "O how happy are they".
11. FAILED - "To Thee, O Lord, my soul I raise" (queue 309, Psalm
    XXV). Near misses: Scottish "To thee I lift my soul", Trinity
    Psalter "Lord, I lift my soul to thee", Richter/John Wesley
    "My soul before Thee prostrate lies".
12. FAILED - "Give sentence, Lord, with me" (queue 310, Psalm
    XXVI). Near misses: Scottish/Watts "Judge me, O Lord..."
    versions of Psalm 26.
13. FAILED - "The Lord my great salvation is" (queue 311, Psalm
    XXVII; queue OCR "Tue Lord"). Near miss: "My light, my great
    salvation is the Lord" (New Version, 1 hymnal, Psalm 27) -
    different first line/author, not substituted. Also Wesley
    "God of my salvation, hear".
14. FAILED - "To Thee, my Lord, my Rock, I cry" (queue 312, Psalm
    XXVIII). Near misses: "To thee, O Lord, my Rock, I cry"
    (NVPD1752, Psalm 28, different wording), "O Lord, my Rock, to
    Thee I cry" (NVPD1760), Wesley "My God, my God, to thee I
    cry", "Author of faith, to Thee I cry".
15. FAILED - "Ye worms, that wear an earthly crown" (queue 313,
    Psalm XXIX). Near miss: Wesley "Ye worms of earth, arise"
    (Cyber #11654) - different hymn.
16. FAILED - "Lord, I will exalt Thy grace" (queue 314, Psalm XXX;
    queue OCR "Lorp"). Near misses: Scottish "Lord, I will thee
    extol, for thou", Watts "I will extol thee, Lord, on high",
    Wesley "My heart is fixed, O God" (Psalm 57/108).
17. FAILED - "In Thee, O Lord, I trust" (queue 315, Psalm XXXI).
    Near misses: Scottish "In thee, O Lord, I put my trust",
    Psalter 1912 "In Thee, O Lord, I put my trust" (tune NAOMI),
    Reissner/Winkworth "In You, Lord, I have put my trust", Watts
    Psalm 31 parts.
18. FAILED - "The Lord whose saving love I feel" (queue 317, Psalm
    XXXIV). Near misses: Wesley "Thy ceaseless, unexhausted
    love", "Great is our redeeming Lord", "Jesus, Redeemer of
    mankind".
19. FAILED - "O Lord, maintain my righteous plea" (queue 318,
    Psalm XXXV; queue OCR "O Lorp"). Near misses: Psalter 1912
    "Be Thou my helper in the strife" ("O Lord, my righteous
    cause maintain" is a later line there), Watts "Now plead my
    cause, Almighty God", Wesley "O Thou, who plead'st the
    widow's cause".
20. FAILED - "My heart, to every vice inclined" (queue 319, Psalm
    XXXVI). Wesley "While full of the malicious fiend" (HDDW2024
    #124a) appeared but was not established as the same hymn; not
    substituted. Other near misses: "What is our calling's
    glorious hope", "O God, to whom in flesh reveal'd".
21. FAILED - "Fret not thyself in vain" (queue 320, Psalm XXXVII;
    queue OCR "FreEtT/Freett"). Near misses: Psalter 1912 "Fret
    not thyself, nor envious be" (tunes ARIEL/JOSEPHINE), Scottish
    "For evil-doers fret thou not", NVPD1752 "Fret not thyself,
    tho' wicked men".
22. FAILED - "In vengeance, Lord, rebuke me not" (queue 321, Psalm
    XXXVIII). Near misses: Watts Psalm 38 "Amidst thy wrath
    remember love" and Psalm 6 "In anger, Lord, rebuke me not",
    Wesley "Have mercy, Lord, Thy wrath remove".
23. FAILED - "While my foes are in my sight" (queue 322, Psalm
    XXXIX). Near misses: Scottish "I said, I will look to my
    ways", Anne Steele Psalm 39, "Resolv'd to watch o'er all my
    ways".
24. FAILED - "Patient I waited for the Lord" (queue 323, Psalm
    XL). Near misses: Watts "I waited patient for the Lord",
    Scottish "I waited for the Lord my God", "I waited meekly for
    the Lord".
25. FAILED - "Bless'd is the man whose kind relief" (queue 324,
    Psalm XLI). Near misses: Watts "Blest is the man, whose
    tender care" / "Blest is the man, whose breast can move"
    (Psalm 41), Scottish "Blessed is he that wisely doth", "The
    man is blest that doth provide".

## Validation

- `data/hymn-batch-351-records.json` parses as JSON, 1 record.
- Record has exactly the 16 schema keys (author, authorYears,
  first_line, id, lyrics, meter, rights, scriptureRefs, sourceNote,
  sourceUrl, title, topics, tune, tuneComposer, wordsSource,
  wordsYear); rights has exactly words, translation, music,
  setting.
- first_line matches the lyrics opening; scriptureRefs canonical
  (PSA 32); tune/tuneComposer null with reason in rights.music.
- Distinctness checked against hymns.json (2,229 records): no
  duplicate id, normalized first line, or lyrics.
- Research only: hymns.json not edited, nothing merged.
