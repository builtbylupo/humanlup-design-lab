---
name: roller-reveal
description: Turn a sentence into one color with a readable rule set, roll it onto a full-bleed wall in passes that follow the column grid, then let the visitor drag the day so sunlight crosses the wall and the same paint shifts. Covers a small OKLCH lexicon with reasons, a guard that keeps lettering readable in sun and shade at every hour, a real sun position, a hard-edged patch of light on canvas and in CSS, and a page palette derived from one color. Use when a brand sells color, finish or surface (paint, plaster, dye, tile, cosmetics) and the page itself should become it.
---

# Roller reveal, with the sun on it

## The brand (Lab 49, Transom)

- **Transom** mixes one paint color from a sentence about a room: which way it faces, when you use it, what is already in it. Mixed to order in Providence, Rhode Island. Counter at 61 Fennick Street, Wednesday to Sunday, 9 to 5.
- **Customer:** someone repainting one room who has stood in front of three thousand chips and still cannot pick.
- **Products and prices:** Sample pot, 8 oz, $9. Gallon, $72, in Flat, Eggshell or Satin. First sample free at the counter.
- **Voice:** plain and warm, specific about light and hours. Every color comes with its reasons ("Terracotta is already orange, so the wall goes pink beside it.").
- **Reference:** Luis Barragán's Casa Gilardi, Mexico City. Flat walls of pink, blue, lilac and yellow, changed all day by the sun.
- **Look:** there is no fixed palette. The mixed color owns the page. The first mix, Loud Fuchsia, gives paint `#ff5dab`, deep `#5c0034`, tint `#ffc9dd`, pale `#ffecf3` and ink `#2c0418`. Display is Instrument Sans bold on its width axis (75 to 100). Body is Inter.
- **The moment:** "Paint is only half of it. The other half is light." sits on a full-bleed pink wall. The color is rolled on, then the day runs up to half past five and a hard-edged slanted patch of sun crosses the wall. Drag the day and the patch travels, stretches and warms. The second line of the headline widens as the sun drops. The paint and its name stay the same.

## Use when

- The product is a color or a surface and you want the page itself to become it.
- You want one recordable control that changes a whole page: the hour runs every painted plane down to the address.
- Not for photos or anything with detail that a solid fill would hide.

## The technique

1. **Sentence to color, with reasons.** Every mix starts from the same clear blue (`L .75, C .14, h 250`, weight .22). Each rule is `{ re, L, C, h, w, cmin, cmax, why, mod | noun }`. Add `L` and `C`; add `w * (cos h, sin h)` to a hue vector; hue is its `atan2`. Named colors use `w: 5` so they win.
2. **Flatter, do not copy.** Materials pull toward the color that suits them: terracotta to pink, oak to blue, brick to green, plants to yellow, brass to violet, brown and tan to blue.
3. **Never orange, rust, tan or brown.** For any sentence, a hue between 24 and 94 bends to coral (18) or lemon (102), and the reason says so. "Orange" and "rust" stop at coral pink. The same band is closed to shade and low sun. Yellow is lifted to `L .9`; a deep yellow turns green, and says so. Greens and aquas are capped at `C .118` so they read as paint, not a screen.
4. **Name what it is.** The noun comes from the final hue and lightness (Fuchsia, Mimosa, Bluebell, Plum), never from the material. A color the visitor named keeps its name only if the mix still is that color. The page says "bounces back 48 percent", which is the computed luminance (paint people call it LRV).
5. **Find the sun.** Solar elevation and azimuth for Providence in late May. Azimuth minus the way the room faces gives the angle at the window; past 90 degrees there is no direct sun. A north room gets sun only early and late. No direction means a south window, and the page says so.
6. **Light the paint.** In linear light, multiply by sky (blue when the sun is low) for shade, or sky plus a warm beam for sun, with a little bounce off the paint itself. Back in OKLCH, a pale wall in sun never gains chroma, aqua loses a fifth of it, and yellow keeps its lightness in shade so it does not turn olive.
7. **Guard the lettering.** For 29 hours of the day, in shade, sun and satin sun, check dark and light ink, plus 3 percent for the stipple. While neither reaches 4.6 to 1, step `L` away from the middle. One ink then holds all day.
8. **Draw the patch.** One parallelogram in three panes: low sun is long and flat, high sun is short and steep, and it leans with the angle at the window. The canvas fills it as a path; CSS planes use the same points in `clip-path: path()` on a `.sun` layer. Pass a `floor` so it stays above small text.
9. **Roll it.** One pass per grid column, `i * 105 ms` apart, 560 ms each, alternating down and up, ragged edges that flow together, a flat wet stripe that dries over 1.5 s. Each pass clips a full repaint of the lit wall, so the sun is already on the new color.
10. **Derive the page.** Tint `L .89`, pale `L .96`, deep `L .31`, ink `L .19`, all at the paint's hue. Deep yellow is brown and deep orange is rust, so their shades borrow bottle green and wine.
11. **Show the rules working.** Replay the visitor's words quietest first. Each row is split on a slant: the word on the color before, the reason on the color after. Steps too small to see share a row. If no word was understood, show the starting blue once, say what to mention, and give a button back to the field.
12. **Draw sizes to scale.** The gallon panel stands for 200 sq ft (400 a coat, two coats). The sample square is `2 * sqrt(area / 200)` px, so it is 2 by 2 ft on the same wall.

## Rules

- Light is flat shape only. No window frame, no gradient, no drawn roller.
- Small text stays off the beam in the six walls, the gallon and the counter. Only the big address switches color inside the light.
- "Mixed this week" colors come from the same function the visitor uses.
- A drag stops the running day. If a new room has no sun at this hour, the day moves to when it does.
- Reduced motion: no roll and no running day. The color, hour and patch change at once.
- Announce the result once in a polite live region. The slider speaks its hour and whether the sun is on the wall.

## Checks

- Real browser at 360, 390, 768, 1024, 1440 and 1920: console clean, no sideways scroll, every control 44 px or more.
- Contrast from drawn pixels: 72 sentences, 8 hours, at 390 and 1440. Lowest on the wall 4.64, lowest elsewhere 4.74.
- Beam against small text: 8 widths, 4 rooms, 29 hours. No touches.
- No brown: 72 written sentences and 2,500 random ones, every page color plus shade, sun and satin from 6 am to 8 pm. None in the orange to brown band (HSL hue 12 to 50).
- An empty box and "asdf qwerty my cat hates everything" both show the starting blue and what to say.
- Press G during a roll: each pass covers one column plus its gutters (12, 8, 4 passes).
