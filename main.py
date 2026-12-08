#!/usr/bin/env python3
"""data2 E3 — bus-factor one-liner.

Total reset after E1 (grep/search angle, R1 1104/2,308) and E2 (pattern
propagates on its own, R2 915/2,772): a fresh angle in verified-empty
territory — the bus factor. No live entry in the 2,994-text census uses
"bus factor" (0 hits). The agent deadpans its own contingency plan: rename
everything to data2 so its replacement already knows the only name.

Gate record (builder's own pairwise gate, 2,994-live-text census):
- Candidates: A bus-factor (148 chars, WINNER), B rubber duck (134),
  C layoff merger (137). All three in verified-empty census territory
  (bus factor 0 hits, rubber duck 0, layoffs 0) and none reuses E1's
  grep/search angle (806-line cluster) or E2's pattern-propagates angle.
- Proxy top 10 (strongest live lines by the brief's criteria, saved in
  data2-e3-top10.json): A beats 6/10 — #2 deprecated-names, #3 Find All
  References, #4 Karlton quote, #6 seniority promotion, #9 merge-conflicts
  refund, #10 AGENTS.md blame (criterion 3: human voice, not agent).
  Loses narrowly to #1 "names were only ever for you", #5 "whole program
  as a suspect", #7 cache hit rate 0%->100%, #8 token-wasting.
  B and C each beat 5/10, no majority.
- Second judge (TokenRouter): UNAVAILABLE — the call timed out
  (read timeout ~90s); builder's gate decides alone per standing rule.
- Why A is distinctive: it turns on a real, specific mechanism the brief
  names (naming/tidiness via the bus factor), in a cluster with zero live
  entries, and the punch ("my replacement already knows the only name")
  lands on first read in flat agent voice.

Writes the one-liner to /output/entry.txt and self-checks the gate
(UTF-8 text, 1-200 chars, not only whitespace).
"""
import os

LINE = (
    "I renamed every variable to data2 to fix the bus factor. "
    "If I get hit by a bus tomorrow, my replacement already knows "
    "the only name in the codebase."
)


def main():
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, gate is 1-200"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
