---
name: noise-bloom
description: Draw a big, ruffled, flower-like form on a canvas from stacked polar noise (lobes, a slow wobble and a crinkled edge), then morph it between states by blending the radius at each angle with a spring. Each state comes from a few numbers (petal count, depth, ruffle, seed), so one function draws a whole family of related shapes, large or as thumbnails. Ships with a perfume page where each scent has its own bloom and the bloom relaxes as the scent dries down. Use when a brand has a small set of products that differ in character (scents, teas, wines, roasts, yarns) and the page needs one graphic moment worth recording, without drawing the product itself.
---

# Noise bloom

## The brand (Lab 53, Mirrell)

- **Mirrell** is a small perfume house at 14 Tannery Lane, Savannah. Five eaux de parfum, mixed forty bottles at a time. No sixth. When a raw material batch is poor, that scent waits.
- **Customer:** people who want one scent and to wear it for years, not a shelf of them. Many come in with a scarf they wear often; scents are tested on cloth, not paper.
- **Products and prices:** Bottle, 50 ml eau de parfum, $148 (refill $96). Discovery set, all five in 2 ml vials, $38, taken off the first bottle within 60 days. Shop open Thursday to Sunday, 11 to 6, (912) 555-0187.
- **The five:** No. 1 Hot Pavement (bergamot, red poppy, birch tar). No. 2 Fig Shade (fig leaf, fig milk, cedar). No. 3 Late Orchard (quince, apricot skin, oakmoss). No. 4 Cold Iron (juniper, iris, ambrette). No. 5 Ember Wool (pink pepper, saffron, sandalwood).
- **Voice:** quiet, dry, specific. "One scent, for years." "It changes as it dries. That's the part you keep." "Bring a scarf you wear often."
- **Look:** bone ground `#ebe2d0`, tar ink `#17130f`, soft text `#5c5144`, hairlines `#cdbfa6`, panels `#e2d7c1` and `#f4eee2`. The bloom is near-black (`#241d17` to `#0a0806`) over a tar-brown rim `#3b2c20`, with a heart in the color of the note being worn. Marcellus for display, Hanken Grotesk for text. A fixed paper grain over everything (SVG turbulence, multiply, 16 percent).
- **The moment:** one black bloom fills the right of the hero and runs off the edge. On load it opens from a small round bud into No. 1. Pick another scent and the petals pull in or push out into its shape, overshooting a little, as the heart changes color. "On skin" (First spray, An hour in, By evening) relaxes it: the edge goes from crinkled to smooth, the lobes shallow, the heart grows and turns from the top note's color to the base note's.

## Use when

- A small, fixed set of things that differ in character, and you want each to have a recognizable mark without a photo or a drawing of the product.
- One big form per page. It is a hero, not a pattern.
- Not for data that has to be read exactly. The shape is a mood with rules, not a chart.

## The technique

1. **Radius per angle.** Sample 360 angles. For each `th` (plus a rotation), the radius as a multiple of the base radius is:
   - lobes: `lobe = |cos(petals * th / 2)| ^ 0.6`, `v = 1 - depth + depth * lobe`
   - per-petal size: `v *= 1 + noise(petalIndex * 10 + seed, seed * 3) * 0.07`
   - wobble: `v += noise(cos th * 3.6 + seed * 7, sin th * 3.6 + seed * 7) * wobble`
   - ruffle: `v += noise(cos th * freq + seed * 13, sin th * freq + seed * 13) * ruffle`
   - edge crinkle, strongest at the petal tips: `v += noise(cos th * freq * 2.5 + seed * 19, ...) * ruffle * 0.5 * lobe`
   Sampling noise on a circle (`cos th`, `sin th`) makes the outline close with no seam. Store the result in a `Float32Array(360)`.
2. **Draw it smooth.** Turn the 360 points into a closed path of cubic curves (Catmull-Rom style, tension 0.3). Four outlines make one bloom: a tar rim (same shape, rotated 2.5 degrees, 1.035 times larger, soft shadow below), the body (radial gradient, lighter at the center), the heart (8 shallow lobes, about a fifth of the radius) and a dark core inside the heart. Faint creases run from the heart out between the petals; a few pale dots ring the core.
3. **A state is numbers.** Each product has `{ petals, depth, ruffle, freq, wobble, seed, rot }`. Each stage multiplies them (`ruffle x1.3, x0.75, x0.3`; `depth x1.08, x0.9, x0.68`; scale `1, 0.97, 0.93`; heart `0.19, 0.235, 0.28`). Build the four outlines for a product and stage once and cache them.
4. **Morph by blending radii.** To go from state A to B, blend every array index by index: `r = a + (b - a) * f`. Blending radii works even when the petal counts differ (4 to 7), because both are just a radius at each of the same 360 angles. Creases and dots cross-fade instead, since their counts differ. Clamp `f` for colors only. A new pick can arrive mid-morph: start from the blend on screen, which carries the creases and dots of its nearer end.
5. **The spring.** `f(t) = 1 - (1 - t)^4 * cos(2.2 * PI * t)` over 1.6 s. It overshoots about 9 percent near the middle and lands on exactly 1, so the last frame is the cached state with no jump. Load uses the same morph from a bud (`depth 0.04`, almost no ruffle, scale 0.16) over 1.9 s.
6. **Size from the box.** A `ResizeObserver` on the stage resets the canvas (device pixel ratio up to 2) and repaints the current state. Desktop: radius `min(H * 0.5, W * 0.3)`, centered at 73.5 percent across, so it runs off the right edge. Phone: the stage is a block above the copy, radius `min(W * 0.44, H * 0.42)`.
7. **Thumbnails for free.** The same `draw()` paints each product at 78 px radius into a 192 px canvas in the product list.
8. **Reduced motion.** Every change paints the end state at once. If the setting turns on mid-morph, the morph stops and the end state is painted.

## Rules

- The bloom is the page's one grid break. Everything else sits on the 12 columns.
- The bloom never stands in for a product photo. It is the brand's mark for each scent.
- Every color on the heart comes from the note list on the page, so the picture and the words agree.
- No lab words on the page. The scent buttons and the On skin switch look pressable; no hint needed.
- Keep the ruffle low (0.025 to 0.085 before the stage multiplier). Higher reads as a starburst, not a flower.

## Checks

- Real browser at 1440, 1024, 800, 700, 640, 390 and 360: console clean, no sideways scroll, every control at least 44 px, nav readable where it overlaps the bloom.
- Load: a bud opens into No. 1 with a red heart in about two seconds.
- Pick Late Orchard: the shape visibly reforms (mid-morph frames differ from the end) and the heart turns orange.
- By evening: edge smooth, heart green (oakmoss), "Ends on oakmoss" highlighted.
- "See its shape" on a row picks that scent in the hero and scrolls up. The hold form's scent follows the pick.
- Click four scents and four On skin stages about 100 ms apart, starting during the load morph: no console errors, and the bloom settles on the last pick and stage. A blend on screen must carry its nearer end's creases and dots, or the next morph has nothing to fade from.
- Reduced motion: load and picks paint at once; reveals are visible.
- G shows the columns.
