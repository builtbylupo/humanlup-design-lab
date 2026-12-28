---
name: pour-stream
description: Pour a thick, glossy liquid down the page in one WebGL fragment shader, timed to a real process, in the color of how it will turn out. The color travels down the stream as the process develops, the stream folds where it lands, fills an edge-to-edge pool to the amount poured, and the verdict floods the whole hero. Ships with an espresso shot model (shot time from grind, stop at 36 g) and one-change advice. Use when a brand sells something poured or timed (espresso, honey, paint, resin, syrup) and the page needs one moment worth recording.
---

# Pour stream

## The brand (Lab 50, Pewter Street)

- **Pewter Street** roasts espresso in Worcester, Massachusetts. Every bag ships with its recipe and a grind to start from. Reply to the bag's email or text the roastery with how a shot tasted and a person writes back with the one thing to change.
- **Customer:** someone a month into a home espresso machine who throws away the first half of every new bag.
- **Products and prices:** Harbor Blend (blueberry, plum, vanilla), 12 oz, $21. Kibira (red currant, honey, black tea; washed, Burundi), 12 oz, $24. Every two weeks, $18 a bag.
- **Voice:** a patient barista at the counter. Short sentences, real numbers, one change at a time ("One step finer. Change nothing else.").
- **The idea:** pour the taste, not the coffee. There is no brown anywhere, including in the cup. The pairs follow published research on color and taste (Spence and colleagues, "On tasty colours and colourful tastes?", Flavour, 2015): people link sour with yellow and maybe green, sweet with pink and red, bitter with black and maybe violet.
- **The moment:** the page opens on the third shot of the bag, the one the headline promises. The ground is hot pink from the first paint. A third of a second after load a cherry stream drops between the headline and the counter, folds, fills a pool and stops at 36 g in 28 s: "That's the one." The log above it already holds shot 1 (grind 11, sour, 21 s) and shot 2 (grind 10, sour, 24.5 s), both from the same model. Turn the grind and pull again and the hero drains to pewter, then floods lemon for sour or violet for bitter.

## Color and type

| Taste | Ground (light) | Liquid (deep) | Edge | Text on ground, on deep |
|---|---|---|---|---|
| Sour | `#fff157` | lemon `#ffe300` | lime `#8fb300` | night, night |
| Sweet (right) | `#ff66a6` | cherry `#e2002e` | `#6b002b` | night, white |
| Bitter | `#5b2bd6` | ink `#1c0a44` | `#080017` | white, white |

- Pewter `#c6cdd8` is the ground while a new shot pours and behind the letters. Silver `#e4e8ee` marks open days. Night `#160a2e` is the ink. Harbor Blend is blueberry `#2438c9`, Kibira is red currant `#cf0a34`, both with white text.
- **Dela Gothic One** for display (one weight, letter spacing -0.02 to -0.035em, line height 0.98 to 1.06; its own line box is 1.45em, so always set line height). **Inter** for everything else, 14 px at the smallest.

## Use when

- The product is poured, dripped or timed, and how it pours says whether it went right.
- You want a before and after that ties to a number on screen and to a verdict in words.
- Not for splashes or real fluid simulation. One stream per page.

## The technique

1. **Shot time from one dial.** `T = 28 + (9 - grind) * 3.5` seconds, dial held to 3 to 14 (49 s to 10.5 s). On screen it lasts `D = 1.1 + 0.2 T`. The counter shows `u * T`. Grams follow a precomputed integral of the flow curve so the pour stops at exactly 36 g.
2. **Everything is a function of when a drop left the spout.** Fall time to height y is `tau(y) = (sqrt(v0² + 2gy) - v0) / g` with `v0 = 420`, `g = 900` px. At any pixel, `e = now - born - tau(y)`. Width, taste and streaks all read `e`, so they travel down the stream by themselves. Drops with `e < 0` still belong to the last shot, so a new shot pushes the old color down.
3. **Tastes marble, they never blend.** Every shot the visitor pulls starts sour (the opening one is caught already sweet). A right shot crosses to sweet between 28 and 62 percent; a bitter one crosses twice. The crossing is a threshold against stretched noise, so you see lemon and cherry side by side. A plain mix would pass through orange and brown.
4. **One height field.** The stream is a round bar that narrows by `(v0 / v)^0.38`. Four soft bars laid left, right, left, right are the folds: each grows for its first swing, then sinks. The pool is a slab with a 30 px rolled lip. Each returns a height and a signed distance; smooth joins melt them together.
5. **Light it.** Take the slope on the calmer side of each pixel so overlaps keep a clean edge. Then: a deep shade where it turns away, light carried through to the far side, one tall window on the left, one strip light overhead, and a little shade behind each fold.
6. **The verdict floods.** A flat field of the taste's light color rises from the pool to the top of the hero in 1.15 s (and down to the foot of it on phones, where the counter sits below the pool). Each line of text has the class `wet`; when the surface passes its middle and the flood is violet, that line turns white.
7. **Rest.** The flow clock eases to zero and the folds always settle on the same phase, so a finished pour looks the same every time. The stream stays standing. The draw loop stops.
8. **Pools down the page.** A spare canvas runs the same shader once per section and prints a still lip along its top edge: blueberry, currant, and the last shot's light and deep colors. `:root[data-taste]` recolors the sections with it.
9. **Find the spout on the grid.** Hidden grid items (`#spout`, `#floor`) give the stream's x and the pool. Columns 7 and 8 on desktop, the last column on tablet and phone, where it runs behind the solid Bag button.

## Rules

- No drawn machine, basket, cup or hands. The liquid is the only actor.
- Color is never the only signal: the verdict, the seconds and the key say it in words.
- Numbers on the counter come from the same model that draws the pour. The advice is one change.
- Buttons use `aria-disabled` while pouring so focus is never lost. The verdict is announced in a polite live region; the running counters are hidden from it.
- Reduced motion: no pour. The stream, pool and flood appear at rest with the verdict.
- No WebGL: the same shapes and colors, drawn flat.
- "Today" in the week uses Worcester's time zone. The roast date is the last Monday or Thursday at least five days back, on the same clock.
- The bag never adds the $18 that repeats every two weeks to the one-time prices. It gets its own line.
- Say espresso in words on the first screen (the line under the headline, the counter's name), since the color will not.

## Checks

- Load: grind 9 lands "That's the one." with three shots in the log. Grind 11: "Sour, 21 seconds." Grind 10: "Sour, 24.5 seconds." Grind 7: "Bitter, 35 seconds." Grind 3: "Bitter, 49 seconds."
- Contrast in all three tastes: the lowest pair is white on cherry at 4.9 to 1.
- No text touches other text or the stream at 360, 390, 768, 1023, 1024, 1180, 1439, 1440 and 1920. No sideways scroll at 360.
- Tab reaches every control with a 3 px ring. "Set grind to 10" moves focus to "Pull a shot".
- Press G for the column overlay.
