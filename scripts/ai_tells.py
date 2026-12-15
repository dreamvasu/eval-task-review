#!/usr/bin/env python3
"""Flag passages that carry common machine-writing signals. Does not decide.

This reports which signals fired and where, so a person can read those
passages and judge. It deliberately emits no score, no probability and no
verdict, because none of these signals is reliable on its own and a number
gets treated as truth however it is captioned.

Scans raw text. It does not normalise typography first -- normalising is
what destroys the signal being looked for.

Usage:
    python3 ai_tells.py FILE [FILE ...]
    python3 ai_tells.py --json FILE
    cat doc.md | python3 ai_tells.py -

Pure standard library.
"""

import argparse
import json
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------- signals

# Layer 1 — typography. Highest yield, lowest visibility. A person typing
# produces ASCII; generated text carries the typographically correct form.
TYPOGRAPHY = {
    "em_dash":        ("—", "em dash (—) rather than a hyphen"),
    "en_dash_prose":  ("–", "en dash (–) in prose"),
    "curly_apost":    ("’", "curly apostrophe (’)"),
    "curly_quote_l":  ("“", "curly double quote (“)"),
    "curly_quote_r":  ("”", "curly double quote (”)"),
    "ellipsis_char":  ("…", "single-character ellipsis (…) rather than ..."),
    "nbsp":           (" ", "non-breaking space"),
}

# Layer 2 — register. Words that rarely survive a practitioner writing for
# colleagues. One is noise. Several on a page is worth reading.
REGISTER_WORDS = (
    "delve leverage robust seamless streamline pivotal crucial crucially "
    "notably furthermore moreover additionally comprehensive holistic "
    "landscape ecosystem utilize foster empower elevate underscore "
    "intricate nuanced realm testament myriad"
).split()

CONSTRUCTIONS = [
    ("not_x_but_y", re.compile(r"\bnot (?:just|only|merely)\b.{3,60}?\bbut\b", re.I | re.S),
     "\"not just X, but Y\" construction"),
    ("its_not_x",   re.compile(r"\bit(?:'|’)s not (?:about|just)\b.{3,60}?\bit(?:'|’)s\b", re.I | re.S),
     "\"it's not X, it's Y\" construction"),
]

# Layer 3 — structure.
HARD_WRAP_MIN_LINES = 3      # consecutive prose lines of similar length
HARD_WRAP_LEN_LO = 60
HARD_WRAP_LEN_HI = 90

RESTATING_OPENERS = re.compile(
    r"^\s*(in (summary|conclusion|short)|to (summarise|summarize|sum up)|"
    r"overall|ultimately|in essence)\b", re.I)

# Things that legitimately contain these signals and are not a finding.
FALSE_POSITIVE_CLASSES = [
    "Tool output, logs and generated reports — full of em dashes by design.",
    "Text copied from a published source, which is typeset.",
    "Translated text, and writing by non-native English speakers.",
    "Anything pasted out of a word processor, which auto-substitutes quotes.",
    "Text a person edited heavily after generating it — the signals survive "
    "the edit, the authorship question does not.",
]

SKIP_SUFFIXES = {".log", ".lock", ".min.js", ".map", ".svg", ".pyc"}


def scan_text(text):
    """Return a list of findings. Each: (layer, signal, line_no, quote, note)."""
    findings = []
    lines = text.splitlines()

    # Layer 1 — typography, located per line.
    for name, (char, note) in TYPOGRAPHY.items():
        for i, line in enumerate(lines, 1):
            if char in line:
                findings.append(("typography", name, i, _excerpt(line, char), note))

    # Layer 2 — register vocabulary.
    lowered = [l.lower() for l in lines]
    for word in REGISTER_WORDS:
        pat = re.compile(rf"\b{re.escape(word)}\w*\b")
        for i, line in enumerate(lowered, 1):
            if pat.search(line):
                findings.append(("register", word, i,
                                 _excerpt(lines[i - 1], word, ci=True),
                                 f"register word \"{word}\""))

    # Layer 2b — constructions.
    for name, pat, note in CONSTRUCTIONS:
        for m in pat.finditer(text):
            line_no = text[:m.start()].count("\n") + 1
            findings.append(("register", name, line_no, m.group(0)[:90].replace("\n", " "), note))

    # Layer 3 — structure.
    findings.extend(_hard_wrap_runs(lines))
    for i, line in enumerate(lines, 1):
        if RESTATING_OPENERS.match(line):
            findings.append(("structure", "restating_close", i, line.strip()[:90],
                             "paragraph that restates what was already said"))
    return findings


def _hard_wrap_runs(lines):
    """Prose hard-wrapped to a consistent width — a machine shape, because a
    person lets the editor wrap."""
    out, run = [], []
    for i, line in enumerate(lines, 1):
        s = line.rstrip()
        prose = (HARD_WRAP_LEN_LO <= len(s) <= HARD_WRAP_LEN_HI
                 and not s.startswith(("#", "-", "*", ">", "|", "    ", "\t"))
                 and not s.endswith((":", "|")))
        if prose:
            run.append((i, s))
        else:
            if len(run) >= HARD_WRAP_MIN_LINES:
                out.append(("structure", "hard_wrapped", run[0][0],
                            run[0][1][:90],
                            f"{len(run)} consecutive lines wrapped to a similar width"))
            run = []
    if len(run) >= HARD_WRAP_MIN_LINES:
        out.append(("structure", "hard_wrapped", run[0][0], run[0][1][:90],
                    f"{len(run)} consecutive lines wrapped to a similar width"))
    return out


def _excerpt(line, needle, ci=False, width=80):
    hay = line.lower() if ci else line
    idx = hay.find(needle.lower() if ci else needle)
    if idx < 0:
        return line.strip()[:width]
    start = max(0, idx - 30)
    return ("…" if start else "") + line[start:start + width].strip()


def summarise(findings):
    by_layer = {}
    for layer, signal, *_ in findings:
        by_layer.setdefault(layer, {}).setdefault(signal, 0)
        by_layer[layer][signal] += 1
    return by_layer


def report_text(path, findings):
    out = [f"\n{path}"]
    if not findings:
        out.append("  No signals fired.")
        return "\n".join(out)

    by_layer = summarise(findings)
    out.append(f"  {len(findings)} signal(s) across {len(by_layer)} layer(s). "
               "This is not a verdict — read the passages and decide.\n")
    out.append("  | Layer      | Signal            | Line | Passage |")
    out.append("  |------------|-------------------|------|---------|")
    for layer, signal, line_no, quote, _note in sorted(findings, key=lambda f: f[2])[:40]:
        q = quote.replace("|", "\\|")[:60]
        out.append(f"  | {layer:<10} | {signal:<17} | {line_no:>4} | {q} |")
    if len(findings) > 40:
        out.append(f"  … and {len(findings) - 40} more.")

    out.append("\n  How to read this:")
    out.append("    One signal is noise. Several of different layers on the same")
    out.append("    page is worth reading closely. Typography alone proves nothing.")
    out.append("\n  Would also produce these signals, legitimately:")
    for fp in FALSE_POSITIVE_CLASSES:
        out.append(f"    - {fp}")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+", help="files to scan, or - for stdin")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()

    results = {}
    for p in args.paths:
        if p == "-":
            text, label = sys.stdin.read(), "<stdin>"
        else:
            path = Path(p)
            if path.suffix in SKIP_SUFFIXES:
                continue
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except (OSError, IsADirectoryError):
                continue
            label = str(path)
        results[label] = scan_text(text)

    if args.json:
        print(json.dumps({
            "note": "Signals only. Not a verdict, not a probability.",
            "false_positive_classes": FALSE_POSITIVE_CLASSES,
            "files": {k: [{"layer": l, "signal": s, "line": n, "passage": q, "note": note}
                          for l, s, n, q, note in v] for k, v in results.items()},
        }, indent=2))
    else:
        for label, findings in results.items():
            print(report_text(label, findings))

    return 0        # always 0: this flags, it does not gate


if __name__ == "__main__":
    sys.exit(main())
