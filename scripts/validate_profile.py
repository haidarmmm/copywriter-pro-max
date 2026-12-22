#!/usr/bin/env python3
"""Validate portable profile structure offline; never execute profile contents."""
import json
from pathlib import Path
import sys

FIELDS = {"name", "language", "register", "purpose", "status", "confidence", "sample_count",
          "preferences", "observations", "user_confirmed"}
PREFS = {"tone", "vocabulary", "sentence_rhythm", "paragraph_style", "punctuation",
         "preferred_expressions", "avoid_expressions", "other"}


def text(value):
    return isinstance(value, str) and 0 < len(value.strip()) <= 500


def text_list(value):
    return isinstance(value, list) and len(value) <= 100 and all(text(v) for v in value)


def validate(data):
    if not isinstance(data, dict) or set(data) != {"schema_version", "profiles"}:
        raise ValueError("Unexpected root fields.")
    if type(data["schema_version"]) is not int or data["schema_version"] != 1:
        raise ValueError("Unsupported profile schema version.")
    profiles = data["profiles"]
    if not isinstance(profiles, list) or not 1 <= len(profiles) <= 50:
        raise ValueError("Expected 1–50 profiles.")
    for i, p in enumerate(profiles):
        if not isinstance(p, dict) or set(p) != FIELDS:
            raise ValueError(f"Profile {i+1}: unexpected or missing fields.")
        if not all(text(p[k]) for k in ("name", "language", "register", "purpose")):
            raise ValueError(f"Profile {i+1}: invalid text fields.")
        if p["status"] not in ("provisional", "approved") or p["confidence"] not in ("low", "medium", "high"):
            raise ValueError(f"Profile {i+1}: invalid status/confidence.")
        if type(p["sample_count"]) is not int or p["sample_count"] < 0 or type(p["user_confirmed"]) is not bool:
            raise ValueError(f"Profile {i+1}: invalid sample count or confirmation.")
        if (p["status"] == "approved") != p["user_confirmed"]:
            raise ValueError(f"Profile {i+1}: approval and confirmation must agree.")
        if not isinstance(p["preferences"], dict) or set(p["preferences"]) != PREFS:
            raise ValueError(f"Profile {i+1}: unexpected preference fields.")
        if not all(text_list(v) for v in p["preferences"].values()) or not text_list(p["observations"]):
            raise ValueError(f"Profile {i+1}: invalid preference or observation values.")
    return len(profiles)


def main():
    if len(sys.argv) != 2:
        print("Usage: validate_profile.py profile.json", file=sys.stderr)
        return 2
    try:
        with Path(sys.argv[1]).open("rb") as f:
            raw = f.read(1_000_001)
        if len(raw) > 1_000_000:
            raise ValueError("Profile too large.")
        count = validate(json.loads(raw))
        print(f"Valid schema: {count} profile(s). Review preferences and obtain approval separately.")
        return 0
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        print(f"Profile could not be read: {type(exc).__name__}", file=sys.stderr)
        return 1
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
