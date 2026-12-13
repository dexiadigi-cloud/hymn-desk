# Hymn Desk queues recovery - Dec 12, 2026

Jeremiah's decision Dec 12, 2026: locate or rebuild the three
unverified queues from the Nov 17, 2026 close note (memory
2026-11-17.md line 448): live-browser re-check list, Google Books
recovery list, 27 proposed extras. Hymnary-only rule absolute.
hymns.json untouched.

## Search coverage

~/workspace/hymn-desk/ (all files incl. data/ verdicts, work-*/
slug queues, NEXT10 verification files, next-batch-candidates.md),
~/workspace/flockpath/output/ (hymn-decisions-20261116.md and
hymn files), ~/memory/2026-11-16/17/18.md, memory search, and the
stalled-projects package. No standalone queue files exist for any
of the three. Two queues were never files: they are item-level
flags inside the batch verdict files. The third left no trace
beyond the close-note line.

## Queue 1: live-browser re-check - REBUILT, 42 hymns

File: hymn-queue-live-browser-recheck-20261212.md (beside this
report), rebuilt from item sections in hymn-batch-176..319
verdicts flagging "live-browser re-check". These are hymns whose
Hymnary page exists but text fetch could not verify it
(truncated/instances-only page, no copyright row or representative
text captured), plus fetch-failure unknowns (e.g. batch 202 M552
network error, batch 233 rate-limited slugs). A live-browser look
at the Hymnary page settles each one; Hymnary-only rule applies.

Already-done subset, evidence: the five
.bak-20261117-429recheck verdict backups (batches 277, 288, 294,
299, 300) diff against current verdicts in exactly 42 hymns
(11+13+5+6+7), each now reading "coordinator re-opened
2026-11-17, genuine HTTP 404". That rate-limit subset was
re-checked Nov 17 and closed as confirmed no-page; it is NOT in
the rebuilt queue. Two rebuilt-queue entries were also re-fetched
Nov 17 without resolution (batch 182 M68, batch 215 M883): text
fetch exhausted, live browser still the settling step, so they
stay in the queue.

Caution: 2 queue slugs match an existing index id
(jesus-was-ever-love-like-thine, some-put-their-trust-in-
chariots); verdicts say the Hymnary page is a different hymn /
different text, so slug match does not mean already added.

## Queue 2: Google Books recovery - REBUILT, 148 hymns

File: hymn-queue-google-books-recovery-20261212.md, rebuilt from
item sections in hymn-batch-167..319 verdicts flagging
"coordinator recovery (Google Books)". Mostly first lines or
stanzas lost in DJVU page gaps / OCR garbage, so no Hymnary slug
could be formed (121 of 148 have no slug) or the staged text is
incomplete. Recovery from a Google Books copy gives a clean
text; per the absolute Hymnary-only rule, each recovered hymn
still needs a Hymnary page and four-part verification before
entering the index - recovery alone adds nothing.

Caution: 6 queue slugs match an existing index id; treat as
same-first-line collisions to check, not as already added.

Overlap note: wave-summary paragraphs repeated across verdict
files (batches 265-274, 285-294, etc.) were excluded; counts are
item-level sections only, deduped by slug/heading.

## Queue 3: 27 proposed extras - TRULY LOST as a list

No file, and no hymn identities anywhere: the only trace in the
whole search is the Nov 17 close-note phrase "27 proposed
extras". next-batch-candidates.md and the NEXT10 verification
files are the Nov 1-5 growth batches (7 -> 17 -> 27 -> 37 index
era), already merged long before Nov 17, and contain no
27-item proposal. hymn-decisions-20261116.md has no extras list.
Exact identities cannot be reconstructed from evidence, so no
queue file was invented. Recommendation: drop this queue; if
extras are wanted, propose a fresh list against the current
2,198 index and the 477 vols. 6-8 program.

## Verdict summary

- Live-browser re-check: rebuilt, 42 hymns, ready to work.
  42 rate-limit re-checks already done Nov 17 (all 404, closed).
- Google Books recovery: rebuilt, 148 hymns, ready to work.
  Recovery is step 1 only; Hymnary verification still gates entry.
- 27 proposed extras: lost, no identities recoverable. Drop it.
