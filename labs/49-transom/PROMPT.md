# Prompts · Lab 49 Transom

## Minimal

Use the roller-reveal skill to turn a sentence about a room into one paint color, roll it onto the hero wall, and let the visitor drag the sun across it.

## Recreate

Build a one-page site for Transom, a made-up paint maker in Providence, Rhode Island that mixes one color from a sentence about your room, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay. The reference is Luis Barragán's Casa Gilardi: flat walls of hot color, changed all day by the sun.

- Type: Instrument Sans bold from Google Fonts, using its width axis from 75 to 100, for display. Inter for body.
- Color: none fixed. The mixed color gives every ground, button and rule as strong tints and deep shades in OKLCH. No tan, clay or brown.
- Hero: a full-bleed seamless wall on a canvas with "Paint is only half of it." condensed across the full width and "The other half is light." under it, getting wider as the sun drops. Below, a deep floor band with a large text field holding "Southwest kitchen, terracotta floor, loud dinners with friends.", a "Mix it" button, three example rooms as buttons, and the result: a flat swatch, Loud Fuchsia, its number, how much light it bounces back, one reason, and "Sample, $9" and "Gallon, $72".
- The moment: a time slider from 6 am to 8 pm along the bottom of the wall, with a pill that shows the hour between two chevrons and a thicker rail for the hours this room gets direct sun. A hard-edged slanted patch in three panes travels, stretches and warms as you drag. It follows a real sun position and the way the room faces. The name never changes.
- The roll: each new color goes on one pass per grid column, alternating down and up, ragged edges, a wet stripe that dries over 1.5 s.
- The mix: words nudge lightness, chroma and hue. Materials pull toward what flatters them (terracotta to pink, oak to blue, brick to green, plants to yellow). No sentence can land in orange, rust, tan or brown: that range bends to coral pink or clear yellow, with a line that says why. Lightness moves until one ink reaches 4.6 to 1 in sun and shade at every hour.
- Sections: "Mixed this week", six full-height walls edge to edge with one band of sun across them, computed from six sentences and picked by click. "We read the room, not a fan deck.", the visitor's own words replayed as slanted before and after rows, ending in the color's name at poster size. If the sentence says nothing about a room, it shows the starting blue and tells the person what to mention. "Live with it for three days first.", the sample patch and the gallon drawn at one scale, with Flat, Eggshell and Satin changing the sunlit patch. "Or come to the counter.", with 61 Fennick Street at poster size switching color inside the light, then hours and phone on plain ground.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Small text stays off the light below the hero. Reduced motion: no roll, no running day. Controls 44 px or more.

## Remix

Keep the mechanism (a sentence becomes one color through readable rules, it is rolled on, then the hour changes how it looks), and change the subject. Ideas: a glaze studio whose tile wall goes from kiln to daylight to candle; a textile dyer whose cloth is seen in shop light and street light; a lipstick maker who shows one shade at noon and at a bar. Pick a new made-up brand with its own rule set, faces and shape of light. One control for the hour, everything else still.
