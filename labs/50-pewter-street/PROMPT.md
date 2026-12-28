# Prompts · Lab 50 Pewter Street

## Minimal

Use the pour-stream skill to pour an espresso shot down the hero in the color of how it will taste, then flood the page with the verdict.

## Recreate

Build a one-page site for Pewter Street, a made-up espresso roaster in Worcester, Massachusetts whose bags ship with their recipe and a grind to start from, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay.

- The idea: pour the taste, not the coffee. No brown, cream or orange anywhere. Sour is `#fff157` ground with lemon `#ffe300` liquid and lime only in the shadows. Sweet is hot pink `#ff66a6` with cherry `#e2002e`. Bitter is violet `#5b2bd6` with ink `#1c0a44`. While a new shot pours the ground is pewter `#c6cdd8`. Ink is `#160a2e`.
- Faces: Dela Gothic One for display, Inter for text, nothing under 14 px.
- Hero: "Your third shot is the good one." on three lines in columns 1 to 6, then "Espresso roasted on Pewter Street in Worcester." in the display face. The counter sits straight on the ground in columns 9 to 12, no card: Harbor Blend espresso, its roast date (the last Monday or Thursday at least five days back, Worcester time), "18 g in, 36 g out, 26 to 30 seconds.", Finer and Coarser around a big grind number (starts at 9), "Pull a shot", a three-color key (Sour under 26 s, Sweet 26 to 30 s, Bitter over 30 s) with a marker that runs with the clock, seconds and grams, a verdict, one line of advice, the last three shots and a "Set grind to N" button. The page opens on the third shot: the ground is already hot pink, the log holds shot 1 (grind 11, sour, 21 s) and shot 2 (grind 10, sour, 24.5 s), and the load pours the cherry 28 s shot.
- The pour: a WebGL shader behind the hero. A glossy stream about 150 px wide falls down columns 7 and 8, folds side to side where it lands and fills an edge-to-edge pool. Shot time `28 + (9 - grind) * 3.5` s, stop at 36 g. Every shot after the opening one starts sour; a right one marbles into cherry, a slow one goes on to ink. The stream stays standing when the shot stops, and the next shot pushes its color down. Under 26 s "Sour, N seconds." and go one finer; over 30 s "Bitter, N seconds." and go one coarser; else "That's the one." The verdict's color rises from the pool over the whole hero, and text turns white line by line when the violet passes it.
- Below: "Two coffees, each with its recipe." centered on the last shot's color. Harbor Blend, $21, a full-bleed blueberry field with "18 in, 36 out, 27 seconds at 93°C." across the full width. Kibira, $24, a red currant field with its recipe centered on four lines. "Tell us how it tasted." with three messages, each in its taste color with the name under the quote, and a dark reply overlapping each. A subscription field in the last shot's color with a giant $18 beside "A fresh bag every two weeks." "Or bring your basket to 44 Pewter Street." on the last shot's deep color, with the seven days of the week edge to edge and today marked in Worcester time. Your bag closes the page, with one-time prices totaled and the two-week bag on its own line. Every field has the same glossy rolled lip along its top.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Reduced motion: no pour, everything lands at rest. Without WebGL, the same shapes flat. Controls 44 px or more.

## Remix

Keep the mechanism (a stream timed to a real process, its color traveling down as the process develops, a verdict that floods the page) and change the subject. Ideas: a honey farm whose pour runs from spring to fall harvest; a hot sauce maker whose pour climbs from mild to too much; a paint studio pouring two tints that marble where they land; a syrup maker whose pour thickens as it boils down. Pick a new made-up brand with its own color pairs, its own face, its own curve and its own verdicts.
