# Prompts · Lab 53 Mirrell

## Minimal

Use the noise-bloom skill to give each product its own bloom, and morph the hero bloom when someone picks one.

## Recreate

Build a one-page site for Mirrell, a made-up perfume house at 14 Tannery Lane in Savannah, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay.

- Faces: Marcellus for display, Hanken Grotesk for text. Bone `#ebe2d0`, tar ink `#17130f`, soft text `#5c5144`, hairlines `#cdbfa6`, panels `#e2d7c1` and `#f4eee2`. A fixed paper grain over the page.
- Nav: "MIRRELL" in tracked Marcellus, links The five, On skin, Visit and a dark "Order a set" button, grouped in a light pill so they stay readable over the bloom.
- Hero: "One scent, for years." and "Five eaux de parfum, mixed forty bottles at a time on Tannery Lane in Savannah. Most people leave with one and come back for the same one." Five scent buttons with a colored dot. A readout with name, number, "50 ml $148", a one-line description, an On skin switch (First spray, An hour in, By evening) and three notes (Opens on, Turns to, Ends on), the current one highlighted.
- The five: Hot Pavement (bergamot, red poppy, birch tar), Fig Shade (fig leaf, fig milk, cedar), Late Orchard (quince, apricot skin, oakmoss), Cold Iron (juniper, iris, ambrette), Ember Wool (pink pepper, saffron, sandalwood).
- The bloom: a near-black, ruffled five-lobed form on a canvas, built from polar noise, with a tar-brown rim and a heart in the current note's color. It fills the right of the hero on desktop and runs off the edge; on phone it sits above the copy. On load it opens from a bud. Picking a scent blends the radius at each angle into the new shape with a spring that overshoots a little. On skin relaxes the edge and grows the heart.
- Sections: The five as rows with a small bloom each, $148 and "See its shape"; "It changes as it dries. That's the part you keep." in three columns; "Two ways in." with Discovery set $38 and Bottle $148; "Bring a scarf you wear often." with address, hours, phone and a hold-for-pickup form that answers in one line.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Reduced motion: every change paints at once. Controls 44 px or more.

## Remix

Keep the mechanism (a closed outline from stacked polar noise, one parameter set per product, morphs by blending radii with a spring, the same function for hero and thumbnails) and change the subject. Ideas: a tea house where each blend's bloom tightens as it steeps; a natural-wine shop whose bloom for each bottle is redder or paler and more or less ruffled by tannin; a yarn dyer where each colorway is a soft rosette; a coffee roaster whose bloom swells with roast level. Pick a new made-up brand, a new ground and a new display face.
