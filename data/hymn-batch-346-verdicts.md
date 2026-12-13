# Hymn Batch 346 - Verdicts (vols. 6-8 program, RESEARCH ONLY)

Run Dec 12, 2026. Hymnary-only rule ABSOLUTE: no Hymnary representative
text, no entry; non-Hymnary sources were never used for lyric text, even
where snippets confirmed a hymn exists. Two searches before any FAILED
verdict (site:hymnary.org/text exact cleaned first line, plus a variant
keyword/scripture search; OCR-damaged lines also searched in their
interpreted reading). No merge; hymns.json not edited.

Slice: hymn-vol6-8-queue-20261212.json ['queue'][175:200], 25 entries,
queue order. All Charles Wesley, volume 7, Hymns on the Trinity
(queue nums. XIV-XXXVIII as printed in the queue). Queue indices below
are 175-199; worklist indices in parentheses.

Result: **1 ADDED, 24 FAILED**.
Failure breakdown: 17 no Hymnary representative-text page after two
searches; 7 scripture-heading fragments (queue 180, 181, 184, 187, 191,
193, 195 - queue first line is a scripture heading or heading
continuation, not a recoverable hymn first line, and no Hymnary page
was found for the heading in either search); 0 page with no
representative text; 0 duplicate; 0 unverified. No rate-limit / 429 /
block encountered.

The near-zero yield continues the batch 345 pattern in the Trinity
material. Near-miss Hymnary pages below are different hymns and were
not substituted.

## Added (1)

- queue 179 (wi 187) "God, the offended God most high" - ADDED as
  id god-the-offended-god-most-high, title "Ambassadors for Christ".
  Hymnary representative text fetched Dec 12, 2026 from
  https://hymnary.org/text/god_the_offended_god_most_high
  (source instance The Cyber Hymnal #145): 4 stanzas, transcribed
  exactly. Hymnary text listing: 24 instances, meter 8.8.8.8, Charles
  Wesley. Cyber instance text information: author year 1767, source
  Hymns on the Trinity, 1767, Copyright: Public Domain. Words PD
  (Wesley died 1788). Scripture 2CO 5:20 per Hymnary instance listing.
  No tune shipped: the Cyber instance pairs BROOKFIELD (Thomas Bishop
  Southgate, 1855, Public Domain per Hymnary), but dominance of that
  pairing across the 24 instances was not established in this batch,
  so tune/tuneComposer are null with the reason in sourceNote.
  Distinctness: first line and id checked against the 2,225-record
  index, no duplicate (index "o-my-offended-god" is a different hymn).

## Failed - scripture-heading fragments, no Hymnary page (7)

- queue 180 (wi 188) 1 John 5:20 heading, "We are in Him that is true,
  even in His Son" - both searches returned only person/search pages.
  No text page.
- queue 181 (wi 189) Colossians 2:8-9 heading continuation,
  "philosophy and vain deceit, after the tradition of men, and not" -
  searches returned "Hail, holy, holy, holy Lord, Whom One in three we
  know" and other Colossians hymns. Different hymns, not substituted.
- queue 184 (wi 192) Jeremiah 23:6 heading continuation, "called,
  Jehovah our Righteousness." - searches returned Doddridge's
  "Saviour divine, we know thy name" (Jehovah our Righteousness),
  a different author/text. Not substituted.
- queue 187 (wi 195) Matthew 19:17 heading continuation, "good but
  One, that is God," - searches returned Trinity hymns such as "Hail,
  holy, holy, holy Lord" and "A thousand oracles divine". No page.
- queue 191 (wi 199) Acts 10:40 heading continuation, "us who did eat,
  &c." - searches returned Trinity/Ascension hymns ("Hail, holy,
  holy, holy Lord", "Spirit of truth, essential God", "Hail the Day
  That Sees Him Rise"). No exact page.
- queue 193 (wi 201) Ephesians 4:32 heading continuation, "Christ's
  Sake hath Forgiven you." - searches returned forgiveness/Ephesians
  hymns ("And Can It Be", "Arise, My Soul, Arise", "Great God, Who,
  Ready To Forgive"). No exact page.
- queue 195 (wi 203) John 6:38 heading continuation, "Will, but the
  Will of Him that Sent Me." - searches returned Trinity/will hymns
  and person pages. No exact page.

## Failed - no Hymnary representative-text page (17)

- queue 175 (wi 183) "We wait for the returning" (Titus 2:13) -
  searches returned "Until he come...", "Come, Thou long expected
  Jesus", "Jesus, Redeemer of mankind", and non-Hymnary collections.
  No page.
- queue 176 (wi 184) "God was in Christ, th' eternal Sire" (queue OCR
  "the'") - searches returned "Him of the Father's Very Essence",
  "Of the Father's Love Begotten", and other Trinity hymns. No page.
- queue 177 (wi 185) "A Wonderful plurality" (John 10:30) - exact
  search no results; variant found no Hymnary page (a non-Hymnary
  Trinity Hymns PDF confirms the hymn at XVIII, 1767, but was not
  used for lyrics under the Hymnary-only rule).
- queue 178 (wi 186) "Jesus, the truth we own," (John 14:11) -
  searches returned "Jesus, the Truth and Power Divine", "O Jesus,
  full of truth and grace", and other Jesus/truth hymns. No page.
- queue 182 (wi 190) "The Word was independent God," (John 1:1) -
  exact search no results; variant returned "Infinite God, to Thee
  we raise", "Holy as Thou, O Lord, is none", and other hymns.
- queue 183 (wi 191) "Jesus, Thou art the mighty God," - searches
  returned "Great God, to me the sight afford", "God of eternal
  majesty", "Let God, the mighty God", and others. No page.
- queue 185 (wi 193) "To destroy idolatry," (Isaiah 2:17-18) - exact
  search no results; variant returned other destroy/idolatry hymns.
- queue 186 (wi 194) "Jesus, the true Jehovah, hear!" - searches
  returned unrelated hymns ("Blessed Jesus, at Your Word", Hart's
  "Jesus is our God and Saviour"). No page.
- queue 188 (wi 196) "The end of sin and death is near:" - searches
  returned "Brethren, the end is near", "Woe to the men on earth who
  dwell", "'Tis finished! The Messiah dies", and other judgment
  hymns. No page.
- queue 189 (wi 197) "The kingdom He, as Man, receives," (1 Cor.
  15:28) - exact search no results; variant returned other
  kingdom/1 Corinthians hymns. No page.
- queue 190 (wi 198) "The nature which its power receives" - exact
  search no results; variant returned "God of my life, whose gracious
  power", "O the Depth of Love Divine", and other power/nature
  hymns. No page.
- queue 192 (wi 200) "The Father, full of love unknown," (queue OCR
  "Tue") - searches returned "Father, if Thou my Father art",
  "Father, whose everlasting love", "Father and God of all mankind",
  and others. No page.
- queue 194 (wi 202) "Who can forgive but God alone," (queue OCR
  "Wuo"; Colossians 3:13 heading) - searches returned "O God, to whom
  in flesh reveal'd", "Forgive my foes, it cannot be", "Great God,
  Who, Ready To Forgive", and other forgiveness hymns. No page.
- queue 196 (wi 204) "Nor His own will, as man, to do," - exact search
  no results; variant returned "O Thou, Before the World Began",
  "O Thou who wouldst not have", and other will hymns. No page.
- queue 197 (wi 205) "The mighty deeds in Jesus' name" - searches
  returned "Jesus! the name high over all" and other name/mighty
  hymns. No page.
- queue 198 (wi 206) "The kingdom is not Thine to give" - exact
  search returned only a hymnal page; variant returned "Now Is The
  Saint's Salvation Come", "Rejoice, the Lord is King!", and other
  kingdom hymns. No text page.
- queue 199 (wi 207) "One God to us, there is but One:" (1 Cor. 8:6)
  - searches returned "Come, Father, Son and Holy Ghost, One God in
  person three", "Hail, holy, holy, holy Lord", and person pages.
  No exact page.
