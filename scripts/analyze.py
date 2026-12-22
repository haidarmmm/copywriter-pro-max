#!/usr/bin/env python3
"""Deterministic, offline diagnostic metrics. No authorship or grammar verdict."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import statistics
import sys
import unicodedata

MAX_BYTES = 2_000_000
WORD = re.compile(r"[^\W\d_]+(?:['’\-][^\W\d_]+)*", re.UNICODE)
NUMBER = re.compile(r"(?<!\w)[+\-−]?\d+(?:[.,٫٬]\d+)*(?:\s?[%٪])?")
BOUNDARY = re.compile(r"(?<!\d)[.!?؟]+|[.!?؟]+(?!\d)|\n[ \t]*\n")
ARABIC = re.compile(r"[\u0600-\u06ff\u0750-\u077f\u08a0-\u08ff]")
PLACEHOLDER = re.compile(r"\b(?:TODO|TBD|INSERT HERE)\b|\[(?:insert|placeholder|your name)[^\]\n]*\]", re.I)


def words(text):
    # Strip combining marks for counts only; never alter original input.
    normalized = unicodedata.normalize("NFC", text)
    normalized = "".join(c for c in normalized if not unicodedata.combining(c))
    return [w.casefold() for w in WORD.findall(normalized)]


def syllables(word):
    # Rough English-only heuristic, not a pronunciation dictionary.
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    count = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ye")) and count > 1:
        count -= 1
    return max(1, count)


def numbers(text):
    def normalize(token):
        out = []
        for c in token:
            if c.isdecimal():
                out.append(str(unicodedata.decimal(c)))
            elif c == "٫":
                out.append(".")
            elif c == "٬":
                out.append(",")
            elif c == "٪":
                out.append("%")
            elif c == "−":
                out.append("-")
            elif not c.isspace():
                out.append(c)
        return "".join(out)
    return Counter(normalize(n) for n in NUMBER.findall(text))


def analyze(text, language):
    ws = words(text)
    chunks = [words(s) for s in BOUNDARY.split(text)]
    lengths = [len(s) for s in chunks if s]
    count = len(ws)
    mean = statistics.mean(lengths) if lengths else 0
    phrases = Counter(tuple(ws[i:i + 3]) for i in range(max(0, count - 2)))
    repeated = [{"word_count": 3, "occurrences": n}
                for _, n in phrases.most_common(10) if n >= 3]
    flags = []
    if repeated:
        flags.append("Repeated three-word sequences: inspect context; repetition may be intentional.")
    if PLACEHOLDER.search(text):
        flags.append("Possible unfinished placeholder: verify context.")
    if any(unicodedata.category(c) == "Cc" and c not in "\n\r\t" for c in text):
        flags.append("Unexpected control characters: inspect; preserve intentional Unicode.")
    if max(lengths, default=0) > 45:
        flags.append("Long sentence-like segment: check readability; may be intentional.")
    readability = None
    if (language == "en" and count >= 50 and lengths
            and all(re.fullmatch(r"[a-z'’\-]+", w) for w in ws)
            and not ARABIC.search(text)):
        score = 206.835 - 1.015 * mean - 84.6 * sum(syllables(w) for w in ws) / count
        readability = round(score, 1)
    return {
        "word_count": count,
        "sentence_like_segments": len(lengths),
        "paragraph_count": sum(bool(s.strip()) for s in re.split(r"\n\s*\n", text)),
        "mean_words_per_segment": round(mean, 2),
        "segment_length_sd": round(statistics.pstdev(lengths), 2) if lengths else 0,
        "unique_word_ratio": round(len(set(ws)) / count, 3) if count else None,
        "punctuation_counts": {c: text.count(c) for c in ",،;؛:!?؟—–()"},
        "repeated_trigram_counts": repeated,
        "english_reading_ease_approx": readability,
        "flags": flags,
    }


def compare_style(base, draft):
    if min(base["word_count"], draft["word_count"]) < 100:
        return {"comparable": False, "note": "Short sample; avoid quantitative voice conclusions."}
    keys = ("mean_words_per_segment", "segment_length_sd", "unique_word_ratio")
    return {
        "comparable": True,
        "note": "Descriptive differences only; verify similar genre, language and length. Not a style-match score.",
        "draft_minus_baseline": {k: round(draft[k] - base[k], 3) for k in keys
                                  if draft[k] is not None and base[k] is not None},
    }


def compare_numbers(source, draft):
    before, after = numbers(source), numbers(draft)
    return {"removed_numeric_tokens": dict(before - after),
            "added_numeric_tokens": dict(after - before),
            "note": "Review manually: format changes, legitimate additions and dates can produce differences. No semantic verification."}


def read_text(path):
    if path:
        with Path(path).open("rb") as handle:
            raw = handle.read(MAX_BYTES + 1)
    else:
        raw = sys.stdin.buffer.read(MAX_BYTES + 1)
    if len(raw) > MAX_BYTES:
        raise ValueError("Input exceeds 2 MB; divide it into meaningful sections.")
    return raw.decode("utf-8-sig")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", help="UTF-8 draft file; defaults to stdin")
    parser.add_argument("--language", default="other", help="en, ar, or another language code")
    parser.add_argument("--baseline", help="Optional authorized comparable writing sample")
    parser.add_argument("--source", help="Optional original text for numeric-token comparison")
    args = parser.parse_args()
    try:
        draft = read_text(args.input)
        lang = args.language.lower().replace("_", "-").split("-")[0]
        result = {"language": lang, "metrics": analyze(draft, lang),
                  "limitations": "Heuristic diagnostics only; no grammar, plagiarism, factual, or authorship certification."}
        if args.baseline:
            result["voice_comparison"] = compare_style(analyze(read_text(args.baseline), lang), result["metrics"])
        if args.source:
            result["numeric_comparison"] = compare_numbers(read_text(args.source), draft)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Analysis unavailable: {type(exc).__name__}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
