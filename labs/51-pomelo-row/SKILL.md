---
name: season-quilt
description: Turn a list of seasonal names into a full-bleed quilt of flat color that reflows as you slide through the year. Each name owns a block; the closer it is to its peak, the bigger the block, with the name stretched to fill it. Out of season it shrinks to one thin line of type. A treemap with a fixed order, so nothing jumps, overlaps or leaves a gap. Use when a brand sells something that comes and goes on a calendar (produce, flowers, fish, menus, tides, opening hours) and the list itself should be the picture.
---

# Season quilt

## The brand (Lab 51, Pomelo Row)

- **Pomelo Row** packs a weekly box of San Diego County produce on Thursday morning with whatever is at its peak that week. If it isn't peaking, it waits. The stand is at 418 Calla Lane, North Park, under the pomelo tree.
- **Customer:** households who love the Saturday markets and can't get to them. They want someone to choose for them and tell them how to pick, keep and eat it.
- **Products and prices:** Half box, $32 a week (six to eight kinds, for two). Full box, $54 a week (ten to fourteen kinds, for four or one serious cook; in the thin months, every kind that is in and more of each). Porch drop $6 south of the 52. Flowers $12 when they're in. Skip any week by Monday noon.
- **Voice:** a grower at the stall. Short, dry, specific. "Eat them in the car." "Wrinkled is ripe." Every item gets Pick, Keep and Eat in one line each.
- **Reference:** California citrus crate labels, 1920s to 1940s: flat, loud blocks made to be spotted across a market. The attitude and the flat color only. No aging, no drawings.
- **Look:** rind `#ddeb8a` for the ground, deep leaf `#06291a` for ink and buttons, pomelo flesh `#ff8fa6` for the mark, the month and the pickup wall, white for the quiet panels. The other 34 colors belong to the produce. Big Shoulders Display, heavy and in capitals, for everything set large. Inter for text. No corners are rounded and nothing has a shadow.
- **The moment:** 34 names fill the window edge to edge. On load the year turns once from January to this month, then rests. Slide the month rail, or pull the quilt itself sideways, and every block swells or shrinks with your hand.

## Use when

- The product changes with a calendar and what's in, what's at its best and what's leaving is the story.
- You want color without photos. The names carry the color, so nothing is drawn.
- Not for lists over about 40, or names longer than about 14 letters.

## The technique

1. **Data.** Each item has `months` (ordered, 1 to 12, may wrap the year), `peak` (a subset), a color and its copy.
2. **Ripeness.** peak 1, in season 0.66, just in 0.46, last call 0.34, out 0. Between months it is blended with smoothstep, so each month holds a moment before the next one arrives.
3. **A fixed shape.** `SHAPES` holds bands of cells, and a cell is a stack of names. Three shapes: 2 bands of 3 cells from 1024 px, 2 by 2 from 640 px, and one wide cell over two narrow ones on a phone. The order never changes; only sizes do. That is what keeps the motion smooth.
4. **The cut.** Every name keeps one thin line (17 px, 14 on a phone). What is left of a cell is shared out by ripeness. Cell widths and band heights are cut the same way, with 34% shared equally first so no cell gets too thin. Each edge is rounded once and used by both neighbors, so there is no gap and no overlap.
5. **Placing the names.** Which name sits in which cell came from a search over all twelve months. It scores: something in season in every cell every month, blocks near the shape of their word, area true to ripeness, and few lookalike colors touching. If you change the list, search again.
6. **Type that fills.** Measure each name on a canvas once per weight (500 to 900). Then the letters are scaled in both directions to fill the block: up to 2.6 times taller than wide, or 2.15 times wider than tall. No layout reads while it moves.
7. **Flat ink.** A name is on the ground or on its own color, never on a half-mix. Each block picks leaf or white text, whichever has more contrast.
8. **Following the hand.** A drag does not jump to the pointer. The quilt runs after it (70 ms time constant), so a tap at the far end of the rail still sweeps. On release it eases to the nearest month.
9. **The rail.** Two copies of the month row, ink underneath and pink on top, with the pink one clipped to the current cell. A real range input sits over them and does the work. It sticks to the top, because every section answers to the month.
10. **The same cut again.** The two boxes are one-cell quilts. The columns split the window 32 to 54, like the prices, and hold what goes in this month: six to eight kinds, and up to fourteen. Flowers never count.
11. **Readable twin.** The quilt is `aria-hidden`. The stand list below says the same month as a description list, the boxes have a hidden sentence each, and a polite live region says the month and the count once it settles.

## The rest of the page

- **At the stand:** centered heading, then one panel per status in the color of an item it holds. Names are set as big as the panel allows. Valencias never set the color of a panel, so no month gets an orange wall. One or two names stretch down the big panel, the way the quilt does.
- **How to pick them:** up to eight color strips. One is open and takes the room the others give up. Shortest peak first, then whatever looks least like the strip before it.
- **Pickup:** the hours set to the full width on pink, then four uneven panels: address, porch, Saturday, phone.

## Rules

- No browns. One real orange (Valencias); tangerines and persimmons lean coral, navels lean lemon.
- Every color carries leaf or white text at 4.5 to 1 or better.
- Reduced motion: no intro, no easing. The month lands at once and every control still works.
- The intro plays once and never loops. Nothing moves at rest.

## Checks

- Paint the year in quarter-month steps at 1920, 1440, 1024, 768, 640, 390 and 360 wide. Count pixels covered twice (0), pixels covered by nothing (0), names wider than their block (0) and the lowest text contrast (4.75).
- Slide from December to August: the live region stays quiet until release, then reads "August. 19 kinds at the stand. 17 at their peak, 1 just in and 1 on last call."
- On the rail, arrows move one month, Page Up and Page Down three, Home and End go to January and December.
- G shows the column grid. `?m=8&still` opens on August with no intro.
