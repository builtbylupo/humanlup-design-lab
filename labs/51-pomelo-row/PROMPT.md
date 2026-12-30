# Prompts · Lab 51 Pomelo Row

## Minimal

Use the season-quilt skill to turn a list of seasonal items into a full-bleed quilt of flat color that reflows as you slide through the year.

## Recreate

Build a one-page site for Pomelo Row, a made-up weekly produce box from San Diego County that packs only what is in season, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay.

- Direction: the board is the orchard. Take the attitude of 1930s citrus crate labels, flat loud color you can spot across a market. No aging, no drawings, no rounded corners, no shadows, no browns, no orange (Valencias are lime-yellow, tangerines and persimmons coral).
- Color: rind `#ddeb8a` ground, deep leaf `#06291a` ink, pomelo flesh `#ff8fa6` accent, white. Each of the 34 items has its own vivid color. Text on a block is leaf or white, whichever reads better, 4.5 to 1 or more.
- Type: Big Shoulders Display 900 in capitals for everything large, Inter for text.
- Header: flush blocks. Pink name block on the left, ink "Start a box" block on the right.
- Hero: "Only what's in season." on one line, with "A box of San Diego County produce, packed every Thursday with what's in season that week. Slide through the year. The closer to its peak, the bigger the name."
- Month rail: full bleed, sticky for the whole page. Twelve months on ink, the current one on a pink block that slides. A real range input does the work.
- The moment: 34 names fill the window edge to edge as a treemap with a fixed order. The closer to its peak, the bigger the block, with the name stretched to fill it. Out of season it is one thin line of type on the ground, and on a phone it leaves the board. On load the year turns once from January to this month. Dragging the rail or the quilt reflows it with no gap and no overlap. A phone gets its own arrangement: two narrow stacks over one wide one.
- "At the stand in December": centered, then one color panel per status, each a single big sentence with heavy names and light words ("Brussels, Kale and Cilantro are at their peak", "Last call for Pomegranates and Persimmons"). No labels above.
- "How to pick them": up to eight color strips, one open at a time, with Pick set large and Keep and Eat under it.
- "Two sizes. Packed Thursday morning.": Half box $32 and Full box $54, side by side at 32 to 54, each over a stack of color bars showing what goes in this month. Half is six to eight kinds. Full is everything edible in season, up to fourteen. Pressing a button turns the line above it into the confirmation.
- "Thursday, three to seven.": set to the full width on pink, over four uneven panels for the address, porch drop, Saturday hours and phone.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Reduced motion: no intro and no easing. Controls 44 px or more.

## Remix

Keep the mechanism (a fixed-order treemap, sizes driven by where each name sits in a repeating window, type stretched to fill, a readable text twin below) and change the subject. Ideas: a flower farm's cutting calendar by week; a fish counter by season and moon; a café menu through the hours of a day; ski runs by snow depth. Pick a new made-up brand, a different display face and its own palette, and search again for which name goes in which cell.
