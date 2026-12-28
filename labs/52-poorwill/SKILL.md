---
name: split-flap-drum
description: Build a split-flap board in HTML and CSS where every cell turns forward through an ordered drum of characters to reach its target, one flap at a time, and pair it with a page whose color is the hour. The board runs edge to edge, its rows are buttons, and picking one flips the big words and rewrites every hour further down. Below it the page is a stack of flat color bands from night to sunrise, with a header clock that runs as you scroll and one passage where the words hold still while the sky slides behind them. Use when a brand lives on a schedule or a list that changes (trains, ferries, a kitchen pass, a tasting flight, a gig rota) and the page needs one moment worth recording.
---

# Split-flap drum

## The brand (Lab 52, Poorwill)

- **Poorwill** runs overnight sleeper trains out of Oakland and Los Angeles. Doors close around ten. Breakfast comes to your door an hour before arrival. The train drives slow on purpose and waits on a siding outside town, so nobody is woken at four. Named for the western bird that sleeps through cold nights.
- **Customer:** someone who would otherwise take the 6 a.m. flight to a morning meeting, and couples going away for the weekend who want the trip to count as a night out.
- **Products and prices:** Roomette, one person, $219. Cabin for two, own washroom and shower, $389. Same price on every route, one way, tax in. Hold a berth online and pay when you board. Desk (510) 555-0142, 9 to 9.
- **Rooms:** Roomette 6 ft 8 by 3 ft 6 with one bed, 6 ft 4 by 2 ft 6. Cabin 7 ft 6 by 6 ft 6 with a lower berth 6 ft 4 by 3 ft 4 and an upper berth 6 ft 4 by 2 ft 6.
- **Voice:** a night conductor. Calm, dry, exact times. "Past Mount Shasta. You won't see it. You'll be asleep." "We go slow on purpose."

## Where the look comes from

James Turrell's Skyspaces: rooms where you sit and watch a flat field of sky change color at dusk and dawn. And the split-flap departure boards made by Solari of Udine. So the page is the night. Its color is the hour, and scrolling is time passing.

| Hour (the 21:40 to Portland) | Ground | Ink |
|---|---|---|
| 21:40, board and doors | teal night `#00524f` | white |
| 22:30, lights low and berths | `#003f46` | white |
| 04:10, asleep | `#005266` | white |
| On the siding | `#00647a`, `#007e93`, `#14adb4`, `#6fe0dc` | white, white, dark, dark |
| 06:55, the tray | aqua `#6fe0dc` | dark |
| Between | mint `#c8f7e6`, `#f2fbb4`, moon `#fff27a` | none |
| 07:55, arrival, booking, footer | sun `#ffe21a` | dark |

Dark ink is `#002b30`. Flaps are `#00797a` over `#006a6b` with white letters. The place you wake up in is always moon yellow `#fff27a` with dark letters. Antonio 700 for flaps, numerals and headings. Inter for everything else. No radius, no shadow, no gradient.

## The moments

1. **The board.** "Fall asleep in OAKLAND" starts near the left edge, "Wake up in PORTLAND" ends on the right edge. Tonight's four trains sit below it, edge to edge. Pick a train and the yellow word rolls to where you'll wake up. Switch to Los Angeles and the whole board turns over.
2. **The hours follow the pick.** Every numeral and line in the night below is worked out from the picked train.
3. **We go slow on purpose.** The words stop while the sky keeps moving behind them, and their ink turns exactly on the horizon line.

## Use when

- The brand has a schedule, a rota or a short list that changes, and the change itself is the show.
- Short words: up to about 12 characters per field, up to about 40 cells per line on desktop.
- Not for long text, lowercase or anything that updates every second.

## The technique: flaps

1. **The drum.** One string in drum order: `" ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789:.-"`. A cell only turns forward. Characters not on the drum show as blank. The header clock has its own short drum, digits and a colon.
2. **A cell is four halves.** `.t` (top, still), `.b` (bottom, still), `.ft` (top flap, folds down) and `.fb` (bottom flap, unfolds). Each half is `height: 50%; overflow: hidden` and holds a full-height glyph box. The bottom halves shift theirs up by half the height. A hinge line in the ground color crosses the middle.
3. **One step.** To go from `cur` to `next`: put `next` on `.t` and `.fb`, `cur` on `.ft` and `.b`. Animate `.ft` to `rotateX(-90deg)` over 55 percent of the step and `.fb` from `rotateX(90deg)` over the second half. Both hold their end pose (`fill: forwards` and `both`) until the step settles, then every half gets `next` and the held flaps are canceled. Without the hold, the folded flap springs back with the old letter on it.
4. **Turn until there.** Each cell keeps `cur`, `target` and `running`. A turning cell that gets a new target simply stops at the new one, so rapid clicks never leave a wrong letter.
5. **Keep time.** Each cell also keeps `due`, when its next flap should fall. A slow machine that is behind skips that many flaps, never past the target, so the board always settles on time.
6. **No dead flaps.** A cell with a letter gets the class `lit` and a tile color. A blank has no tile, so words read as solid blocks and the rest is plain night.
7. **Stagger.** 22 to 30 ms per cell, rows 140 ms apart, fields inside a row a little later each. 46 ms per flap.
8. **Size from the page.** Script sets `--c`, the cell width. Headline: 13 cells wide with 11 used, leaving two for the label (11 on a phone, label above). Board from 760 px: one line. Under 760 px: two lines per train.
9. **Rows are buttons.** `<button aria-pressed>` with an `aria-label` that reads the whole line. The flaps are `aria-hidden`. The real headline is a visually hidden `<h1 aria-live="polite">`. The focus ring is drawn on top of the flaps.

## The technique: the sky

1. **Bands.** Every section and strip is a `.band` with one flat `--g` and a class, `dark` or `light`. The class alone decides the ink. Color never fades, so there is no in-between moment to fail contrast.
2. **Numerals on the horizon.** Antonio's capitals are 0.86 em tall. `line-height: 1.016; margin-top: -0.156em` makes the box exactly cap height, so digits stand on one band's bottom edge or hang from the next one's top.
3. **Hours from the timetable.** Only departure and arrival are stored. Lights go low 50 minutes after departure. The tray comes 60 minutes before arrival. 04:10 is on every route. The lounge line changes if lights go low close to midnight or after it. Mount Shasta, "four in the morning" and "since six" are only said about Portland.
4. **The clock.** Each section holds a start and end time. Inside most it is one hour. Between them, and along the siding, the clock runs with the scroll in five minute steps. The header takes the ground and ink of the band under it.
5. **Words that hold still.** Four bands sit in one track. Each has `overflow: clip` and its own copy of the words in its own ink, inside a box as tall as the whole track with a sticky child. All copies land on the same spot, so each band shows its slice. Copies after the first are `aria-hidden`.
6. **Berths to scale.** `--ft` is one foot in page width. Every rectangle is feet times `--ft`, so both rooms share one scale.
7. **Reduced motion.** Flaps land at once. The siding words do not stick and its bands get short.

## Rules

- Uppercase only inside the flaps. Everything else is sentence case.
- No drawn trains, tickets, stations or people. The berths are flat areas at true size, nothing more.
- Every word on the board, in the hours and in the form comes from one timetable, so they always agree.
- The form says before and after the button that nothing is charged. The small board beside it reads OPEN, then HELD. Any change turns it back to OPEN. After six, Pacific time, tonight is no longer offered.

## Checks

- Real browser at 1920, 1440, 1280, 1024, 844 by 390, 768, 700, 390 and 360: console clean, no sideways scroll, controls at least 44 px.
- Load: the board settles on OAKLAND, PORTLAND and the four Oakland trains in about 2.7 seconds.
- Click the 22:50: the word rolls to RENO, and the hours below read 22:50, 23:40, 04:10, 05:45, 06:45.
- Pick the 23:40 from Los Angeles: lights low reads 00:30 and says the lounge car closed at midnight.
- Click Oakland, Los Angeles, Oakland and two rows within a second: the board settles on the last choice with no stray letters and no blank tile left lit.
- Contrast on every text node: at least 4.5:1, or 3:1 for large type.
- Keyboard: every train, night and berth can be picked and the hold sent without a mouse.
- G shows the 12 columns.
