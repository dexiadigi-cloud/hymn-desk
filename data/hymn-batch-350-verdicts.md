# Hymn Desk batch 350 verdicts

Research only. No merge was performed and `hymns.json` was not edited.

Hymnary-only rule applied absolutely: a hymn was added only where Hymnary itself provides representative text and the words are public domain. Non-Hymnary sources were not used to supply shipped lyrics, even where they confirmed an interpreted first line or the hymn's existence. Every FAILED verdict below had two Hymnary searches (an exact or heading-focused search, then a variant search), except queue 298, where the Hymnary text page itself was opened and found to carry no representative text (that entry also had two searches before the page was opened). Queue 284 also had two searches plus an instance-page open.

Slice: `hymn-vol6-8-queue-20261212.json['queue'][275:300]`, queue 275-299, worklist 288-316 (with gaps). Queue 275-295 are Charles Wesley, volume 7, *Hymns and Prayers to the Trinity*; queue 296-297 are Charles Wesley, volume 7, *Preparation for Death, in Several Hymns*; queue 298-299 are John and Charles Wesley, volume 8, *Versions and Paraphrases of Select Psalms* (kind `psalm`). Several queue first lines are OCR-damaged; interpreted readings used for searching are given per entry. All queue entries carry the reason "body hymn with no worklist entry (contents omitted it or collapsed it into another slot)".

Result: **0 ADDED, 25 FAILED** of 25.

Failed breakdown:
- 23 with no matching Hymnary representative-text page after two searches (queue 275-283, 285-297, 299).
- 1 with a Hymnary instance listing only and no representative text obtainable (queue 284).
- 1 with a Hymnary text page but no representative text shown, despite Copyright: Public Domain (queue 298).

No Hymnary 429, rate limit, or block was encountered, so no entry is left unverified on that ground.

## ADDED (0)

None. No entry in this slice had Hymnary representative text that could be shipped under the Hymnary-only rule, so `hymn-batch-350-records.json` is an empty array.

## FAILED (25)

### Queue 275 (worklist 288) - "Thou unsearchable Three" - FAILED, no Hymnary page

Queue line "Tuov unsearchable Three," (XXVI), interpreted as "Thou unsearchable Three". Two Hymnary searches found no matching representative-text page. Near misses included "Hail, Father, Son, and Holy Ghost" / "One God in Three Persons", "O God, thou bottomless abyss" / "The Unsearchable", Samuel Wesley's "Hail, Holy Ghost, Jehovah, Third", "Hail, co-essential Three", "Hail, holy, holy, holy Lord, Whom One in three we know", "Father, Son and Holy Ghost, One in Three", and "Come, Father, Son, and Holy Ghost, One God in person three"; none substituted.

### Queue 276 (worklist 290) - "Right notions have their slender use" - FAILED, no Hymnary page

Queue line "RicurT notions have their slender use," (XXVIII), interpreted as "Right notions have their slender use". First Hymnary search returned no results; the second confirmed the reading only in a non-Hymnary source ("XXVIII. Right notions have their slender use. [from Hymns on the Trinity]"). No Hymnary representative-text page found; non-Hymnary text not used.

### Queue 277 (worklist 291) - "The Father freely justifies" - FAILED, no Hymnary page

Queue line "Tue Father freely justifies," (XXIX), interpreted as "The Father freely justifies". Two Hymnary searches found no matching page; a non-Hymnary Charles Wesley list confirms the hymn (1767c, 3x6, 888888) but cannot supply lyrics. Hymnary near miss was "Father of everlasting grace" only; not substituted.

### Queue 278 (worklist 293) - "Mysterious God in persons three" - FAILED, no Hymnary page

Queue line ": Mysterious God in persons three," (no. 31, printed 32, XXXII). Two Hymnary searches found no matching page; a non-Hymnary list confirms "Mysterious God in Persons Three (1767c, 7x8, CMD)". Near misses were an unrelated 1640 psalter/creed text mentioning persons three, "Thou great, mysterious God unknown", and "Come, Father, Son, and Holy Ghost"; none substituted.

### Queue 279 (worklist 294) - "Jesus, Thy precious passion" - FAILED, no Hymnary page

Queue line "Jesus, Thy precious passion" (no. 32, printed 32, XXXII). Two Hymnary searches found no matching page; a non-Hymnary list confirms "Jesus, thy precious passion (1767c)". Near misses included "Would Jesus have the sinner die?", "O Jesus, in pity draw near", "Jesus, Thine all victorious love", "Jesus, Thou all redeeming Lord", "Jesus drinks the bitter cup", "Jesus, Redeemer of mankind", and "Jesus, the word of mercy give"; none substituted.

### Queue 280 (worklist 295) - "How empty our external boast" - FAILED, no Hymnary page

Queue line "How empty our external boast," (no. 33, printed 32, XXXII). First Hymnary search returned no results; the second found only other Wesley "boast / outward things" hymns and collections. No matching representative-text page.

### Queue 281 (worklist 296) - "Abba Father cry" - FAILED, no Hymnary page

Queue line "Abba Father cry." with heading "I Abba Father cry." (no. 34); this may be a fragment or heading capture rather than a full first line, but that is not proven, so the verdict rests only on the searches. Two Hymnary searches found no matching representative-text page. The phrase occurs inside different hymns, including "Father--for Thou my Father art", "Thou hidden love of God", "Arise, my soul, arise", and, in a non-Hymnary Trinity text, hymn CVI "Come Holy Ghost, thou Lord most high"; none is the queued entry and none was substituted.

### Queue 282 (worklist 297) - "Faith, though rational, is founded" - FAILED, no Hymnary page

Queue line "Farr, though rational, is founded" (no. 35, printed 34, XXXIV), interpreted as "Faith, though rational, is founded". First Hymnary search returned no results; the second confirmed the reading only in a non-Hymnary Charles Wesley list (1767c, 4x8, 8787D). No Hymnary representative-text page found.

### Queue 283 (worklist 298) - "Bowels of Divine compassion" - FAILED, no Hymnary page

Queue line "BowEls of Divine compassion," (no. 36, printed 35, XXXV), interpreted as "Bowels of Divine compassion". Two Hymnary searches found no matching page; non-Hymnary references confirm the Wesley hymn title/first line but cannot supply lyrics. Near misses included "Love divine, all loves excelling", "O the depth of love divine", and "Jesus, Redeemer of mankind"; none substituted.

### Queue 284 (worklist 299) - "Father, to Thy protection" - FAILED, Hymnary instance only, no representative text obtainable

Queue line "FaTher, to Thy protection" (no. 37, printed 36, XXXVI), interpreted as "Father, to Thy protection". Two Hymnary searches found only a Hymnary instance listing: *The Camp-Meeting Chorister* no. 290, "Father, to thy protection", https://hymnary.org/hymn/CMC1844/290. That instance page was opened; the fetched text showed only the page title and Hymnary boilerplate, with no lyrics, author, meter, text authority, or representative text obtainable. Other near misses included "Father, refuge of my soul", "Father, glorify Thy Son", "Father, whose everlasting love", and the baptismal "Father, Son, and Holy Ghost, In solemn power come down"; none substituted, and no lyrics were taken from non-Hymnary sources.

### Queue 285 (worklist 300) - "Wisdom, and praise, and glory be" - FAILED, no Hymnary page

Queue line "WispoM, and praise, and glory be" (no. 38, printed 39, XXXIX), interpreted as "Wisdom, and praise, and glory be". Two Hymnary searches found no matching page. Near misses included Wesley versions of "Glory be to God on high", "God only wise, and great, and strong", "Glory, love, and praise, and honor", "Father of everlasting grace", "Be it my only wisdom here", and "Glory to God, and praise and love"; none substituted.

### Queue 286 (worklist 301) - "Father, Son, and Holy Spirit" - FAILED, no Hymnary page

Queue line "FaTher, Son, and Holy Spirit," (no. 39, printed 40, XL), interpreted as "Father, Son, and Holy Spirit". Two Hymnary searches found no matching page for this Spirit wording. Near misses included "Hail, co-essential Three" (with the line "Father, Son, and Spirit, hail!"), "Hail, holy, holy, holy Lord", "Come, Thou Almighty King", James Montgomery's "Holy, Holy, Holy Lord", and "Father, Son and Holy Ghost, One in Three, and Three in One" - note Ghost, not the queued Spirit, and a different hymn from *Hymns on the Lord's Supper* (1745). Also "Praise ye the Father for his lovingkindness" and "Come, Holy Ghost, our souls inspire", which end with the Father/Son/Holy Spirit wording but are different hymns; none substituted.

### Queue 287 (worklist 302) - "We God the Father praise" - FAILED, no Hymnary page

Queue line "We God the Father praise," (no. 40, printed 41, XLI). Two Hymnary searches found no matching page; a non-Hymnary Charles Wesley list confirms the hymn (1767c, 3x6, 666686) but cannot supply lyrics. Near misses included Samuel Wesley's "Hail, Father, whose creating call", "Holy, holy, holy Lord, God the Father, and the Word", "Sing we to our God above", the doxology "To God the Father, Son, And Spirit, One in Three", "Glory be to God on high", "Sing to the great Jehovah's praise", "Father, God, we glorify", and "Father and God of all mankind"; none substituted.

### Queue 288 (worklist 303) - "The sacred three conspire" - FAILED, no Hymnary page

Queue line "The sacred three conspire" (no. 41, printed 42, XLII). Two Hymnary searches found no matching page; the line is quoted in a non-Hymnary Wesleyan journal article ("The sacred three conspire / In love to fallen man"), which cannot supply shipped lyrics. Near misses included Samuel Wesley's "Hail, Holy Ghost, Jehovah, Third", "Hail, holy, holy, holy Lord", and "God of thine Israel's faithful three"; none substituted.

### Queue 289 (worklist 304) - "The Father, Son, and Spirit praise" - FAILED, no Hymnary page

Queue line "The Father, Son, and Spirit praise," (no. 42, printed 42, XLII). Two Hymnary searches found no matching Wesley page. The similar "To Father, Son, and Spirit praise" is A. T. Russell's translation of Gellert, not Wesley's queued hymn; other near misses were "Hail, co-essential Three" and "Father, Son and Holy Ghost, One in Three"; none substituted.

### Queue 290 (worklist 306) - "Father full of soft compassion" - FAILED, no Hymnary page

Queue line "FaTher full of soft compassion," (no. 44, printed 45, XLV), interpreted as "Father full of soft compassion". Two Hymnary searches found no matching page. Near misses included "Abba, Father, God of love" / "Heavenly Father, God of Love!", "Father, hear thy humble child", "Love divine", "Jesus, Thou art all compassion" (a text page with no representative text shown in the snippet, and a different hymn in any case), "Father, if Thou my Father art", "Father, whose everlasting love", and "Come, Father, Son, and Holy Ghost"; none substituted.

### Queue 291 (worklist 307) - "Thy Divinity's adorer" - FAILED, no Hymnary page

Queue line "Tuy Divinity's adorer," (no. 45, printed 46, XLVI), interpreted as "Thy Divinity's adorer". Two Hymnary searches found no matching page. Near misses included "O thou, whom all thy saints adore", "Love divine", "Heavenly Father, sovereign Lord", "All glory to our gracious Lord", "Holy as Thou, O Lord, is none", and "O the depth of love divine"; none substituted.

### Queue 292 (worklist 308) - "Kindler of seraphic fire" - FAILED, no Hymnary page

Queue line "Kindler of seraphic fire" (no. 46, printed 47, XLVII). Two Hymnary searches found no matching page; a non-Hymnary Charles Wesley list confirms the hymn (1767c, 3x6, 777777) but cannot supply lyrics. Near misses included the different hymn "Light of life, seraphic fire" (*Hymns and Sacred Poems*, 1749), "O thou who camest from above" ("kindle a flame of sacred love"), "Come, Holy Ghost, all-quickening fire" (no representative text shown in the snippet), and "Jesus, Thine all victorious love"; none substituted.

### Queue 293 (worklist 309) - "Who God in Christ discover" - FAILED, no Hymnary page

Queue line "Wuo God in Christ discover" (no. 47, printed 49, XLIX), interpreted as "Who God in Christ discover". First Hymnary search returned no results; the second confirmed the reading only in a non-Hymnary Charles Wesley meter list (1767c). No Hymnary representative-text page found.

### Queue 294 (worklist 310) - "Triune God of pardoning love" - FAILED, no Hymnary page

Queue line "Triune God of pardoning love," (no. 48, printed 50, L). Two Hymnary searches found no matching page. Near misses included "Come, Father, Son, and Holy Ghost" (with the line "The God of pard'ning love", a different hymn from *Short Hymns*, 1762), "Great is our Redeeming Lord", "Abba, Father, God of love", "God of love, who hearest prayer", and "Infinite, unexhausted Love"; none substituted.

### Queue 295 (worklist 312) - "Great Triune God, whose ruling power" - FAILED, no Hymnary page

Queue line "GreaT Triune God, whose ruling power" (no. 50, printed 52, LII; queue heading OCR "LIT."), interpreted as "Great Triune God, whose ruling power". Two Hymnary searches found no matching page; a non-Hymnary meter list confirms "Great triune God, whose ruling power (1767c)" but cannot supply lyrics. Near misses included "God of my life, whose gracious power", "Come, Thou Almighty King", "Hail, holy, holy, holy Lord", "Father, in whom we live" (with an "Eternal, Triune God" stanza), "God only wise, and great, and strong", and "God of unbounded Power"; none substituted.

### Queue 296 (worklist 313) - "Long in prayer and supplication" - FAILED, no Hymnary page

Queue line "Long in prayer and supplication" (*Preparation for Death*, HYMN XXX). Two Hymnary searches found no matching page; the hymn text appears in non-Hymnary Duke/Wesley Corpus editions of *Preparation for Death* (1772), which cannot supply shipped lyrics under the Hymnary-only rule. Hymnary near misses were other Wesley prayer hymns, including "Lord, I believe thy ev'ry word" / "The Aged Minister's Prayer"; not substituted.

### Queue 297 (worklist 314) - "So near the haven brought" - FAILED, no Hymnary page

Queue line "So near the haven brought," (*Preparation for Death*, HYMN XXXIX). Two Hymnary searches found no matching page; the hymn text appears in the non-Hymnary Wesley Corpus edition of *Preparation for Death* (1772), which cannot supply shipped lyrics. Near misses included "To the haven of Thy breast" / "Now to the haven of thy breast", "Jesus, lover of my soul" ("Safe into the haven guide"), "Merciful God, to Thee we cry", and "Lord, whom winds and waves obey"; none substituted.

### Queue 298 (worklist 315) - "Thee will I praise with all my heart" (Psalm IX) - FAILED, Hymnary text page with no representative text shown

Queue line "Thee will I praise with all my heart," (PSALM IX). Two Hymnary searches led to Hymnary's Charles Wesley person listing entry "Thee will I praise with all my heart, And tell mankind how good Thou art" (Charles Wesley, 1707-88, English, 2 instances), distinct from the Scottish Psalter Psalm 138 form "Thee will I praise with all my heart, I will sing praise to thee" (meter 8.6.8.6), which was not substituted. The Hymnary text page itself was opened: https://hymnary.org/text/thee_will_i_praise_with_all_my_heart_a - title/first line "Thee will I praise with all my heart, And tell mankind how good Thou art", author Charles Wesley, meter 8.8.8 D, language English, Copyright: Public Domain, but no representative text section and no lyrics shown. Following the batch 339/348 precedent, this fails under the current standard. No lyrics were taken from the *Methodist Hymn-Book* instance (Meth1933 no. 80, tune DRESDEN in a search snippet), non-Hymnary hymn sites, or Duke/Poetical Works texts.

### Queue 299 (worklist 316) - "Why standest Thou, O Lord" (Psalm X) - FAILED, no Hymnary page

Queue line "Wuy standest Thou, O Lord," (PSALM X), interpreted as "Why standest Thou, O Lord". Two Hymnary searches found no Wesley representative-text page. The only Hymnary matches were the later Psalter 1912 / PsH1934 Psalm 10 text "Why standest Thou afar, O Lord, Why art Thou hid in trouble's hour?" (meter 8.8.8.8, tunes BRIGGS/BROOKFIELD) and "Why dost Thou stand afar, O Lord, in our distress?", neither established as the Wesley Psalm X paraphrase; neither substituted.

## Validation

- `hymn-batch-350-records.json` parses as JSON and is an empty array; record count 0 matches the ADDED count.
- With 0 records, the 16-key schema check, rights 4-key check, exact-lyrics check, canonical scripture-code check, tune/null-tune check, and within-batch duplicate checks are vacuously satisfied; no record was created from non-Hymnary text.
- Distinctness: nothing was added, so no new id, normalized first line, or lyrics could duplicate the index. Index size checked at validation: 2,229 hymns in `hymns.json`.
- `hymns.json` was read only for the index count and was not edited; no merge was performed. Its md5 at validation was `9250fa62a09c87c16b8c0229b840f034` (5,813,204 bytes), unchanged by this task.
- No Hymnary 429, rate limit, or block was encountered during the searches or page opens, so no entry is reported unverified.
