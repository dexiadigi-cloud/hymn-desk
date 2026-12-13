# Hymn Desk batch 349 verdicts

Research only. No merge was performed and `hymns.json` was not edited.

Hymnary-only rule applied absolutely: a hymn was added only where Hymnary itself provides representative text and the words are public domain. Non-Hymnary sources were not used to supply shipped lyrics. Every FAILED verdict below had two Hymnary searches (an exact or heading-focused search, then a variant search).

Slice: `hymn-vol6-8-queue-20261212.json['queue'][250:275]`, queue 250-274, worklist 258-287 (with gaps). All 25 entries are Charles Wesley, volume 7. Queue 250-253 are from *Hymns on the Trinity* (1767); queue 254-274 are from *Hymns and Prayers to the Trinity*, the final section of that volume. Several queue lines are OCR-damaged; interpreted readings are given per entry.

Result: **3 ADDED, 22 FAILED** of 25.

Failed breakdown:
- 20 with no matching Hymnary representative-text page after two searches.
- 1 listed in Hymnary text results under Doxologies but with no representative-text page found after two searches and opening the listing page (queue 262).
- 1 where Hymnary lists a related title ("Thou God unsearchable, unknown", 6 instances) but no representative text was found and identity with the queue hymn was not established, so it was not substituted (queue 264).

No Hymnary 429, rate limit, or block was encountered.

## ADDED (3)

### Queue 261 (worklist 273) - "Holy, holy, holy Lord," - ADDED

- Hymnary: https://hymnary.org/text/holy_holy_holy_lord_god_the_father_and
- Title on Hymnary listings: "Holy, Holy, Lord (Wesley)". Text authority `holy_holy_holy_lord_god_the_father_and`.
- Representative text verified on the Hymnary page (source instance The Cyber Hymnal #2389): 3 stanzas of 8 lines, transcribed exactly into the record.
- Meter 7.7.7.7 D. Author Charles Wesley. Text source *Hymns on the Trinity*, 1767. Appears in 8 hymnals.
- No scripture refs shown on the Hymnary text page, so none shipped.
- Queue origin: *Hymns and Prayers to the Trinity* no. XI.
- Tune: null. The Hymnary text page lists BENEVENTO, an Agape setting, and HENDON (Malan) without establishing a dominant PD pairing, so no tune was shipped and the reason is recorded in the record.
- Distinctness: no id, normalized first-line, or lyrics match against the 2,229-record index. Near matches `holy-holy-holy` (Heber) and `hail-holy-holy-holy-lord-whom-one-in-thr` are different texts.
- Record id: `holy-holy-holy-lord-god-the-father-and-the-word`, with exactly the required 16 keys.

### Queue 266 (worklist 279) - "A thousand oracles divine" - ADDED

- Hymnary: https://hymnary.org/text/a_thousand_oracles_divine
- Title on Hymnary page: "Praise to the Trinity".
- Representative text verified on the Hymnary page (source instance The Cyber Hymnal #6670): 8 stanzas of 4 lines, transcribed exactly into the record.
- Meter 8.6.8.6. Copyright field on the page: Public Domain. Author Charles Wesley (1767). Published in 50 hymnals.
- Hymnary notes: *Hymns on the Trinity*, 1767, No. xvii in "Hymns and Prayers to the Trinity". Queue origin matches (no. XVII).
- Scripture references section on the Hymnary text page is empty, so none shipped.
- Tune: null. Hymnary lists AZMON (Glaser/Mason), TALLIS' ORDINAL, and WOODLAND (Gould); a single dominant PD pairing with clean composer attribution was not established from the page, so no tune was shipped and the reason is recorded in the record.
- Distinctness: no id, normalized first-line, or lyrics match against the 2,229-record index.
- Record id: `a-thousand-oracles-divine`, with exactly the required 16 keys.

### Queue 273 (worklist 286) - "Hail, co-essential Three" - ADDED

- Hymnary: https://hymnary.org/text/hail_coessential_three
- Representative text verified on the Hymnary page (source instance The Cyber Hymnal #2094): 4 stanzas of 7 lines, transcribed exactly into the record. Queue OCR read "Hatt"; interpreted reading confirmed by the Hymnary page.
- Meter 6.6.7.7.7.7. Author Charles Wesley. Text source *Hymns on the Trinity*, 1767. Appears in 12 hymnals.
- No scripture refs shown on the Hymnary text page, so none shipped.
- Queue origin: *Hymns and Prayers to the Trinity* no. XXIV.
- Tune: null. Hymnary listings associate ECCLES (Boggett), but composer dates and a dominant PD pairing were not established, so no tune was shipped and the reason is recorded in the record.
- Distinctness: no id, normalized first-line, or lyrics match against the 2,229-record index.
- Record id: `hail-co-essential-three`, with exactly the required 16 keys.

## FAILED (22)

### Queue 250 (worklist 258) - "His kingdom was the gift of God," - FAILED, no Hymnary page

Two Hymnary searches found no matching representative-text page. Non-Hymnary listings confirm the hymn exists but cannot supply shipped lyrics under the Hymnary-only rule. Near misses were general Wesley kingdom hymns; not substituted.

### Queue 251 (worklist 259) - "The Lord our God is only One," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "Hail, holy, holy, holy Lord", "One undivided Trinity", "God of unbounded Power", "Captain of Israel's host, and Guide", "None is like Jeshurun's God", "God of love, that hearest prayer"; not substituted.

### Queue 252 (worklist 260) - "Israel the Father calls His son," - FAILED, no Hymnary page

Two Hymnary searches found no matching page; the exact search returned no results. Near miss: "Captain of Israel's host, and Guide"; not substituted.

### Queue 253 (worklist 261) - "God whom we in Christ adore," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "All glory to our gracious Lord", "Great God, to me the sight afford", "O thou, whom all thy saints adore", "Infinite, unexhausted Love", "Lo! God is here let us adore", "Great is our redeeming Lord", "Father, whose everlasting love"; not substituted.

### Queue 254 (worklist 265) - "While the army above" - FAILED, no Hymnary page

Two Hymnary searches found no matching page. The heading tune reference "Away with our fears!" surfaced different Wesley hymns ("Away with our fears, our troubles and tears" and "Away with our fears! The Godhead appears"); neither is the queue text. Other near misses: "Hail, holy, holy, holy Lord", "Come, let us join our friends above", "Soldiers of Christ, arise"; not substituted.

### Queue 255 (worklist 266) - "Three persons there are" - FAILED, no Hymnary page

Two Hymnary searches found no matching page. A non-Hymnary Duke Trinity Hymns text exists but cannot supply lyrics. Near misses: "Hail, holy, holy, holy Lord", "Hail, co-essential Three"; not substituted.

### Queue 256 (worklist 267) - "God distinct in persons three," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Non-Hymnary evidence confirms 1767 existence but cannot supply lyrics. Near misses: "Come, Father, Son, and Holy Ghost, One God in person three", "Hail, Father, Son, and Holy Ghost", "A thousand oracles divine"; not substituted.

### Queue 257 (worklist 269) - "All hail, mysterious Trinity!" - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Non-Hymnary sources quote/list it (1767, meter 876886) but the Hymnary-only rule blocks use. Near miss: "Hail, holy, holy, holy Lord"; not substituted.

### Queue 258 (worklist 270) - "Worship and praise belong" - FAILED, no Hymnary page

Queue OCR read "Worsuip". Two Hymnary searches found no matching page. A non-Hymnary source quotes the opening but cannot supply lyrics. Near misses: "Hail, holy, holy, holy Lord", "Praise the Lord who reigns above", "A thousand oracles divine"; not substituted.

### Queue 259 (worklist 271) - "Fountain of Divine compassion," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. A non-Hymnary source quotes it but cannot supply lyrics. Near misses: "A fountain of life and of grace", "There is a fountain filled with blood", "Come, thou fount of every blessing"; not substituted.

### Queue 260 (worklist 272) - "Triumph, happy soul, to whom" - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Non-Hymnary scholarship quotes the full hymn (Trinity Prayers X) but cannot supply shipped lyrics. Near misses: "Happy the souls to Jesus joined", "Gracious soul, to whom are given", "How happy are they who the Savior obey"; not substituted.

### Queue 262 (worklist 274) - "Praise to the glorious Cause of all" - FAILED, listing only, no representative text found

Two Hymnary searches surfaced only a Hymnary text-results listing of this title under Doxologies; opening that listing page did not yield a representative-text page for it, and no author, meter, or lyrics were shown. Under the Hymnary-only rule there is no shippable text. Near misses: "Glory, love, and praise, and honor", "Glory be to God on high", "Glorious God, accept a heart", "O thou, whom all thy saints adore", "Infinite, unexhausted Love", "Meet and right it is to sing"; not substituted.

### Queue 263 (worklist 275) - "Praise to the glorious Three in One," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "Father, Son, and Holy Ghost, One in three, and three in one", "Hail, holy, holy, holy Lord", "Hail, co-essential Three", "Come, Father, Son, and Holy Ghost", "A thousand oracles divine", "Holy, holy, holy Lord"; not substituted.

### Queue 264 (worklist 277) - "God unsearchable, unknown," - FAILED, related Hymnary listing, no representative text, identity not established

Two Hymnary searches, including the variant "Thou God unsearchable, unknown", found that title in the Charles Wesley person listing (6 instances; Methodist Hymn-Book #298) but no representative-text page. The queue line lacks "Thou", and identity with the Trinity Prayers XV hymn was not established from Hymnary representative text, so nothing was substituted. Near misses: "Thou great mysterious God unknown", "O the depth of love divine", "O God, thou bottomless abyss", "Come, O thou Traveler unknown", "Hail, Father, Son, and Holy Ghost".

### Queue 265 (worklist 278) - "A Real Unity" - FAILED, no Hymnary page

Two Hymnary searches found no matching page; the exact search returned no results. The queue line may be a heading or title fragment for Trinity Prayers XVI rather than a true first line. Near miss: "Hail, holy, holy, holy Lord"; not substituted.

### Queue 267 (worklist 280) - "The Witnesses in heaven adored," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "O thou, whom all thy saints adore", "Head of Thy Church triumphant", "Let earth and heaven agree", "Savior of all, to thee we bow"; not substituted.

### Queue 268 (worklist 281) - "Thee, great tremendous Deity," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Non-Hymnary listing confirms it as a 1767 Trinity hymn (meter 886.886) but cannot supply lyrics. Near misses: "Tremendous God, with humble fear", "Tremendous Lord of earth and skies", "On Thee, great God, we still attend", "God of eternal majesty", "Great God, to me the sight afford"; not substituted.

### Queue 269 (worklist 282) - "To God the great Jehovah" - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "A thousand oracles divine", "Hail, holy, holy, holy Lord", "Sing to the great Jehovah's praise" (a different, earlier Wesley hymn), "None is like Jeshurun's God"; not substituted.

### Queue 270 (worklist 283) - "Omnipotent God, Eternal I am," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "Omnipotent Lord, my Savior and King", "God of unbounded Power", "Omnipotent King, who reignest on high", "Stand the omnipotent decree"; not substituted.

### Queue 271 (worklist 284) - "O Father of mercies, attend," - FAILED, no Hymnary page

Queue OCR read "O Fatueerr of mercies, attend,". Two Hymnary searches found no matching page. Non-Hymnary listing confirms it as a 1767 Trinity hymn but cannot supply lyrics; a similar line also appears as a later stanza in a children's hymn, which is not this text. Near misses: "O Father of mercy, be ever adored", "Father of mercies, send thy grace" (Doddridge), "Father of everlasting grace", "Father of omnipresent grace"; not substituted.

### Queue 272 (worklist 285) - "The Deity Trine One Being we name," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "Hail, holy, holy, holy Lord", "One undivided Trinity", "A thousand oracles divine"; not substituted.

### Queue 274 (worklist 287) - "The great God ever-bless'd" - FAILED, no Hymnary page

Two Hymnary searches, covering "ever-blessed" and "ever blest" variants, found no matching page. Near misses: "Hail, holy, holy, holy Lord", "A thousand oracles divine", "Hail, co-essential Three", "Holy, holy, holy Lord", "Father, in whom we live", and Isaac Watts's "To God the great, the ever blest" (different author and text); not substituted.

## Validation

- `hymn-batch-349-records.json` parses as JSON and holds 3 records.
- Every record has exactly the required 16 keys: author, authorYears, first_line, id, lyrics, meter, rights (words, translation, music, setting), scriptureRefs, sourceNote, sourceUrl, title, topics, tune, tuneComposer, wordsSource, wordsYear.
- Lyrics are non-empty and match the Hymnary representative texts verified on the text pages.
- Scripture refs: none shipped, because none were shown on the Hymnary text pages; any future refs must use canonical codes.
- Tune and tuneComposer are null in all 3 records, with the reason recorded in sourceNote and rights.music; rights.setting records that no setting is shipped.
- No duplicate id, normalized first line, or lyrics against the 2,229-record index, and no duplicates within the batch.
- `hymns.json` was read only for distinctness checking; it was not edited, and no merge was performed.
