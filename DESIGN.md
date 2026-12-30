# DESIGN.md · HumanLup Design Lab

## The direction

Two layers.

**The pieces are different from each other.** Every piece is a made-up brand with its own color, its own object and one moment worth recording: a drag, a key, a slider. The older root pieces each have their own pair of Google fonts. Labs use Inter and Instrument Sans, so the object does the talking. The rule is one idea per page, real content (no lorem), and type that does the work instead of pictures.

**The frame is quiet and the same.** The showcase, the social cards and the clip outro are HumanLup's, and they stay plain so the pieces stand out: the piece's own ground and ink, its accent only on the big title, Archivo wide and heavy for the title and the number, Inter for everything else, a thin line and a checker strip. The favicon is a white line mark on `#151515`.

## Color for labs

Cream paper with a rust accent is the most common "an AI made this" look of 2026. It is also what labs drift to when nobody picks a color on purpose. So:

- No cream, beige, tan, brown, rust or orange for a ground, a card or a brand color. `_tools/check.py` fails on it. Real oranges in a produce list are fine.
- Not the next cliche either: a near-black page with one acid accent, or a purple gradient.
- Keep it quiet. White or a very light cool gray is the usual ground, and the color sits in the one object the page is about. At most one full color ground per page. (Changed December 30, 2026: Labs 48 to 53 put full color and giant type in every section, and Lupo called them "really noisy".) The limits are in `RUN.md`.
- Two typefaces in a lab at most: Inter, and Instrument Sans bold for headings.
- Start from something real outside of websites (a building, a film, a textile, a poster, a study) and name it in `SKILL.md`.
- Look at the last four labs below. Do not repeat their layout or their main color. Add your row.

| Lab | Ground it opens on | Where the color comes from |
|---|---|---|
| 48 Halden | Cobalt felt | Verner Panton's one-color textile rooms, 1968 and 1970 |
| 49 Transom | Hot pink wall | Luis Barragán's Casa Gilardi, 1976 |
| 50 Pewter Street | Pewter silver, then the taste of the shot: lemon, cherry pink or violet | Research on color and taste by Charles Spence and others |
| 51 Pomelo Row | Pale yellow-green rind | California citrus crate labels |
| 52 Poorwill | Teal night into a yellow sunrise | James Turrell's Skyspaces and Solari departure boards |
| 53 Mirrell | Lilac, one backdrop per scent | Fashion campaigns shot on one-color paper backdrops |

## Where the tokens live

There is no shared stylesheet. Each place keeps its own.

| What | Where | What is in it |
|---|---|---|
| A piece | `NNN-name/index.html`, in `:root` or the first `<style>` | That piece's colors, fonts, sizes and spacing. |
| A lab (`labs/`, from Lab 48 on) | `labs/NN-name/index.html`, the `@theme` block | Tailwind v4 tokens. A `HUMANLUP` group (frame accent `#2b44c7`) and a `BRAND` group for the made-up brand, plus a 12, 8 and 4 column grid and a G key overlay. |
| The showcase | `showcase/build.py`, the `PIECES` list | Ground, ink and title color for each piece. The build stops if ink is under 7:1 or the title is under 3:1 on the ground. |
| The showcase frame | `showcase/template.html`, the `<style>` block | `--g` ground, `--i` ink, `--a` accent (they ease between pieces), Archivo and Inter, 44 px minimum controls. |
| Social cards | `_social/card.js` | Card layout, 1080 by 1350 and 1600 by 900, Archivo, Inter and JetBrains Mono. Colors come from each job. |
| Clip outro | `_video/stage.html` | The outro, shared by every clip. Change it here once, not per clip. |
| Icons | `favicon.svg`, `favicon.ico`, `apple-touch-icon.png` at the root | The HumanLup mark. |

## Floors every piece keeps

- Body text 4.5:1 on its background, large display text 3:1. Check text that sits on a moving or changing background in every state.
- Focus is always visible, and the ring is readable on whatever it sits on (dark cards included).
- Controls at least 44 px. No sideways scroll at 360 px.
- `prefers-reduced-motion` stops loops and keeps the controls working.
