# Prompts · Lab 53 Mirrell

## Minimal

Use the noise-bloom skill to give each product its own bloom and its own flat backdrop, and flood the page from the heart of the flower when someone picks one.

## Recreate

Build a one-page site for Mirrell, a made-up perfume house at 14 Tannery Lane in Savannah, as one HTML file with no build step: Tailwind v4 browser build, Lucide icons, Motion, a 12-column grid (8 on tablet, 4 on phone) with a G key that toggles a column overlay.

- Idea: a fashion campaign. One black silhouette against seamless paper of one saturated color. No cream, tan, brown or orange, no grain, no shadows.
- Faces: Marcellus for display, Inter for text. Ink is `#0b0a10` or white, worked out from the ground.
- Color: a backdrop per scent, with a lighter tone for First spray and a darker one for By evening. Hot Pavement lilac `#b391ff`, Fig Shade green `#26c766`, Late Orchard pink `#ff6db3`, Cold Iron ice blue `#8cdcff`, Ember Wool crimson `#cb0c38`. Each has a deep shade for the petal rim and a heart color for each note.
- The five: Hot Pavement (bergamot, red poppy, birch tar), Fig Shade (fig leaf, fig milk, cedar), Late Orchard (quince, apricot skin, oakmoss), Cold Iron (juniper, iris, ambrette), Ember Wool (pink pepper, saffron, sandalwood).
- Hero: "One scent, for years." very large, running into the bloom. Letters are ink on the ground and turn ground-colored where petals cover them. The petal edge is smooth where it crosses type, so each letter is cut once. Nav in the left half: MIRRELL, The five, On skin, Visit, Hold a set. A readout with name, "50 ml, $148", one line about the scent, an On skin switch (First spray, An hour in, By evening) and "Opens on, turns to, ends on". A full-width picker of five color blocks along the bottom, vertical strips on a phone.
- The bloom: a near-black, ruffled form on a canvas, built from polar noise, cropped like a poster. On load it opens from a bud.
- The flood: a pick sends the new color out of the heart, over the petals and across the page, in the outline of the new flower, while the petals spring into shape. Text changes ink as the front reaches it. Quick picks stack as rings and never throw.
- Sections: "The five. No sixth." then a full-bleed sheet per scent with the notes set huge and the bloom cropped a different way each time. "It changes as it dries. That's the part you keep." over three full-width bands in the heart's three colors, with the note of each hour as a word that gets smaller, and no flower. The set $38 and The bottle $148 as two full halves with giant prices. "Bring a scarf you wear often." on a field of the heart color, with address, hours, phone and a one-sentence hold form that writes a note to read by phone. Say the shop doesn't have it until they call. Everything is picked up and paid for at the shop; nothing ships.
- Footer: only "Built by Lupo" linked to https://humanlup.com.
- Reduced motion: every change paints at once. Controls 44 px or more. Small text never sits on the petals.

## Remix

Keep the mechanism (a closed outline from stacked polar noise, one parameter set per product, morphs by blending radii with a spring, a flood in the flower's own outline) and change the subject. Ideas: a tea house where each blend's bloom tightens as it steeps; a natural-wine shop whose bloom for each bottle is redder or paler and more or less ruffled by tannin; a yarn dyer where each colorway is a soft rosette; a coffee roaster whose bloom swells with roast level. Pick a new made-up brand, new backdrops and a new display face.
