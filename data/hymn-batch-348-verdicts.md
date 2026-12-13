# Hymn Desk batch 348 verdicts

Research only. No merge was performed and `hymns.json` was not edited.

Hymnary-only rule applied absolutely: a hymn was added only where Hymnary itself provides representative text and the words are public domain. Non-Hymnary sources were not used to supply shipped lyrics. Every FAILED verdict below had two Hymnary searches (an exact or heading-focused search, then a variant search), except queue 241, where the Hymnary text page itself was opened and found to carry no representative text.

Slice: `hymn-vol6-8-queue-20261212.json['queue'][225:250]`, queue 225-249, worklist 233-257. All 25 entries are Charles Wesley, volume 7, *Hymns on the Trinity* (1767). Several queue lines are OCR-damaged or are scripture-heading fragments; interpreted readings are given per entry.

Result: **1 ADDED, 24 FAILED** of 25.

Failed breakdown:
- 18 with no matching Hymnary representative-text page after two searches.
- 5 scripture-heading fragments with no matching Hymnary representative-text page after two searches (queue 226, 233, 237, 238, 248).
- 1 with a Hymnary text page but no representative text shown (queue 241).

No Hymnary 429, rate limit, or block was encountered.

## ADDED (1)

### Queue 225 (worklist 233) - "Spirit of truth, essential God," - ADDED

- Hymnary: https://hymnary.org/text/spirit_of_truth_essential_god
- Title on Hymnary page: "The Interpreter". Text authority `spirit_of_truth_essential_god`.
- Representative text verified on the Hymnary page (source instance Together in Song #426): 3 stanzas of 6 lines, transcribed exactly into the record.
- Meter 8.8.8.8.8.8. Copyright field on the page: Public Domain. Author Charles Wesley.
- Hymnary text listings show it in 34 hymnals; the Charles Wesley person listing shows 22 instances.
- Scripture refs from Hymnary instance listings, shipped in canonical codes: `1CO 2:1-10`, `ACT 1:3-11`, `2PE 1:19-21`.
- Queue origin: *Hymns on the Trinity* (1767), no. LXIV. Words source and year shipped on that basis; public-domain status also rests on the Hymnary copyright field and Charles Wesley (died 1788).
- Tune: null. The Hymnary text page lists SURREY (Carey), DAS NEUGEBORNE KINDELEIN, and CLARK (Harris) without establishing a dominant pairing, so no tune was shipped and the reason is recorded in the record.
- Distinctness: no id, normalized first-line, or lyrics match against the 2,225-record index. Near match `spirit-of-truth-descend` in the index is a different Charles Wesley text.
- Record id: `spirit-of-truth-essential-god`, with exactly the required 16 keys.

## FAILED (24)

### Queue 226 (worklist 234) - scripture-heading fragment, John 6:45, ending "...all taught of God" - FAILED, heading fragment

Two Hymnary searches found no matching representative-text page. This queue entry captured the scripture headings (John 6:45 and 1 Corinthians 2:13) of Trinity hymn LXV, whose actual first line is the queue 227 entry. Near misses were other Trinity material, including "Hail, holy, holy, holy Lord, Whom One in three we know"; not substituted.

### Queue 227 (worklist 235) - "Fulfilled in us we daily own" - FAILED, no Hymnary page

Exact and variant Hymnary searches found no text page. Non-Hymnary evidence exists for the hymn, but under the Hymnary-only rule it cannot supply shipped lyrics. Near misses: "Author of faith, eternal Word" and "Thy Church, O God, shall find fulfilled"; not substituted.

### Queue 228 (worklist 236) - "Who to the Holy Spirit lied," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: Samuel Wesley's "Hail Holy Ghost, Jehovah, Third" and Charles Wesley's "Spirit of faith, come down"; not substituted.

### Queue 229 (worklist 237) - "God, who did the Spirit bestow" - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "Thou, Lord, who didst our faith bestow", "Come, Thou all inspiring Spirit", "Father of omnipresent grace", and "Father of everlasting grace"; not substituted.

### Queue 230 (worklist 238) - "When the Spirit Thou bestow'st," - FAILED, no Hymnary page

Two Hymnary searches, covering spelling variants, found no matching page. Near misses as for queue 229, plus "Come, thou everlasting Spirit"; not substituted.

### Queue 231 (worklist 239) - "Who into temptation led" - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "While full of the malicious fiend", "Captain, we look to Thee", and "Enslaved to sense, to pleasure prone"; not substituted.

### Queue 232 (worklist 240) - "God of all consolation," - FAILED, no Hymnary page for this Trinity entry

Two Hymnary searches found only "God of all consolation, take", a different Charles Wesley text from 1747 (*Hymns for Those That Seek and Those That Have Redemption in the Blood of Jesus Christ*), already in the index as `god-of-all-consolation-take`. No Hymnary representative-text page for the Trinity queue entry was found; the 1747 text was not substituted.

### Queue 233 (worklist 241) - scripture-heading fragment, 1 Corinthians 2:11 - FAILED, heading fragment

Two Hymnary searches found no page for the queued Trinity hymn. Near misses: "Come Holy Ghost, our hearts inspire" (tagged with 1 Corinthians 2:11) and queue 225's "Spirit of truth, essential God"; both different, not substituted.

### Queue 234 (worklist 242) - "Thou shalt not tempt the Lord thy God:" - FAILED, no Hymnary page

First search found other temptation hymns, including "Shepherd divine, our wants relieve" and "Son of God, if thy free grace". The second exact-variant Hymnary search returned no results. No matching page; near misses not substituted.

### Queue 235 (worklist 243) - "Jehovah's Spirit of purest love" - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "Love divine, all loves excelling" and "Great God, to me the sight afford"; not substituted.

### Queue 236 (worklist 244) - "The Finger of our God most high," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "Righteous, O Lord, are all Thy ways", "God of unbounded Power", and "Come, O Thou Prophet of the Lord"; not substituted.

### Queue 237 (worklist 245) - scripture-heading fragment, Ezekiel 8:1, 3 - FAILED, heading fragment

Two Hymnary searches found no matching page. Near misses: "Hail, holy, holy, holy Lord" and "Caught by th'Almighty hand" (Ezekiel's valley, a different hymn); not substituted.

### Queue 238 (worklist 246) - scripture-heading fragment, Acts 4:24-25 - FAILED, heading fragment

Two Hymnary searches found no Charles Wesley Trinity text page for this entry; results were general Acts 4 person, text, and hymnal pages, plus unrelated servant and David hymns such as "Behold the Servant of the Lord". Not substituted.

### Queue 239 (worklist 247) - "The Lord who did by David speak," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "Captain of Israel's host, and Guide", "The Lord unto my Lord thus spake", Watts's "Hear what the Lord in vision said", and "Gracious Lord, remember David"; not substituted.

### Queue 240 (worklist 248) - "Israel's Lord and God supreme" - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "I too will magnify the Lord", "None is like Jeshurun's God", "Captain of Israel's host, and Guide", "God of thine Israel's faithful three", and "Eternal Lord of earth and skies"; not substituted.

### Queue 241 (worklist 249) - "Whither shall a creature run?" - FAILED, Hymnary page but no representative text

The Hymnary text page exists: https://hymnary.org/text/whither_shall_a_creature_run . It was opened and verified directly on Dec 12, 2026. The page gives first line, author Charles Wesley, Copyright: Public Domain, and 2 instances, but shows no representative text. Under the Hymnary-only rule, lyrics from non-Hymnary sources must not be shipped, so this entry fails despite the page existing. The different hymn "Whither, O whither should [shall] I fly" was not substituted.

### Queue 242 (worklist 250) - "Why is He call'd, that Man adored," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "O Father of mercy, be ever adored", "O Thou, before the world began", "O thou, whom all thy saints adore", and other Trinity hymns such as "Hail, holy, holy, holy Lord"; not substituted.

### Queue 243 (worklist 251) - "What by the Lord of Hosts was said," - FAILED, no Hymnary page

Two Hymnary searches found no matching page; results were dominated by "Captain of Israel's host, and Guide" and other Lord-of-hosts hymns such as "Lord of hosts, we bow before Thee". Not substituted.

### Queue 244 (worklist 252) - "For One all-perfect God we plead," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "Father of omnipresent grace", "Who can worthily commend", and "Come, Father, Son, and Holy Ghost, One God in person three"; not substituted.

### Queue 245 (worklist 253) - "The Spirit of Jehovah came," - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: Samuel Wesley's "Hail Holy Ghost, Jehovah, Third", Charles Wesley's "Spirit of faith, come down", and "Come, Thou all inspiring Spirit"; not substituted.

### Queue 246 (worklist 254) - "If subject to Another's will" - FAILED, no Hymnary page

Two Hymnary searches found no matching page; the first returned almost nothing relevant, and the second returned other Wesley will and obedience hymns such as "Behold the Servant of the Lord" and "O Thou who wouldst not have". Not substituted.

### Queue 247 (worklist 255) - "Lo, like one of Us the man" - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "Sons of men, behold from far" and "Jesus, Lord, we look to Thee"; not substituted.

### Queue 248 (worklist 256) - "...God were manifested there," under the Genesis 35 heading - FAILED, heading fragment

Two Hymnary searches found no matching page. Near misses: "Hail, holy, holy, holy Lord" and "Holy, holy, holy Lord" from *Hymns on the Trinity* (1767); not substituted.

### Queue 249 (worklist 257) - "What nation is so high" - FAILED, no Hymnary page

Two Hymnary searches found no matching page. Near misses: "Wherefore do the nations wage", "Look unto him, ye nations", Samuel Wesley's "Ye nations, who the globe divide", and "Come, Desire of nations, come"; not substituted.

## Validation

- `hymn-batch-348-records.json` parses as JSON and holds 1 record.
- The record has exactly the required 16 keys: author, authorYears, first_line, id, lyrics, meter, rights (words, translation, music, setting), scriptureRefs, sourceNote, sourceUrl, title, topics, tune, tuneComposer, wordsSource, wordsYear.
- Lyrics are non-empty and match the Hymnary representative text verified on the text page.
- Scripture refs use canonical codes (`1CO`, `ACT`, `2PE`).
- Tune and tuneComposer are null, with the reason recorded in sourceNote and rights.music; rights.setting records that no setting is shipped.
- No duplicate id, normalized first line, or lyrics against the 2,225-record index, and no duplicates within the batch.
- `hymns.json` was read only for distinctness checking; it was not edited, and no merge was performed.
