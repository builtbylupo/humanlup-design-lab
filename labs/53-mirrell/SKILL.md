---
name: noise-bloom
description: Draw a big, ruffled, flower-like silhouette on a canvas from stacked polar noise, morph it between states by blending the radius at each angle with a spring, and flood the whole page with a new flat color that starts in the flower's heart and spreads in the flower's own outline. Large type that crosses the petals is repainted letter by letter in the ground color. Ships with a perfume page where each scent has its own bloom and its own saturated backdrop. Use when a brand has a small set of products that differ in character (scents, teas, wines, roasts, yarns) and the page needs one graphic moment worth recording, without drawing the product itself.
---

# Noise bloom

## The brand (Lab 53, Mirrell)

- **Mirrell** is a small perfume house at 14 Tannery Lane, Savannah. Five eaux de parfum, mixed forty bottles at a time. No sixth. When a raw material batch is poor, that scent waits.
- **Customer:** people who want one scent and to wear it for years, not a shelf of them. Many come in with a scarf they wear often; scents are tested on cloth, not paper.
- **Products and prices:** Bottle, 50 ml eau de parfum, $148 (refill $96). Discovery set, all five in 2 ml vials, $38, taken off the first bottle within 60 days. Everything is held at the shop and paid for at pickup; nothing ships. Shop open Thursday to Sunday, 11 to 6, (912) 555-0187.
- **The five:** No. 1 Hot Pavement (bergamot, red poppy, birch tar). No. 2 Fig Shade (fig leaf, fig milk, cedar). No. 3 Late Orchard (quince, apricot skin, oakmoss). No. 4 Cold Iron (juniper, iris, ambrette). No. 5 Ember Wool (pink pepper, saffron, sandalwood).
- **Voice:** quiet, dry, specific. "One scent, for years." "It changes as it dries. That's the part you keep." "Bring a scarf you wear often."
- **Look:** fashion campaign photography. One black silhouette against seamless paper of one saturated color. Every scent has a flat backdrop in three tones (first spray, an hour in, by evening), a deep shade of it for the petal rim and the dark half of the order section, and one heart color per hour:

  | Scent | Backdrop, three hours | Deep | Heart, three hours |
  |---|---|---|---|
  | Hot Pavement | `#cdb6ff` `#b391ff` `#9270f5` | `#3d1899` | `#e8ff3a` `#ff2638` `#f4f2fb` |
  | Fig Shade | `#6be594` `#26c766` `#12a552` | `#044a26` | `#dcff2e` `#f3ffe9` `#ff5c8a` |
  | Late Orchard | `#ff9fcd` `#ff6db3` `#f4489a` | `#7d0040` | `#dff24a` `#ffe11f` `#00a35c` |
  | Cold Iron | `#c3eeff` `#8cdcff` `#58bdf2` | `#0a4a80` | `#2f55ff` `#7a4dff` `#ffffff` |
  | Ember Wool | `#dc1444` `#cb0c38` `#b40a32` | `#4d0014` | `#ff9dbd` `#ffe000` `#ffd9e2` |

  Petals and ink are tar `#0b0a10`, a cool black. Ink is worked out from the ground: tar or white, whichever reads better (only Ember Wool gets white). No bone, tan, brown or orange, no grain, no shadows. Marcellus for display, Inter for text.
- **The moment:** pick a scent and its color comes out of the heart, runs over the petals and floods the page in the new flower's outline while the petals spring into their new shape. Pick fast and the colors spread as rings, one inside the other. "On skin" does the same with a lighter or darker tone, and relaxes the edge of the bloom.

## The page

- **Hero:** "One scent, for years." at up to 196 px, crossing into the bloom. Letters are tar on the ground and ground-colored on the petals, and each one is cut once by a clean curve. The bloom is cropped by the top, the right edge and the scent picker. The nav sits in the left half, clear of the petals. The picker is a full-width row of five color blocks; on a phone they hang as five tall strips with the names set vertically. The picked one turns tar.
- **The five:** a full-bleed sheet per scent, notes up to 176 px, bloom cropped differently each time: bottom left, hanging from the top, off the right edge, one long line under it, and a stepped line across it.
- **On skin:** no flower. Three full-width bands in the three colors the heart turns, with the note of that hour as the big word. The word shrinks from 161 px to 115 to 72 as the scent goes quiet. It follows the picked scent.
- **Order:** split in two, $38 on the ground and $148 on the deep shade, prices up to 380 px.
- **Visit:** a full field of the heart color. The hold form is one sentence with blanks. It writes a note to read out by phone and tells people the shop doesn't have it until they call. The note rewrites itself when the size, scent or name changes. Nothing is sent or stored.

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
2. **Draw it smooth.** Turn the 360 points into a closed path of cubic curves (Catmull-Rom style, tension 0.3). Four outlines make one bloom: a rim in the deep shade of the backdrop (same shape, rotated 2.5 degrees, 1.035 times larger), the near-black body, a flat heart (8 shallow lobes, about a fifth of the radius) and a dark core inside it. Faint creases run from the heart out between the petals; a few dots ring the core.
3. **A state is numbers.** Each product has `{ petals, depth, ruffle, freq, wobble, seed, rot }`. Each stage multiplies them (`ruffle x1.3, x0.75, x0.3`; `depth x1.08, x0.9, x0.68`; scale `1, 0.97, 0.93`; heart `0.19, 0.235, 0.28`). Build the four outlines for a product and stage once and cache them.
4. **Morph by blending radii.** To go from state A to B, blend every array index by index: `r = a + (b - a) * f`. Blending radii works even when the petal counts differ (4 to 7), because both are just a radius at each of the same 360 angles. Creases and dots cross-fade instead, since their counts differ. Clamp `f` for colors only. A new pick can arrive mid-morph: start from the blend on screen, which carries the creases and dots of its nearer end.
5. **The spring.** `f(t) = 1 - (1 - t)^4 * cos(2.2 * PI * t)` over 1.6 s. It overshoots about 9 percent near the middle and lands on exactly 1, so the last frame is the cached state with no jump. Load uses the same morph from a bud (`depth 0.04`, almost no ruffle, scale 0.16) over 1.9 s.
6. **The flood.** A fixed canvas behind the page, hidden when nothing is spreading. Each pick adds `{ color, outline, start time }` to a list. Per frame, paint the old ground, then each flood's outline from oldest to newest, centered on the heart's place on screen, growing with smoothstep over 1.25 s to `farthest corner / smallest radius`. The same outlines are drawn on the bloom's canvas as rings clipped to the petals, so the color is seen leaving the heart. When a flood finishes, it becomes the ground and everything under it is dropped. Keep at most ten.
7. **Ink that waits for the front.** Text blocks marked `data-ink` keep the old colors as inline variables and switch when the front passes their center. When the last flood ends the inline variables go and the root ones take over.
8. **Type that runs through the petals.** The real heading sits under the canvas. Measure each letter with a `Range`, then `fillText` the same letters at the same spots, clipped to the petals, in the ground color. Give the heading a non-zero letter-spacing so the browser does not join letters. Measure again when fonts load and on resize.
9. **A clean cut.** Where the outline passes near a line of type, blend the radii toward a smoothed copy (a 27-sample box blur, run twice) and pull the rim in under the body. Fade it out over about a sixth of the radius. The petals stay ruffled everywhere else. Place the bloom so its edge meets the lines steeply, not along them.
10. **Keep small text and the heart clear.** On narrow sheets the bloom's radius comes from the gap between the big type and the small print, so the petals stop above the small print and the heart stops below the last line. On a phone the bloom sits wholly between the two.
11. **Reduced motion.** Every change paints the end state at once.

## Rules

- One flat color owns the page at a time. The picker and the five sheets are the only places the other scents show.
- The flower appears six times: the hero and the five sheets. Do not add more.
- The bloom never stands in for a product photo. It is the brand's mark for each scent.
- Every heart color comes from the note list on the page, so the picture and the words agree.
- Only display type may cross the petals. Small text and controls never do. No letter crosses a heart.
- Work out the ink from the ground. Never set it by hand.
- Keep the ruffle low (0.025 to 0.085 before the stage multiplier). Higher reads as a starburst, not a flower.

## Checks

- All 15 states (five scents, three hours): body text at least 4.5:1. The lowest measured, once the color has settled, was 4.85:1.
- 14 widths from 360 to 2560, all 15 states: no petal under small text or controls, no heart under a letter, no picker name cut off, no sideways scroll.
- 20 clicks, 50 ms apart, switching scent and hour in turn, at 1440 and 390: no errors, and the page settles on the last pick with no leftover inline colors.
- "Try it on" picks that scent and scrolls up. The scent in the hold form follows the pick, and changing it there floods the page too.
- Reduced motion: picks paint at once and the flood canvas stays hidden.
- Tab reaches every control with a visible ring in ink. Filled buttons get a gap in the ground color first, so the ring never melts into the fill. Check it from pixels in all five scents, at least 3:1.
- Write a note, then change size, scent and name: the note always matches the sentence. An empty name clears it.
- Every control is at least 44 px. G shows the columns.
