"""Hymn Desk, Phase C step 1: match a pack to a public-domain hymn.

This is a SEPARATE API from Phos, by design. Scripture rights
and hymn rights are different: a hymn has four separately
copyrightable parts (Open Hymnal copying page, US law only):
1. music (melody), 2. setting (arrangement/harmony),
3. words (original language), 4. translation.
A hymn ships in Flockpath ONLY if all four parts that apply
are Public Domain in the US, with the setting named
explicitly. A familiar tune with a copyrighted modern
harmonization does NOT ship with that harmonization.
Examples found in verification, and excluded by this rule:
- All Things Bright and Beautiful: Shaw 1915/1921 and
  Rutter 1990 arrangements are NOT used; traditional
  ROYAL OAK melody only.
- The King of Love: Murray harmonization, copyright
  Downside Abbey, is NOT used; traditional ST. COLUMBA
  melody only.
- Amazing Grace: the 'ten thousand years' stanza is NOT
  Newton's and is omitted; Newton's stanzas 1-3 only.

Matching rule, deterministic, no model choice:
- +10 for a scripture reference match with a pack verse:
  book and chapter agree and the verse intervals overlap
  (e.g. hymn PSA 23 matches pack PSA 23:1; hymn
  ISA 55:1-12 matches pack ISA 55:6; pack ROM 5:6-8
  matches hymn ROM 5:8). Amazing Grace matches John 3
  by topic, not by exact ref, see below).
- +5 per topic overlap between pack topics and hymn topics.
- Ranking is score-first. On an equal score (after the
  first-topic and primary-theme tie-breaks), a hymn with a
  named tune ranks above a words-only hymn (tune null), so
  packs name a singable tune when the match is otherwise
  equal (Jeremiah, Dec 12, 2026). A higher-scoring
  words-only hymn still beats a lower-scoring tune-bearing
  one. Same rule in match() and related().
- Top match is auto-picked; top 3 are offered to the pastor
  to swap, as a choice, not a fix. If no hymn scores above
  0, Flockpath has no song section (original choruses were
  removed Nov 2, 2026).

Nov 5, 2026, round-5 fallback: when nothing scores above 0,
related() ranks every hymn by looser relatedness instead of
giving up: +5 per topic overlap, +3 when a hymn's scripture
anchor shares a book with a pack verse, +2 per pack-topic
word appearing in the hymn title or first line. The top 5
with a score above 0 come back flagged related, never
auto-picked: the pastor picks one if it fits, or no song.
A related hymn is still a verified public-domain hymn, so
any pick is safe; only the "exact match" claim is withheld.

Usage:
  python3 scripts/match_hymn.py GEN 1:1,GEN 1:31 creation,creator
  python3 scripts/match_hymn.py PSA 23:1,PSA 23:2 shepherd,provision
  python3 scripts/match_hymn.py JHN 3:16,ROM 5:8 grace,salvation,love
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "hymns.json"
DATA_ES = Path(__file__).resolve().parent.parent / "data" / "hymns-es.json"

def _fold(s):
    # Accent-insensitive matching: perdón -> perdon.
    return "".join(c for c in unicodedata.normalize("NFD", str(s or "").lower())
                   if unicodedata.category(c) != "Mn")

def _load(lang):
    path = DATA_ES if lang == "es" else DATA
    return json.loads(path.read_text(encoding="utf-8"))["hymns"]

# v40, Nov 7, 2026: theme-to-hymn table (Hymn Option A). Some topics a
# pastor is likely to pick have NO hymn carrying that topic tag in the
# index (patience, kindness, obedience, honesty, gratitude, protection,
# freedom), so the tag match never fires and the matcher falls back to
# related(), where a book match plus an alphabetical tie-break can pick
# a hymn that does not fit (that is how A Mighty Fortress, a strength
# and spiritual-warfare hymn, landed on a Forgiveness pack). This table
# maps those topics to a hymn that fits the theme. It is consulted only
# when the topic is not already a tag on that hymn, and it scores the
# same as a tag match (+5), so it is a curated tag, not an override:
# an exact scripture match (+10) still wins. The pastor can still swap
# from the top 3 candidates. Only mappings with a clear fit are listed;
# a topic with no confident fit is left unmatched rather than forced.
TOPIC_HYMNS = {
    "patience": "it-is-well-with-my-soul",
    "kindness": "what-a-friend-we-have-in-jesus",
    "obedience": "take-my-life-and-let-it-be",
    "honesty": "blest-are-the-pure-in-heart",
    "gratitude": "praise-god-from-whom-all-blessings-flow",
    "protection": "a-mighty-fortress-is-our-god",
    "freedom": "amazing-grace",
}

# Nov 11, 2026, v53, Phase 3 Spanish v1: the Spanish index
# carries English topic tags, so a pastor's Spanish topic
# ("Perdón") must normalize to the English tag before
# matching, or no topic ever matches. Only the common
# topics a pastor would type; an unmapped topic simply
# matches nothing, never a forced hymn.
ES_TOPIC_TO_EN = {
    "perdon": "forgiveness",
    "gracia": "grace",
    "fe": "faith",
    "esperanza": "hope",
    "amor": "love",
    "paz": "peace",
    "oracion": "prayer",
    "alabanza": "praise",
    "adoracion": "worship",
    "cruz": "cross",
    "jesus": "jesus",
    "salvacion": "salvation",
    "arrepentimiento": "repentance",
    "gratitud": "gratitude",
    "confianza": "trust",
    "consuelo": "comfort",
    "fortaleza": "strength",
    "victoria": "victory",
    "navidad": "christmas",
    "resurreccion": "resurrection",
    "pascua": "easter",
    "santidad": "holiness",
    "trinidad": "trinity",
    "iglesia": "church",
    "perseverancia": "perseverance",
    "servicio": "service",
    "guia": "guidance",
    "cercania": "closeness to God",
    "paciencia": "patience",
    "bondad": "kindness",
    "obediencia": "obedience",
    "honestidad": "honesty",
    "proteccion": "protection",
    "libertad": "freedom",
    "gozo": "joy",
    "creador": "creator",
    "amistad": "friendship",
    "compromiso": "commitment",
    "invitacion": "invitation",
    "evangelio": "gospel",
    "expiacion": "atonement",
    "avivamiento": "revival",
    "guerra espiritual": "spiritual warfare",
}

# Nov 11, 2026, v53: Spanish theme table, same rule as the
# English one (curated tag, only clear fits, never forced).
# The English table points at English hymn ids, so it does
# not apply to the Spanish index at all.
TOPIC_HYMNS_ES = {
    "forgiveness": "paz-con-dios",
    "grace": "dulces-momentos-consoladores",
    "love": "oh-que-amigo-nos-es-cristo",
    "faith": "castillo-fuerte-es-nuestro-dios",
    "hope": "el-senor-resucito",
    "patience": "mas-cerca-oh-dios-de-ti",
    "gratitude": "bendice-oh-alma-a-tu-creador",
    "protection": "castillo-fuerte-es-nuestro-dios",
}

def normalize_topics(topics, lang):
    # Lowercase, fold accents, and (Spanish) map the
    # pastor's Spanish topic to the English tag the index
    # carries. English topics pass through unchanged.
    out = []
    for t in topics:
        t = _fold(str(t).strip())
        if lang == "es":
            t = ES_TOPIC_TO_EN.get(t, t)
        if t:
            out.append(t)
    return out

# Nov 17, 2026: verse-range matching. A ref parses to book +
# chapter + verse interval: "ISA 55:6" -> 6-6, "ISA 55:1-12"
# -> 1-12, "PSA 23" -> the whole chapter. Two refs match when
# book and chapter agree and the intervals overlap, so a hymn
# carrying a range matches a pack verse inside it and a pack
# range matches a hymn verse inside it. The old string checks
# (equality, chapter prefix) are subsumed by overlap and kept
# only as a fallback for refs that do not parse, so the fix
# only ADDS matches and never removes one a pack gets today.
# No multi-chapter ranges exist in the index, so a same-chapter
# fix covers everything on file.
_REF_RE = re.compile(r"^([1-3]?[A-Za-z]+)\s+(\d+)(?::(\d+)(?:-(\d+))?)?$")

# Dec 12, 2026 audit: book-code variants exist on both sides.
# The index carries e.g. JAM, PHI, SNG, MAR, JDE, EZK refs while
# Flockpath pack refs use JAS, PHP, SON, MRK, JUD, EZE (and JOE
# for Joel). Plain book equality silently missed those hymns.
# Canonicalize aliases on parse, on both sides, so the fix only
# ADDS matches.
_BOOK_ALIASES = {
    "JAM": "JAS", "EZK": "EZE", "MAR": "MRK", "PHI": "PHP",
    "SNG": "SON", "JDE": "JUD", "JOL": "JOE",
}

def _parse_ref(ref):
    m = _REF_RE.match(str(ref or "").strip())
    if not m:
        return None
    book = _BOOK_ALIASES.get(m.group(1).upper(), m.group(1).upper())
    chapter = int(m.group(2))
    if m.group(3) is None:
        return (book, chapter, None, None)
    lo = int(m.group(3))
    hi = int(m.group(4)) if m.group(4) else lo
    return (book, chapter, lo, hi)

def _has_tune(h):
    # Dec 12, 2026: tune-bearing means a named tune ships with
    # the hymn. Words-only entries carry tune: null by design.
    return bool(str(h.get("tune") or "").strip())

def _refs_overlap(a, b):
    if a is None or b is None:
        return False
    if a[0] != b[0] or a[1] != b[1]:
        return False
    # A whole-chapter ref (None interval) overlaps any verse
    # in the chapter.
    if a[2] is None or b[2] is None:
        return True
    return a[2] <= b[3] and b[2] <= a[3]

def match(refs, topics, lang="en"):
    hymns = _load(lang)
    theme_table = TOPIC_HYMNS_ES if lang == "es" else TOPIC_HYMNS
    scored = []
    # v40, Nov 7, 2026: topic comparison is case-insensitive. The
    # pack topics arrive as the pastor typed them ("Forgiveness"),
    # while the hymn index carries lowercase tags ("forgiveness").
    # A case-sensitive comparison never matched, so match() returned
    # nothing and the caller fell back to related(), where A Mighty
    # Fortress won a Forgiveness pack on a book match plus an
    # alphabetical tie-break. Lowercasing both sides fixes it:
    # "Forgiveness" now matches "forgiveness" and Rock of Ages
    # (topic forgiveness) is the top match, as it should be.
    topics_l = normalize_topics(topics, lang)
    # Nov 9, 2026, v48: first-topic tie-break. The first topic in
    # the pack's list is the sermon topic (the pack's main theme);
    # later topics come from individual verses and can pull the
    # wrong way. A cross pack whose Thursday verse is Genesis
    # 2:15-17 carries both "cross" and "creation" as topics, so
    # a creation hymn and a cross hymn tie at +5, and the old
    # alphabetical tie-break picked "All Things Bright and
    # Beautiful" (A) over the cross hymns. Now a tie is broken
    # by whether the hymn matches the FIRST topic, so the sermon
    # topic wins over a verse topic. The score itself is
    # unchanged; only the tie-break changes.
    first_topic = topics_l[0] if topics_l else None
    for h in hymns:
        score = 0
        reasons = []
        first_match = False
        primary_match = False
        # Scripture match: exact ref, book-chapter prefix, or
        # verse-interval overlap (Nov 17, 2026 range fix).
        # Nov 11, 2026, v53: two Spanish hymns carry no
        # scriptureRefs at all, so .get() with a default,
        # never a bare key, or the matcher crashes on them.
        for r in refs:
            pr = _parse_ref(r)
            for hr in h.get("scriptureRefs") or []:
                if r == hr or r.startswith(hr + ":") or _refs_overlap(pr, _parse_ref(hr)):
                    score += 10
                    reasons.append(f"scripture {hr}")
        h_topics_l = [str(t).lower() for t in h["topics"]]
        for t in topics_l:
            if t in h_topics_l:
                score += 5
                reasons.append(f"topic {t}")
                if t == first_topic:
                    first_match = True
                    # The hymn's own first tag is its primary theme.
                    # Prefer a hymn whose primary theme IS the pack's
                    # topic ("The Old Rugged Cross" for "cross") over
                    # one that only carries it as a later tag
                    # ("O Love That Wilt Not Let Me Go" lists cross
                    # last, after love, assurance, trust, suffering).
                    if h_topics_l and h_topics_l[0] == first_topic:
                        primary_match = True
            elif theme_table.get(t) == h["id"]:
                score += 5
                reasons.append(f"theme {t}")
                if t == first_topic:
                    first_match = True
        if score > 0:
            scored.append((score, first_match, primary_match, h, reasons))
    scored.sort(key=lambda x: (-x[0], not x[1], not x[2], not _has_tune(x[3]), x[3]["title"]))
    return [(score, h, reasons) for score, _fm, _pm, h, reasons in scored]

_WORD_STOP = set("a an the and or of to in on for with by is are was were be been it its this that from as at my thy thou thee ye you he she we they".split(" "))

def _words(s):
    return [w for w in "".join(c if c.isalnum() else " " for c in str(s or "").lower()).split() if w and w not in _WORD_STOP]

def related(refs, topics, lang="en"):
    # Nov 5, 2026, round-5 fallback: looser relatedness for
    # the no-exact-match case. Same topic overlap as match,
    # plus a shared book with a pack verse, plus pack-topic
    # words in the hymn title or first line. Only scores
    # above 0 come back; the caller flags them related and
    # never auto-picks one.
    hymns = _load(lang)
    theme_table = TOPIC_HYMNS_ES if lang == "es" else TOPIC_HYMNS
    books = {_BOOK_ALIASES.get(r.split(" ")[0].upper(), r.split(" ")[0].upper()) for r in refs if r}
    scored = []
    # v40, Nov 7, 2026: same case-insensitive topic comparison as
    # match(), and the same theme table, so the related fallback does
    # not reintroduce the mismatch the tag fix removes.
    topics_l = normalize_topics(topics, lang)
    # Nov 9, 2026, v48: first-topic tie-break, same as match().
    # A related hymn matching the sermon topic outranks one
    # matching only a verse topic, so the pastor is offered the
    # right theme first.
    first_topic = topics_l[0] if topics_l else None
    for h in hymns:
        score = 0
        reasons = []
        first_match = False
        primary_match = False
        h_topics_l = [str(t).lower() for t in h["topics"]]
        for t in topics_l:
            if t in h_topics_l:
                score += 5
                reasons.append(f"topic {t}")
                if t == first_topic:
                    first_match = True
                    if h_topics_l and h_topics_l[0] == first_topic:
                        primary_match = True
            elif theme_table.get(t) == h["id"]:
                score += 5
                reasons.append(f"theme {t}")
                if t == first_topic:
                    first_match = True
        for hr in h.get("scriptureRefs") or []:
            if _BOOK_ALIASES.get(hr.split(" ")[0].upper(), hr.split(" ")[0].upper()) in books:
                score += 3
                reasons.append(f"book {hr.split(' ')[0].upper()}")
                break
        title_words = set(_words(h.get("title", "")) + _words(h.get("first_line", "")))
        for t in topics:
            if t.lower() in title_words:
                score += 2
                reasons.append(f"word {t}")
        if score > 0:
            scored.append((score, first_match, primary_match, h, reasons))
    scored.sort(key=lambda x: (-x[0], not x[1], not x[2], not _has_tune(x[3]), x[3]["title"]))
    return [(score, h, reasons) for score, _fm, _pm, h, reasons in scored[:5]]

def main():
    # Nov 11, 2026, v53: --lang es matches against the
    # Spanish index (hymns-es.json, 15 verified PD hymns).
    # The flag may come before or after --json.
    args = []
    lang = "en"
    i = 0
    raw = sys.argv[1:]
    while i < len(raw):
        if raw[i] == "--lang" and i + 1 < len(raw):
            lang = raw[i + 1].strip().lower()
            i += 2
        else:
            args.append(raw[i])
            i += 1
    if lang not in ("en", "es"):
        print(f"unknown language: {lang}", file=sys.stderr)
        return 2
    if len(args) not in (2, 3):
        print("usage: match_hymn.py <refs_csv> <topics_csv> [--json] [--lang en|es]", file=sys.stderr)
        return 2
    refs = args[0].split(",")
    topics = args[1].split(",")
    scored = match(refs, topics, lang)
    if len(args) == 3 and args[2] == "--json":
        # Nov 1, 2026, pastor swap step: machine-readable top 3,
        # so the pipeline can store candidates in the draft and
        # the review page can offer them as a choice, not a fix.
        # Nov 5, 2026, round-5: when nothing scores, the top 5
        # related hymns come back flagged related, so the
        # review page can offer them without auto-picking one.
        if scored:
            print(json.dumps([{"id": h["id"], "title": h["title"],
                               "tune": h["tune"], "score": score,
                               "reasons": sorted(set(reasons))}
                              for score, h, reasons in scored[:3]], indent=1))
        else:
            rel = related(refs, topics, lang)
            print(json.dumps([{"id": h["id"], "title": h["title"],
                               "tune": h["tune"], "score": score,
                               "related": True,
                               "reasons": sorted(set(reasons))}
                              for score, h, reasons in rel], indent=1))
        return 0
    if not scored:
        rel = related(refs, topics, lang)
        if not rel:
            print("No hymn match. No song section.")
            return 0
        for i, (score, h, reasons) in enumerate(rel, 1):
            print(f"{i}. {h['title']} - {h['tune']} - related score {score} - {', '.join(sorted(set(reasons)))}")
        print("Related only, no auto-pick.")
        return 0
    for i, (score, h, reasons) in enumerate(scored[:3], 1):
        print(f"{i}. {h['title']} - {h['tune']} - score {score} - {', '.join(sorted(set(reasons)))}")
    print(f"Auto-pick: {scored[0][1]['id']}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
