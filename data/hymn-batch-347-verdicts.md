# Hymn Batch 347 - Verdicts (vols. 6-8 program, RESEARCH ONLY)

Run Dec 12, 2026. Hymnary-only rule ABSOLUTE: no Hymnary representative
text, no entry; non-Hymnary sources (Duke Wesley Center Trinity Hymns
PDF, CPDL meter lists, archive.org hymnals) were never used for lyric
text, even where snippets confirmed a hymn exists or recovered its
actual first line. Two searches before any FAILED verdict
(site:hymnary.org/text exact cleaned first line, plus a variant search;
OCR-damaged lines also searched in their interpreted reading, and
scripture-heading fragments also searched by heading/scripture and,
where recovered, by actual first line). No merge; hymns.json not edited.

Slice: hymn-vol6-8-queue-20261212.json ['queue'][200:225], 25 entries,
queue order. All Charles Wesley, volume 7, Hymns on the Trinity (1767),
nos. 39-64 (no. 59 absent from the slice; queue jumps 58 to 60). Queue
indices below are 200-224; worklist indices in parentheses.

Result: **2 ADDED, 23 FAILED**.
Failure breakdown: 16 no Hymnary representative-text page after two
searches (real first lines); 7 fragment (queue first line is a scripture
heading, actual opening not in queue, and no Hymnary page found for the
heading or the recovered actual first line); 0 page with no
representative text; 0 duplicate. No rate-limit / 429 / block
encountered.

The low yield fits the batch 339 warning that Hymns on the Trinity
material would yield far below the pilot. The two adds are consecutive
Cyber Hymnal entries (#12131, #12132) from Hymns on the Trinity, 1767.
Near-miss Hymnary pages below are different hymns and were not
substituted.

## Added (2)

- queue 217 (wi 225) no. 56 "The day of Christ, the day of God" -
  Hymnary representative text, The Cyber Hymnal #12131, page title
  "Over All, God Blessed For Ever", 6 stanzas, meter 8.8.8.8, appears
  in 32 hymnals, Text Sources: Hymns on the Trinity, 1767.
  https://hymnary.org/text/the_day_of_christ_the_day_of_god
  Tune null: competing pairings (BRYAN in the Cyber listing, REST
  elsewhere), no dominant PD pairing established; words only. No
  Copyright field was visible in the fetched page text; PD rests on
  Charles Wesley (died 1788) and the 1767 source. A non-Hymnary archive
  variant wording ("incarnate Deity") was not used; Hymnary wording
  ("expiring Deity") shipped.
- queue 218 (wi 226) no. 57 "Lo the great God will come from high," -
  Hymnary representative text, The Cyber Hymnal #12132, 2 stanzas of
  8 lines, meter 8.8.8.8, Source: Hymns on the Trinity, 1767,
  Copyright: Public Domain, Instances 1 of 1.
  https://hymnary.org/text/lo_the_great_god_will_come_from_high
  Tune null: single instance pairs JULIAN, not a dominant PD pairing;
  words only.

Both checked distinct against hymns.json (2,225 records): no id,
first-line, or title match.

## Failed - no Hymnary representative-text page (16)

- queue 201 (wi 209) no. 40 "Our heavenly Master is but One," - variant
  found only the Duke Trinity Hymns PDF (XL, Matt 23:10, non-Hymnary)
  and unrelated archive texts. Near misses: "Father of Omnipresent
  Grace", "Captain of Israel's host". No Hymnary page.
- queue 202 (wi 210) no. 41 "The Father greater than the Son" - variant
  found only the Duke PDF (XLI, John 14:28) and unrelated material.
  Near misses: "Father, Glorify Thy Son", "To God the Father, Son".
  No Hymnary page.
- queue 203 (wi 211) no. 42 "The Partner of our flesh and blood," -
  variant found only the Duke PDF (XLII, 1 Cor 11:3) and Hymnary "And
  Let Our Bodies Part", a different hymn. No page for this text.
- queue 207 (wi 215) no. 46 "Jesus hath bought us with His blood,"
  (Jude 4) - variant found the Duke PDF (XLVI, confirms the hymn) and
  Hymnary "Jesus hath sought us; Jesus hath bought us", a different
  hymn. No page for this text.
- queue 208 (wi 216) no. 47 "The only wise almighty God" - searches
  returned Hymnary "Thou, the eternal Lord" / "The only wise God",
  "God Only Wise, and Great, and Strong" (Families 1767, different),
  and Watts "To God the only wise"; a non-Hymnary 1816 collection
  snippet shows the opening lines but was not used. No exact Hymnary
  representative-text page.
- queue 209 (wi 217) no. 48 "God made known the mystery," (queue OCR
  "Gop") - variant found only the Duke PDF text (Gal 1, non-Hymnary),
  a CPDL meter-list mention (1767b), and Hymnary "Hail, holy, holy,
  holy Lord" / "Thou great, mysterious God unknown", different hymns.
  No page.
- queue 211 (wi 219) no. 50 "All who partake of Christ, partake" -
  exact search no results; variant found only non-Hymnary Poetical
  Works / archive material. No Hymnary page.
- queue 212 (wi 220) no. 51 "Jehovah by Himself hath sworn," (Isa
  45:23) - searches returned Olivers "The God of Abraham Praise"
  ("He by himself hath sworn" stanza, different hymn), "None Is Like
  Jeshurun's God", and a CPDL meter-list mention (1767b). No page.
- queue 213 (wi 221) no. 52 "Jesus, Jehovah, God," - variant found the
  Duke PDF, a CPDL S.M. list mention (1767b), a Wesley Center index
  line (Methodist Hymnal #583, S.M.), and Hymnary "Hail, holy, holy,
  holy Lord". No Hymnary representative-text page surfaced in either
  search.
- queue 214 (wi 222) no. 53 "God did the testament enjoin," (queue OCR
  "Gop", Heb 9:20) - exact search no results; variant found only a
  CPDL meter-list mention (1767b) and archive hymnals. No page.
- queue 215 (wi 223) no. 54 "Very man, and very God," - searches
  returned Vischer "We bless Thee, Jesus Christ our Lord" ("O very
  Man, and very God" stanza, different author/text) and a CPDL list
  mention (1767b, 3x6, 777777). No Hymnary page.
- queue 219 (wi 227) no. 58 "The self-same act of grace Divine" -
  searches returned "The principle of grace divine" and other grace
  hymns, plus a CPDL L.M.D. list mention (1767b). No page.
- queue 220 (wi 228) no. 60 "Holy Ghost, regard our prayers," (queue
  OCR "Hoty Guost") - searches returned "Come, Holy Ghost, our hearts
  inspire", "Come, Holy Ghost, all-quickening fire", Montgomery "Lord
  God, the Holy Ghost", and a CPDL list mention (1767b). No page.
- queue 222 (wi 230) no. 62 "Holy Ghost, apply Thy word" (queue OCR
  "Hoty Guost, apply. Thy word") - searches returned "Come, Holy
  Ghost, Our Hearts Inspire", Samuel Wesley "Hail Holy Ghost,
  Jehovah, Third", "Come, thou everlasting Spirit", and a CPDL list
  mention (1767b). No page.
- queue 223 (wi 231) no. 63 "The Holy Ghost in part we know," -
  searches returned the same Holy Ghost near misses as queue 222 and
  non-Hymnary quotation of the stanza (Hymns and Prayers to the
  Trinity no. 62 in secondary sources), not used for lyrics. No
  Hymnary page.
- queue 224 (wi 232) no. 64 "Whene'er our day of Pentecost" (queue
  "Whene'Er") - searches returned Wesley "Lord, we believe to us and
  ours" (Pentecost, different hymn), Montgomery "Lord God, the Holy
  Ghost" ("as on the day of Pentecost"), and Hymnary person pages.
  No page for this text.

## Failed - fragment: queue first line is a scripture heading (7)

Actual opening not captured in the queue; searched by heading/scripture
and, where a non-Hymnary snippet recovered the actual first line, by
that line on Hymnary as well. No Hymnary page found in any case.

- queue 200 (wi 208) no. 39, heading Matt 23:9, queue line "One is Your
  Father which is in heaven." Actual first line recovered from Duke
  snippet: "Our heavenly Father is but One". Hymnary search on that
  line found only near misses ("Abba, Father, God of love", "Father,
  Son, and Holy Ghost", Montgomery "Our Heavenly Father, Hear"). No
  page.
- queue 204 (wi 212) no. 43, heading Mark 13:32, queue line "not the
  angels which are in heaven, neither The Son, but The". Actual first
  line recovered from Duke snippet: "A child on us bestow'd". Hymnary
  search on that line found only "To us a child of royal birth" and
  "Rejoice in Jesu's birth", different hymns. No page.
- queue 205 (wi 213) no. 44, heading John 1:18; 14:8-9, queue line
  "Father-Hast Thou not known Mg, Philip? He that hath seen" (OCR).
  Actual first line recovered from Duke snippet: "He that hath seen
  th' Incarnate Son,". Hymnary search on that line found only other
  incarnation hymns and person pages. No page.
- queue 206 (wi 214) no. 45, heading 1 Cor 15:27, queue line "under
  Him, itis manifest that He Is Excepted which did put". Actual first
  line not recovered; searches found only commentary/Bible results.
  No Hymnary page.
- queue 210 (wi 218) no. 49, heading 1 Kings 8:39, queue line "Hearts
  of all the children of men." Actual first line not recovered;
  searches found only commentary/Bible results and near misses "O
  Thou, who know'st what is in man" and Montgomery "Searcher of
  hearts", different hymns. No page.
- queue 216 (wi 224) no. 55, heading Zech 12:10, queue line "shall
  look on Me whom they have Pierced." Actual first line not
  recovered; searches found only commentary/Bible results and near
  misses Watts "Infinite grief! amazing woe!" / "Look on Him Whom
  They Pierced" and Wesley "Jesus, let Thy pitying eye", different
  hymns. No page.
- queue 221 (wi 229) no. 61, heading Luke 2:26, queue line "that he
  should not see death, before he had seen the Lord's". Actual first
  line not recovered; searches found only Simeon/Nunc Dimittis
  material and near misses "Just and devout old Simeon liv'd" and
  Samuel Wesley "Hail Holy Ghost, Jehovah, Third", different hymns.
  No page.

## Validation

- hymn-batch-347-records.json parses as a JSON list of 2 records.
- Each record has exactly the 16 schema keys (author, authorYears,
  first_line, id, lyrics, meter, rights, scriptureRefs, sourceNote,
  sourceUrl, title, topics, tune, tuneComposer, wordsSource,
  wordsYear); rights has exactly words, translation, music, setting.
- Ids unique within the batch and absent from hymns.json; first lines
  and titles absent from hymns.json; lyrics do not duplicate any index
  record.
- Scripture refs use canonical codes already present in the index
  (PHP, COL, TIT, REV, ISA).
- Tune and tuneComposer null for both adds, with reasons in sourceNote
  and rights.music (competing pairings for queue 217; single-instance
  pairing for queue 218).
- hymns.json untouched: no merge performed, file not edited.
