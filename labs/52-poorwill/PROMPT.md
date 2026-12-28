# Prompts · Lab 52 Poorwill

## Minimal

Use the split-flap-drum skill to make a departures board the hero, with a headline that flips to the train you pick and a page whose color moves from night to sunrise as you scroll.

## Recreate

Build a one-page site for Poorwill, a made-up company running overnight sleeper trains out of Oakland and Los Angeles, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay.

- Idea: the page is the night. Its ground is the hour, in flat bands with hard horizons, like a James Turrell Skyspace. Never fade a color, never use a gradient, a radius or a shadow.
- Faces: Antonio 700 for flaps, numerals and headings, Inter for text.
- Colors: teal night `#00524f`, lights low `#003f46`, small hours `#005266`, first light `#00647a`, then `#007e93`, `#14adb4`, aqua `#6fe0dc`, mint `#c8f7e6`, moon `#fff27a`, sun `#ffe21a`. White ink on the dark ones, `#002b30` on the light ones. Flaps `#00797a` over `#006a6b`.
- Header: a moon icon and "Poorwill", a small flap clock that runs from departure to arrival as you scroll, links The night and Berths, a "Book a berth" button. It takes the color of the band under it.
- Hero, edge to edge: "Fall asleep in" beside big white-on-teal flaps reading OAKLAND, "Wake up in" beside moon yellow flaps reading PORTLAND that end on the right edge. Blank cells show no tile. Then "Tonight from" with Oakland and Los Angeles buttons, "Leaves Oakland at 21:40 from platform 2. Off in Portland at 07:55, after coffee.", and four trains as full-width buttons that read time, city, "arrives", time, status. Oakland: 21:40 Portland 07:55 Boarding; 22:15 Los Angeles 07:30 On time; 22:50 Reno 06:45 Last cabin; 23:20 San Diego 09:10 On time. Los Angeles: 21:55 Oakland 07:20 Boarding; 22:30 Tucson 07:45 On time; 23:05 Las Vegas 06:50 On time; 23:40 Flagstaff 08:15 Last cabin.
- The flaps turn forward through the drum `" A to Z, 0 to 9, colon, period, hyphen"`, 46 ms a flap, staggered by cell and row. Hold both folds until the step settles. If the machine runs late, skip flaps.
- Below, one night in huge numerals that stand on or hang from the horizon lines: 21:40 doors close, 22:30 lights low, 04:10 past Mount Shasta, 06:55 a knock and a tray, 07:55 Portland, full width on sun yellow. Picking another train rewrites all of it from its own departure and arrival.
- Inside 22:30, "Two ways to sleep.": both rooms drawn to one scale as flat color areas that run to the page edges. Roomette $219, cabin for two $389, sizes written on the shapes.
- After 04:10, "We go slow on purpose." fills the screen and holds still while bands of brighter sky slide up behind it. The ink flips on the horizon line.
- On the yellow, "Book by six for tonight.": train, seven nights and two berths as full-width cells, then a dark bar with a small flap board that turns from OPEN to HELD. Say that nothing is charged.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Reduced motion: flaps land at once and the words do not stick. Rows and controls 44 px or more.

## Remix

Keep the two mechanisms (cells that turn forward through an ordered drum, with rows as buttons that drive a big flapped headline; and a page that moves through flat bands of time while one line holds still) and change the subject. Ideas: a ferry line whose page goes from harbor to island; a restaurant whose page runs from lunch to last orders; a wine bar whose board turns over to tonight's six pours at five o'clock; a venue whose board flips the next band's name and set time. Pick a new made-up brand with its own palette, flap colors and drum.
