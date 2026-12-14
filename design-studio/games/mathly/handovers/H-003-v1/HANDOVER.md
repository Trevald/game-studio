# H-003-v1 — Mathly iOS · A3 soft-edge tiles

In review · 14 December 2026 · Benji · Claude Code implements only after exact revision approval. This visual supplement to H-002-v2 replaces only the resting tile finishes specified below. All other native behavior and design remain current. No web changes.

![A3 soft-edge tile swatches](tiles.png)

## Boundary for Claude

Inspect the current Mathly IOS checkout first. At 338ba00 the relevant views in Mathly/Views/PlayView.swift are SourceTray (available numbers), OperatorPalette (arithmetic and parentheses) and TokenCell (placed pieces). Apply the same finishes in all modes to these faces only. If the checkout has moved, follow the current equivalents. Keep existing frames, hit areas, font scaling, layout, felt, controls and state modifiers. Confine paint to non-interactive layers. Keep existing high contrast and accessibility behavior, including flat alternatives.

Leave DragEditing.swift, DragChip, GhostTile, held and moving previews, origin dimming, insertion indicators, gesture recognition, timing, coordinates, drop rules, animations and feedback untouched. Preserve used slots, focus, disabled and pressed treatments. Do not import prototype interactions or modify shared styling outside the tiles.

## Visual contract

Reference measurements are points at a 44 pt face. Scale the artwork to existing bounds without changing layout. Use sRGB, trailing alpha in eight-digit colours. Shadow values below are x offset, y offset and blur. Match the reference visually across renderers.

- **MATHLY-TILE-001 · Physical pieces.** Aligned rounded squares, radius 10, solid lower edge offset 4 down, contact shadow (0,5,2) #001E1B77. Use an edge silhouette behind the exposed bottom only so glass stays transparent. No floating gap. Centre the glyphs optically.
- **MATHLY-TILE-002 · Numbers.** Opaque ivory plastic, 145° CSS gradient #FFFEF2 to #F8E6C6, edge #BAA585. Inset white top highlight at 60% over 1.5 pt and faint lower inset (0,−1,1) #B19D7533. System extra bold 27, #10372E. Numerals only, no pips. Preserve fitting for existing multi-digit content.
- **MATHLY-TILE-003 · Operators and parentheses.** Show felt through #012D2929 with a 146° CSS white reflection at 22% opacity at 1%, 5% at 34%, transparent from 35–72%, 9% at 96%. Lower edge #467B6F. Inside stroke 1 pt #E4FFFB50. Inset highlights (0,2,1) #F4FFFF40, (2,0,2) #BDFFF71A, (−2,−2,2) #001E2044 and (0,−3,1) #C5FFF424. Avoid an opaque panel or bright outline. System bold 30 with shadow (0,1,1) #00261EAA.

| + | − | × | ÷ | ( and ) |
|---|---|---|---|---|
| #FF997F | #98D5FF | #CFB6FF | #80E1BD | #FFD4A2 |

## Rule context only · six is the maximum starting value

Each of the five starting numbers is an integer from 1 through 6 inclusive in Journey, Daily and Practice, including Expert. Repeats are allowed. The cap does not apply to targets or intermediate results. For example, (6 + 3) × 4 − 2 + 5 = 39 is valid. Seven is outside the starting range. Twelve on Expert remains an unapproved possibility. This packet authorizes no generator, solver, content, validation, migration or save edits. Never hide or clamp existing values in the tile view.

## Review and evidence

The included tiles.png is a 2× studio reference rendered from the selected A3 soft styles at 3dc9220 over existing H-001-v1 jade felt. Reference only, no runtime asset or new licensing dependency. The rows are a contact sheet, not a layout or a six-card deal. Draw natively. No level files or schema changes apply.

After approval, report the implementation commit, environment, commands, results and deviations. Supply compact and standard iPhone screenshots of the palette and wrapped expression. Verify 001 by comparing seated edges and unchanged frames, 002 with 1–6, repeats and existing wider labels, 003 with all six glyphs over visible felt. Check high contrast and disabled states. Smoke-test current drag, reorder and cancellation for regressions without redesigning them. Report any conflict separately.

Readiness checked against the native source, selected swatches, scope and criteria. No open tile design dependencies. Native verification and owner acceptance remain pending.
