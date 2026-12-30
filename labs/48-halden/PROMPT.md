# Prompts · Lab 48 Halden

## Minimal

Use the ringing-type skill to make a headline that echoes until a button damps it, on a page that wears one color.

## Recreate

Build a one-page site for Halden, a made-up maker of one-inch wool felt acoustic panels, felted and cut in Tacoma, Washington, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay.

- Idea: the room wears one color, like Verner Panton's Visiona rooms. Ground, panels, buttons and footer are one felt in three tones with a fine drawn fiber texture. Default Cobalt `#0046cf` with pale ink. Compute the other tones and the ink from the one hex.
- Six felts: Cobalt, Peony `#ff4fa0`, Clover `#00743a`, Lilac `#b79cff`, Lemon `#ffe600`, Oxblood `#80002c`. Picking one unrolls it from the ceiling over the whole page, with a visible roll of felt on the moving edge.
- Faces: Anybody (variable `wdth` and `wght`) for display, Inter for body.
- Hero: "Hear yourself think." across the full width, two lines on a desk and three on a phone. Every letter's weight and width ride a travelling wave, with three ghost copies fading by `exp(-6.91 * 0.09k / rt)`.
- "Six panels up" drops six panels, true 1 by 2 shape, behind the headline: six across on a desk, sideways and two by three on tablet and phone. Each letter goes quiet when the panel under it lands, and the echo counts from 1.1 to 0.4 seconds. "Bare walls" lifts them.
- "Clap once" plays a clap made with Web Audio: noise through a convolver with a made-up impulse response, 1.1 s bare and 0.4 s with panels up. The headline rings outward from the button. Sound only ever plays on that click.
- Under the hero, a rail of the six felts lined up with the six panels.
- Sections: the six felts as full-height color fields where the chosen one grows; one panel at $189 beside six at $1,040, same scale, prices set across them; three rooms as floor plans at one scale (home office 12 by 14 ft, podcast closet 6 by 8 ft, twelve-seat café 18 by 30 ft) with panel counts (6, 4, 26) and echo bars (1.1 to 0.4 s, 0.7 to 0.25 s, 1.8 to 0.45 s); the showroom, hours and a free swatch envelope under "Felted and cut in Tacoma." set to fill the width.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Reduced motion: no loop, no drop, no unroll, and every control still works. Pause the loop off screen. Controls 44 px or more.

## Remix

Keep the mechanism (letters on a variable font riding one wave, ghost copies that fade by a decay you control with one number, one hex that dresses the whole page), and change the subject. Ideas: a radio station whose call sign drifts off frequency until you tune it in; a drum maker where each shell color fills the page and the headline takes the hit; a gym where the headline pounds with the bass until you press "Cool down". Pick a new made-up brand with its own colors and a different variable face with `wdth` and `wght` axes. One ringing headline, everything else still.
