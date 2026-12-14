# ADR-008 — Aim for six across all difficulties

Benji, 2026-12-14, [Mathly chat](codex://threads/01a15879-c850-79e0-868d-b07f7116dfe9). “Six is the goal” with a possible increase to 12 on Expert if six proves insufficient. Accepted design direction superseding ADR-007. Applies to five starting dice in Journey, Daily and Practice. Keep repeats, targets and intermediate results independent of the die cap. No reroll mechanic. Twelve remains conditional and requires a separate decision.

The [audit](../explorations/six-dice/audit.py) adapted the native Swift solver in a temporary directory to aggregate every reachable target for each unordered hand. Of 252 hands, 248 yield at least one integer Expert target. There are 13,526 distinct Expert hand/whole-target pairs and 22,195 including halves and quarters up to 500. The current solver counts distinct expression trees, including separate die identities. This measures theoretical supply. Generator speed, perceived novelty and human difficulty remain untested.

[Visual study](../explorations/six-dice/preview.png) compares pips and numerals in the tray. Proposed pips transition to numerals in the expression. Preserve die identity and announce values and positions. Static HTML and local Chrome capture only. No visual choice or implementation packet approved.

Next sample Expert boards across techniques for human review and measure generation yield. Plan versioned content replacement before migrating existing puzzles or saves.
