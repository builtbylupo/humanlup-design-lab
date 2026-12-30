---
name: ringing-type
description: Make a headline that rings like a sound in a hard room, with echo ghosts behind every letter, a real clap you can play, and one control that damps both. Also covers dressing a whole page in one color from a single hex and rolling the next color down over it. Use when a brand is about sound, quiet, noise, voice or a room, or when a product comes in a few strong colors and the page should wear them.
---

# Ringing type, in a room that wears one color

## The brand (Lab 48, Halden)

- **Halden** makes one-inch wool felt panels for small rooms that echo: home offices, podcast closets, small cafés. Felted and cut in Tacoma, Washington. Showroom at 2214 Holloway Street, Thursday to Saturday, 10 to 5.
- **Customer:** someone who works in a hard little room and hears themselves twice on every call.
- **Products and prices:** The Panel, 24 by 48 in, $189. The Room Set, six panels with cleats and a paper template, $1,040. Free swatch envelope.
- **Felts:** Cobalt `#0046cf` (the default), Peony `#ff4fa0`, Clover `#00743a`, Lilac `#b79cff`, Lemon `#ffe600`, Oxblood `#80002c`. Three carry pale ink, three carry dark ink.
- **Voice:** plain, calm, a little dry. Short sentences. Numbers in sentences, never in tiles ("Echo in a 12 by 14 ft office: 1.1 seconds").
- **Look:** Verner Panton's one-color rooms for Visiona, around 1970. Walls, panels, buttons and footer are one felt in three tones, with a fine drawn nap. Square-cut edges, no soft shadows. Display is Anybody (variable, `wdth` 50 to 150, `wght` 100 to 900). Body is Inter.
- **The moments:** "Clap once" plays a clap and the headline rings from it. "Six panels up" drops six panels and the letters go quiet as each one lands. Picking a felt unrolls it down the screen over the old room.

## Use when

- The subject is sound, noise, quiet, voice, a room or an instrument, and you want type to carry it without a single image.
- The product comes in a handful of strong colors and each one deserves the whole page.
- Not for body copy, long headlines (over about 25 characters) or anything a reader must scan while it moves.

## The ringing headline

1. **Real text, drawn letters.** The `h1` keeps `aria-label` with the full sentence. Each visible line is `aria-hidden` and split into word spans, and each word into letter spans.
2. **One wave, sampled per letter.** Every letter has a position `x`. Each frame:
   ```js
   const wave = (x, t) =>
     0.68 * Math.sin(2 * Math.PI * (1.15 * x - 0.85 * t)) +
     0.32 * Math.sin(2 * Math.PI * (2.6 * x - 1.6 * t + 0.3));
   ```
   Map `v = wave(x, t) * amp` to custom properties on the letter: weight `620 + 290 v`, width `100 + 15 v`, lift `-0.035 v em`. Take the word's average width swing back out of each of its letters. The swell then moves through the word without pushing the last letter off the screen.
3. **Ghosts are the same wave, later.** Three absolutely positioned copies sit inside each letter span. Ghost `k` reads `wave(x, t - 0.22 k)` and fades by `exp(-6.91 * 0.09 k / rt)`, where `rt` is the echo time in seconds (6.91 is ln 1000, the 60 dB drop).
4. **A clap is a hit that travels.** It reaches each letter a moment after the click, by distance from the button, then fades by `exp(-3 s / rt)`. The hit widens the ghosts and shakes the weight. The bar under the echo time empties in exactly `rt` seconds.
5. **Panels quiet the letters over them.** Work out which panel each letter sits on. When that panel lands, that letter's own damping eases to 1. The echo number follows the panels already up: `1/rt = 1/1.1 + n/6 * (1/0.4 - 1/1.1)`, so it falls the way it does when you add absorption to a real room.

## The clap (Web Audio)

- Build it only inside the click handler. No `AudioContext` exists before the first clap.
- Hands: three slaps of noise at 0, 9 and 19 ms, each fading in about 4.5 ms, through a bandpass at 1350 Hz.
- Room: a `ConvolverNode` with an impulse response made on the spot, stereo noise times `exp(-6.9078 t / rt)`. Set `normalize = false` so both rooms start equally loud and the bare one only lasts longer.
- One function takes any context, so the test renders the same graph the visitor hears.
- If there is no `AudioContext`, or it will not start, the headline still rings and one plain sentence says the sound will not play.

## One hex, a whole room

- `roomFrom(hex)` works in OKLCH and returns five tokens: `room`, `panel`, `deep`, `edge`, `ink`.
- Ink is the better of a very pale and a very dark tint of the same hue.
- The second and third tones step away from the ink, so hanging panels never costs contrast. A yellow is too bright to go lighter, so it steps down and leans green, which keeps it from turning mustard.
- Everything on the page reads those five tokens. The six felts themselves always keep their own ground and ink.
- **The unroll:** `document.startViewTransition` holds a picture of the old room. The new one is revealed with `clip-path: inset(0 0 100% 0)` to `inset(0)`, and a felt roll with its own `view-transition-name` rides the edge and gets thinner as it goes. Animate one registered number (`--down`) on `::view-transition` and work out both the clip and the roll from it. Two separate animations drift apart on big screens and the old color shows between them. Text and buttons change exactly at the roll. No View Transitions, or reduced motion: the color changes at once.
- **The nap:** one 840 px canvas tile of 26,000 short fibers, half white, half black, at 2 to 9 percent, drawn past the edges so it repeats without a seam. The same tile sits on every color.

## The rest of the page

- Every panel is 1 by 2, the true shape. On a desk, margin, gutter and gap are all 20 px, so a hung panel is exactly two of the twelve columns. Below 1024 px the six hang sideways, two by three, one row behind each line of the headline. Nothing hangs behind the small text.
- Felts: six full-height fields. The one on the walls grows and its name spreads along the width axis.
- Prices: one panel beside six at the same scale, with $189 on the one and $1,040 across the six.
- Rooms: three floor plans at one scale with a mark for each panel (6, 4 and 26), and echo bars where length is time. All three end under half a second, the line the copy draws.

## Rules

- One ringing headline per page, at the biggest size. Everything else stays still until someone acts.
- Sound plays on the Clap once click and nowhere else.
- Pause the loop when the hero is off screen and when the tab is hidden.
- Reduced motion: no loop, no drop, no unroll. The controls, the number and the clap still work.
- Announce each change once in a polite live region, never every frame.

## Checks

- Contrast of ink on all three tones for all six felts is 4.5:1 or better, measured again on the textured pixels.
- Render `HL.clapInto` in an `OfflineAudioContext` and read T30 from the backward energy curve: close to 1.1 s bare and 0.4 s with six panels.
- With `AudioContext` removed, the clap button still rings the headline and shows the message.
- Clap at 360, 390, 768, 1024, 1440 and 1920: no letter passes the right edge.
- Real browser at 360, 390, 768, 1024 and 1440: console clean, no sideways scroll, every control 44 px or more.
- `?room=hung` and `?felt=lemon` open the page in that state for screenshots. Press G for the column overlay.
