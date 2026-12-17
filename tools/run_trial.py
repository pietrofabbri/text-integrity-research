#!/usr/bin/env python3
"""Run the capabilities on owner-supplied text pairs, blind, and print the outcomes.

The texts are never copied into the repository. Input is one or more files in
the format the owner sends (see docs/00-project/HANDOFF.md §4):

    Testi originali
    S01 — Italiano
    Plaintext
    (text)
    S02 — Inglese
    Markdown
    (text)
    ...
    Testi modificati
    S01 — Italiano
    ...

Lines starting with `=====` separate files and are ignored. A text may also be
wrapped in a fenced block (```text / ````markdown).

Usage:
    python3 tools/run_trial.py --code ROOT FILE [FILE ...] [--json OUT]

ROOT is the repository checkout whose `src/` is used: a frozen commit checked
out with `git worktree add --detach DIR SHA` for a held-out run, or `.`.
Prints, per case, the outcome of every capability present in ROOT, the
SHA-256 of both texts and a word-level (or character-level, for Japanese and
Chinese) list of differences, for reconciliation with the owner's list.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import importlib
import json
import re
import sys
from pathlib import Path
from typing import Any

LANGUAGES = {
    "italiano": "it", "inglese": "en", "francese": "fr", "tedesco": "de", "spagnolo": "es",
    "portoghese": "pt", "olandese": "nl", "polacco": "pl", "russo": "ru", "turco": "tr",
    "indonesiano": "id", "giapponese": "ja", "cinese": "zh",
}
HEADER = re.compile(r"^(?P<case>[A-Z]+\d+) — (?P<language>\w+)\n(?P<format>Plaintext|Markdown)\n", re.MULTILINE)
FENCE = re.compile(r"^(`{3,})\w*\n(?P<body>.*)\n\1\s*$", re.DOTALL)


def parse_half(text: str) -> dict[str, tuple[str, str, str]]:
    """Return {case: (language code, format, text)} for one half (originals or edited)."""
    text = "\n".join(line for line in text.splitlines() if not line.startswith("====="))
    matches = list(HEADER.finditer(text))
    cases = {}
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
        body = text[match.end():end].strip("\n")
        fenced = FENCE.match(body.strip())
        if fenced:
            body = fenced.group("body")
        language = LANGUAGES[match["language"].lower()]
        cases[match["case"]] = (language, "markdown" if match["format"] == "Markdown" else "plaintext", body.strip())
    return cases


def parse(text: str) -> tuple[dict[str, tuple[str, str, str]], dict[str, tuple[str, str, str]]]:
    """Sort the lines into originals and edited texts, whatever the number of batches.

    `Testi originali` and `===== FILE: originali…` open originals; `Testi modificati`
    and `===== FILE: modificati…` open edited texts; `Registro delle differenze`,
    `===== FILE: differenze…`, a check table (`| Caso |`) and `===== FINE LOTTO…`
    open a part that is ignored, so the owner's lists never reach the run.
    """
    parts: dict[str, list[str]] = {"original": [], "edited": [], "ignored": []}
    mode = "ignored"
    for line in text.splitlines():
        stripped = line.strip()
        lower = stripped.lower()
        if lower == "testi originali" or lower.startswith("===== file: originali"):
            mode = "original"
            continue
        if lower == "testi modificati" or lower.startswith("===== file: modificati"):
            mode = "edited"
            continue
        if lower == "registro delle differenze" or lower.startswith(("===== file: differenze", "===== fine", "| caso |")):
            mode = "ignored"
            continue
        parts[mode].append(line)
    if not parts["edited"]:
        raise ValueError("no edited texts found (line 'Testi modificati')")
    return parse_half("\n".join(parts["original"])), parse_half("\n".join(parts["edited"]))


def differences(original: str, edited: str, language: str) -> list[str]:
    if language in {"ja", "zh"}:
        a, b, join = list(original), list(edited), ""
    else:
        a, b, join = original.split(), edited.split(), " "
    matcher = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return [f"{join.join(a[i:j])} => {join.join(b[k:l])}" for op, i, j, k, l in matcher.get_opcodes() if op != "equal"]


def run_case(modules: dict[str, Any], language: str, fmt: str, original: str, edited: str) -> dict[str, Any]:
    out: dict[str, Any] = {
        "language": language, "format": fmt,
        "sha256_original": hashlib.sha256(original.encode("utf-8")).hexdigest(),
        "sha256_edited": hashlib.sha256(edited.encode("utf-8")).hexdigest(),
        "chars": [len(original), len(edited)],
    }
    numeric = modules["validate_numeric"].validate(original, edited, language=language, constraint_type="HARD")
    comparison = numeric.get("comparison", {})
    out["numeric"] = {
        "version": numeric["capability_version"], "outcome": numeric["outcome"],
        "changed": comparison.get("changed"), "removed": comparison.get("removed"), "added": comparison.get("added"),
        "dates_changed": comparison.get("dates", {}).get("changed"), "qualifier_changed": comparison.get("qualifier_changed"),
        "times_changed": comparison.get("times", {}).get("changed"), "codes_changed": comparison.get("codes", {}).get("changed"),
        "relies_on_language_convention": numeric.get("relies_on_language_convention"), "order_preserved": numeric.get("order_preserved"),
    }
    structure = modules["validate_structural"].validate(original, edited, language=language, constraint_type="HARD", input_format=fmt)
    out["structure"] = {"version": structure["capability_version"], "outcome": structure["outcome"], "differences": structure.get("differences")}
    if "validate_polarity" in modules:
        polarity = modules["validate_polarity"].validate(original, edited, language=language, constraint_type="HARD")
        changes = polarity.get("changes", {})
        out["polarity"] = {"version": polarity["capability_version"], "outcome": polarity["outcome"], "changes": {k: len(v) for k, v in changes.items()}}
    out["differences"] = differences(original, edited, language)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--code", required=True, type=Path, help="repository checkout whose src/ is used")
    parser.add_argument("--json", type=Path, help="also write the results to this file")
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    sys.path.insert(0, str(args.code.resolve() / "src"))
    modules = {}
    for name in ("validate_numeric", "validate_structural", "validate_polarity"):
        try:
            modules[name] = importlib.import_module(f"text_integrity.{name}")
        except ModuleNotFoundError:
            pass
    raw = b"".join(path.read_bytes() for path in args.files)
    print(f"input sha256 {hashlib.sha256(raw).hexdigest()}")
    originals, edited = parse(raw.decode("utf-8"))
    results: dict[str, Any] = {}
    for case in sorted(set(originals) | set(edited)):
        if case not in originals or case not in edited:
            results[case] = {"missing": "original" if case not in originals else "edited"}
            print(f"\n### {case}: MISSING {results[case]['missing']}")
            continue
        language, fmt, original = originals[case]
        result = run_case(modules, language, fmt, original, edited[case][2])
        results[case] = result
        line = f"\n### {case} {language} {fmt} numeric={result['numeric']['outcome']} structure={result['structure']['outcome']}"
        if "polarity" in result:
            line += f" polarity={result['polarity']['outcome']}"
        print(line)
        print(f"  sha256 {result['sha256_original'][:12]} / {result['sha256_edited'][:12]}  chars {result['chars']}")
        for key in ("changed", "removed", "added", "dates_changed", "times_changed", "codes_changed", "qualifier_changed"):
            if result["numeric"].get(key):
                print(f"  {key}: {result['numeric'][key]}")
        if result["structure"]["differences"]:
            print(f"  structure: {result['structure']['differences']}")
        if "polarity" in result and any(result["polarity"]["changes"].values()):
            print(f"  polarity: {result['polarity']['changes']}")
        print("  diff: " + " | ".join(result["differences"]))
    if args.json:
        args.json.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
