# ADR-007 — Starting values for five dice

Proposed on 2026-12-14. Benji described the dice origin and requested a limit. The cap remains open.

The local native project at ../Mathly IOS/Mathly/Engine/Generator.swift draws five values independently from 1 through 12/15/20/20 for Easy/Medium/Hard/Expert. Engine/Solver.swift grades by solution characteristics. Resources/Content/journey-v1.json and daily-v1.json contain the following counts, computed by checking the largest starting number on each board.

| Maximum | Journey boards within cap (90) | Daily boards within cap (1,095) | Distinct unordered five-die hands with repeats |
|---|---:|---:|---:|
| 6 | 1 | 32 | 252 |
| 9 | 17 | 209 | 1,287 |
| 12 | 26 | 285 | 4,368 |

Recommend five six-sided dice for core play. Let targets and intermediate results exceed six. Keep repeats and use all five. Explore twelve-sided dice as a separate optional Practice variant only if needed. The hand counts exclude targets and ordering and do not establish difficulty or replay quality.

Next step is to compare solver yield and human variety at six and twelve, especially Expert and technique-specific Practice. Preserve existing published Daily identities and saved attempts. Any replacement library needs versioned boards and a progress migration decision. No gameplay or handover changes approved.
