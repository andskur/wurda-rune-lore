#!/usr/bin/env python3
# SPDX-License-Identifier: MPL-2.0
"""Check new Wurda English translations locally against reference texts.

Reference files (for example Dickins 1915 or the old app JSON) are supplied
on the command line from outside this repository and are never committed.
Translations with status 'restricted_external_permission' are skipped.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import Iterable

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "for", "from",
    "in", "is", "it", "its", "of", "on", "or", "that", "the", "to", "with",
}

OLD_APP_ORIGIN_MAP = {
    "Anglo-Saxon": "old-english",
    "Norwegian": "norwegian",
    "Icelandic": "icelandic",
    "Sweden": "swedish",
}

WORD_RE = re.compile(r"[a-z]+")


def tokenize(text: str) -> list[str]:
    return WORD_RE.findall(text.lower())


def content_tokens(tokens: Iterable[str]) -> set[str]:
    return {t for t in tokens if t not in STOPWORDS and len(t) > 1}


def jaccard(a: set[str], b: set[str]) -> float:
    if not a and not b:
        return 0.0
    union = a | b
    if not union:
        return 0.0
    return len(a & b) / len(union)


def longest_common_run(a: list[str], b: list[str]) -> int:
    if not a or not b:
        return 0
    # Index b positions for fast run measurement
    pos: dict[str, list[int]] = {}
    for j, tok in enumerate(b):
        pos.setdefault(tok, []).append(j)
    best = 0
    for i, tok in enumerate(a):
        for j in pos.get(tok, ()):
            k = 0
            while i + k < len(a) and j + k < len(b) and a[i + k] == b[j + k]:
                k += 1
            if k > best:
                best = k
    return best


def max_run_in_corpus(tokens: list[str], corpus_tokens: list[str]) -> int:
    if not tokens or not corpus_tokens:
        return 0
    return longest_common_run(tokens, corpus_tokens)


def best_window_jaccard(tokens: list[str], corpus_tokens: list[str]) -> float:
    """Compare stanza content tokens against sliding windows of similar length."""
    target = content_tokens(tokens)
    if not target or not corpus_tokens:
        return 0.0
    win = max(len(tokens) + 6, 12)
    step = max(win // 3, 4)
    best = 0.0
    for start in range(0, max(1, len(corpus_tokens) - win + 1), step):
        cand = content_tokens(corpus_tokens[start : start + win])
        score = jaccard(target, cand)
        if score > best:
            best = score
    return best


def load_wurda_stanzas(repo_root: pathlib.Path) -> list[dict]:
    items: list[dict] = []
    for path in sorted((repo_root / "poems").glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        pid = data["id"]
        for st in data["stanzas"]:
            tr = st.get("translations", {}).get("en", {})
            if tr.get("status") == "restricted_external_permission":
                continue
            text = tr.get("text")
            if not text:
                continue
            items.append({"poem_id": pid, "stanza_id": st["id"], "text": text})
    return items


def load_old_app_map(path: pathlib.Path) -> dict[str, str]:
    raw = json.loads(path.read_text(encoding="utf-8"))
    out: dict[str, str] = {}
    for poem in raw:
        pid = OLD_APP_ORIGIN_MAP.get(poem.get("origin", ""))
        if not pid or pid == "swedish":
            continue
        for st in poem.get("strophes", []):
            idx = st.get("index")
            en = (st.get("translation") or {}).get("english")
            if idx and en:
                out[f"{pid}.{idx}"] = en
    return out


def extract_dickins_sections(text: str) -> dict[str, list[str]]:
    """Slice approximate translation windows from OCR text of Dickins 1915."""
    upper = text.upper()
    oe_start = upper.find("ANGLO-SAXON")
    no_start = upper.find("THE  NORWEGIAN", 50000)
    if no_start == -1:
        no_start = upper.find("NORWEGIAN", 50000)
    is_start = upper.find("ICELANDIC", 75000)
    hero_start = upper.find("THE   HEROIC", 85000)
    if hero_start == -1:
        hero_start = upper.find("HEROIC", 85000)

    def tok_slice(a: int, b: int) -> list[str]:
        if a == -1 or b == -1 or b <= a:
            return []
        return tokenize(text[a:b])

    return {
        "old-english": tok_slice(oe_start if oe_start != -1 else 0, no_start if no_start != -1 else len(text)),
        "norwegian": tok_slice(no_start, is_start if is_start != -1 else len(text)),
        "icelandic": tok_slice(is_start, hero_start if hero_start != -1 else len(text)),
    }


def check_items(
    items: list[dict],
    old_app_map: dict[str, str] | None = None,
    dickins_sections: dict[str, list[str]] | None = None,
    jaccard_threshold: float = 0.65,
    max_ngram: int = 5,
    min_content_words: int = 5,
) -> tuple[list[dict], list[dict]]:
    """Return (flagged, trivial_short) records."""
    flagged: list[dict] = []
    trivial: list[dict] = []
    for item in items:
        sid = item["stanza_id"]
        pid = item["poem_id"]
        toks = tokenize(item["text"])
        ctoks = content_tokens(toks)
        is_short = len(ctoks) < min_content_words

        rec = {
            "stanza_id": sid,
            "content_words": len(ctoks),
            "old_app_jaccard": None,
            "old_app_ngram": None,
            "dickins_jaccard": None,
            "dickins_ngram": None,
        }
        hit = False

        if old_app_map and sid in old_app_map:
            ref_toks = tokenize(old_app_map[sid])
            j = jaccard(ctoks, content_tokens(ref_toks))
            ng = longest_common_run(toks, ref_toks)
            rec["old_app_jaccard"] = round(j, 3)
            rec["old_app_ngram"] = ng
            if j >= jaccard_threshold or ng >= max_ngram:
                hit = True

        if dickins_sections and pid in dickins_sections and dickins_sections[pid]:
            corpus = dickins_sections[pid]
            j = best_window_jaccard(toks, corpus)
            ng = max_run_in_corpus(toks, corpus)
            rec["dickins_jaccard"] = round(j, 3)
            rec["dickins_ngram"] = ng
            if j >= jaccard_threshold or ng >= max_ngram:
                hit = True

        if hit:
            if is_short:
                trivial.append(rec)
            else:
                flagged.append(rec)
    return flagged, trivial


def main() -> int:
    parser = argparse.ArgumentParser(description="Check similarity of Wurda translations against local reference texts.")
    parser.add_argument("--old-app-json", type=pathlib.Path, default=None, help="Path to local Runatal RunePoems.json")
    parser.add_argument("--dickins-txt", type=pathlib.Path, default=None, help="Path to local Dickins 1915 plain text")
    parser.add_argument("--jaccard-threshold", type=float, default=0.65)
    parser.add_argument("--max-ngram", type=int, default=5)
    parser.add_argument("--min-content-words", type=int, default=5)
    args = parser.parse_args()

    if not args.old_app_json and not args.dickins_txt:
        print("Provide at least one of --old-app-json or --dickins-txt.", file=sys.stderr)
        return 2

    items = load_wurda_stanzas(ROOT)
    old_map = load_old_app_map(args.old_app_json) if args.old_app_json else None
    dickins = extract_dickins_sections(args.dickins_txt.read_text(encoding="utf-8", errors="ignore")) if args.dickins_txt else None

    flagged, trivial = check_items(
        items,
        old_app_map=old_map,
        dickins_sections=dickins,
        jaccard_threshold=args.jaccard_threshold,
        max_ngram=args.max_ngram,
        min_content_words=args.min_content_words,
    )

    print(f"Checked {len(items)} non-restricted stanza translations.")
    if trivial:
        print(f"Trivial short-line overlaps (<= {args.min_content_words - 1} content words): {len(trivial)}")
        for r in trivial:
            print(f"  SHORT {r['stanza_id']} (cw={r['content_words']}): old={r['old_app_jaccard']}/{r['old_app_ngram']} dickins={r['dickins_jaccard']}/{r['dickins_ngram']}")
    if flagged:
        print(f"FLAGGED substantive overlaps: {len(flagged)}", file=sys.stderr)
        for r in flagged:
            print(f"  FLAG {r['stanza_id']} (cw={r['content_words']}): old={r['old_app_jaccard']}/{r['old_app_ngram']} dickins={r['dickins_jaccard']}/{r['dickins_ngram']}", file=sys.stderr)
        return 1
    print("No substantive overlaps above threshold.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
