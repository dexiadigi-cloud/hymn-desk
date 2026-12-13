"""Tests for match_hymn.py — Nov 17, 2026, verse-range fix.

No test framework needed: plain asserts, run with
    python3 scripts/test_match_hymn.py
Exit 0 when every case passes, 1 otherwise. Each case prints
PASS/FAIL so a failure names the case, not just a traceback.

Cases:
  - parser: single verse, range, whole chapter, numbered book,
    unparseable ref.
  - overlap: hymn range vs pack verse, pack range vs hymn verse,
    chapter prefix (both directions), exact equality, and the
    negatives (non-overlapping range, different chapter).
  - match(): the live proof cases from the Nov 16 findings note
    (ISA 55:6 must now top-match the Isaiah 55 hymn; 1CO 13:4
    must scripture-match Love and Charity; pack ROM 5:6-8 must
    scripture-match a ROM 5:8 hymn), plus the regression cases
    (PSA 23:1 still matches PSA 23 hymns; exact ROM 5:8 still
    matches) and negatives (ISA 55:20 and ISA 56:1 must NOT
    scripture-match the Isaiah 55 hymn).
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import match_hymn

PASS = 0
FAIL = 0

def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"PASS {name}")
    else:
        FAIL += 1
        print(f"FAIL {name} {detail}")

def _by_id(results, hymn_id):
    for score, h, reasons in results:
        if h["id"] == hymn_id:
            return score, reasons
    return None, None

# --- parser ---
check("parse single verse",
      match_hymn._parse_ref("ISA 55:6") == ("ISA", 55, 6, 6))
check("parse range",
      match_hymn._parse_ref("ISA 55:1-12") == ("ISA", 55, 1, 12))
check("parse whole chapter",
      match_hymn._parse_ref("PSA 23") == ("PSA", 23, None, None))
check("parse numbered book",
      match_hymn._parse_ref("1CO 13:2-7") == ("1CO", 13, 2, 7))
check("parse unparseable",
      match_hymn._parse_ref("not a ref") is None)
check("parse empty",
      match_hymn._parse_ref("") is None)

# --- overlap ---
P = match_hymn._parse_ref
O = match_hymn._refs_overlap
check("overlap hymn range vs pack verse",
      O(P("ISA 55:6"), P("ISA 55:1-12")))
check("overlap pack range vs hymn verse",
      O(P("ROM 5:6-8"), P("ROM 5:8")))
check("overlap chapter prefix pack verse",
      O(P("PSA 23:1"), P("PSA 23")))
check("overlap chapter prefix pack chapter",
      O(P("PSA 23"), P("PSA 23:1")))
check("overlap exact equality",
      O(P("ROM 5:8"), P("ROM 5:8")))
check("no overlap non-overlapping range",
      not O(P("ISA 55:6"), P("ISA 55:13-20")))
check("no overlap different chapter",
      not O(P("ISA 55:6"), P("ISA 56:1")))
check("no overlap different book",
      not O(P("ISA 55:6"), P("PSA 55:6")))
check("no overlap unparseable",
      not O(P("ISA 55:6"), P("garbage")))

# --- match() against the live index ---
ISA55 = "ho-every-one-that-thirsts-draw-nigh"
LOVE = "love-and-charity"
JUST = "just-as-i-am-without-one-plea"

res = match_hymn.match(["ISA 55:6"], ["invitation"])
check("ISA 55:6 tops with Isaiah 55 hymn",
      res and res[0][1]["id"] == ISA55,
      f"top was {res[0][1]['id'] if res else None}")
score, reasons = _by_id(res, ISA55)
check("ISA 55:6 scores 15 (scripture + topic)",
      score == 15 and "scripture ISA 55:1-12" in (reasons or []),
      f"score={score} reasons={reasons}")

res = match_hymn.match(["1CO 13:4"], ["love"])
score, reasons = _by_id(res, LOVE)
check("1CO 13:4 scripture-matches Love and Charity",
      score is not None and score >= 15 and "scripture 1CO 13:2-7" in (reasons or []),
      f"score={score} reasons={reasons}")

res = match_hymn.match(["ROM 5:6-8"], ["grace"])
score, reasons = _by_id(res, JUST)
check("pack ROM 5:6-8 scripture-matches Just As I Am",
      score is not None and score >= 15 and "scripture ROM 5:8" in (reasons or []),
      f"score={score} reasons={reasons}")

res = match_hymn.match(["PSA 23:1"], ["shepherd"])
score, reasons = _by_id(res, "psalm-23-god-our-shepherd-cm")
check("regression PSA 23:1 still matches PSA 23 hymns",
      score == 15 and "scripture PSA 23" in (reasons or []),
      f"score={score} reasons={reasons}")

res = match_hymn.match(["ROM 5:8"], ["grace"])
score, reasons = _by_id(res, JUST)
check("regression exact ROM 5:8 still matches",
      score == 15 and "scripture ROM 5:8" in (reasons or []),
      f"score={score} reasons={reasons}")

res = match_hymn.match(["ISA 55:20"], ["invitation"])
score, reasons = _by_id(res, ISA55)
check("negative ISA 55:20 does not scripture-match Isaiah 55 hymn",
      score is None or not any(str(r).startswith("scripture") for r in (reasons or [])),
      f"score={score} reasons={reasons}")

res = match_hymn.match(["ISA 56:1"], ["invitation"])
score, reasons = _by_id(res, ISA55)
check("negative ISA 56:1 does not scripture-match Isaiah 55 hymn",
      score is None or not any(str(r).startswith("scripture") for r in (reasons or [])),
      f"score={score} reasons={reasons}")

# --- CLI smoke: the JSON path Flockpath calls ---
out = subprocess.run(
    [sys.executable, str(Path(__file__).resolve().parent / "match_hymn.py"),
     "ISA 55:6", "invitation", "--json"],
    capture_output=True, text=True, timeout=60)
import json as _json
top = _json.loads(out.stdout)
check("CLI ISA 55:6 tops with Isaiah 55 hymn",
      top and top[0]["id"] == ISA55 and top[0]["score"] == 15,
      f"top={top[0] if top else None}")

# --- Dec 12, 2026 audit: book-code aliases ---
check("alias JAM parses as JAS", P("JAM 1:2") == ("JAS", 1, 2, 2))
check("alias PHI parses as PHP", P("PHI 4:13") == ("PHP", 4, 13, 13))
check("alias overlap JAS pack vs JAM hymn",
      O(P("JAS 1:2"), P("JAM 1:2-4")))
check("alias overlap SON pack vs SNG hymn",
      O(P("SON 2:16"), P("SNG 2:16")))

# --- Dec 12, 2026: tune-bearing tie-break (Jeremiah) ---
# Synthetic index via monkeypatched _load, so the tie is exact
# and the alphabetical order favors the words-only hymn: only
# the tune preference can put the tune-bearing hymn first.
def _synthetic(words_topics, tune_topics):
    return [
        {"id": "words-only", "title": "Aardvark Hymn",
         "first_line": "Aardvark hymn first line", "tune": None,
         "topics": words_topics, "scriptureRefs": []},
        {"id": "tune-bearing", "title": "Zebra Hymn",
         "first_line": "Zebra hymn first line", "tune": "NEW BRITAIN",
         "topics": tune_topics, "scriptureRefs": []},
    ]

_real_load = match_hymn._load
try:
    match_hymn._load = lambda lang: _synthetic(["grace"], ["grace"])
    res = match_hymn.match([], ["grace"])
    check("tie: tune-bearing beats words-only at equal score",
          len(res) == 2 and res[0][0] == res[1][0] == 5
          and res[0][1]["id"] == "tune-bearing",
          f"order={[(s, h['id']) for s, h, _ in res]}")
    rel = match_hymn.related([], ["grace"])
    check("tie: related() also prefers tune-bearing at equal score",
          len(rel) == 2 and rel[0][0] == rel[1][0]
          and rel[0][1]["id"] == "tune-bearing",
          f"order={[(s, h['id']) for s, h, _ in rel]}")

    match_hymn._load = lambda lang: _synthetic(["grace", "faith"], ["grace"])
    res = match_hymn.match([], ["grace", "faith"])
    check("score first: higher-scoring words-only beats tune-bearing",
          len(res) == 2 and res[0][1]["id"] == "words-only"
          and res[0][0] == 10 and res[1][0] == 5,
          f"order={[(s, h['id']) for s, h, _ in res]}")
finally:
    match_hymn._load = _real_load

print(f"\n{PASS} passed, {FAIL} failed")
sys.exit(1 if FAIL else 0)
