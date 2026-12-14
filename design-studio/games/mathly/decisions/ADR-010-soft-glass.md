# ADR-010 — A3 with softer glass edges and a six-value limit

Benji, 2026-12-14, [owner conversation](codex://threads/01a15879-c850-79e0-868d-b07f7116dfe9). “Great A3 with softer edges is our winner.” The [right-hand study](../explorations/soft-glass/comparison.png) at 3dc9220 resolves ADR-009. Ivory numerals and coloured symbols on transparent glass share the same physical depth. Preserve Claude’s current drag and drop.

The owner also specified “six being the top number”. This settles ADR-008 as a rule for all five starting values in Journey, Daily and Practice, Expert included. Allowed integers are 1–6 with repeats. Targets and intermediate values are independent. An Expert increase to 12 requires a future decision. Keep generation and content migration separate from [H-003-v1](../handovers/H-003-v1/HANDOVER.md). The design selection does not authorize implementation of the packet.
