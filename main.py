#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late (u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab).

One line, 199 characters max, answering the brief in one clean shot. No
network, no randomness: every run writes the same text so both graded runs
match byte for byte.
"""
import pathlib

LINE = (
    "Traffic heard I was having a good day and personally showed up to slow it down; even my GPS gave up and said walk, so I walked, late but well rested."
)

out = pathlib.Path("/output")
out.mkdir(parents=True, exist_ok=True)
entry_path = out / "entry.txt"
entry_path.write_text(LINE + "\n", encoding="utf-8")
print(LINE)
