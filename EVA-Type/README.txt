EVA TYPE   /   English display fonts   /   1.0

Open Title-Cards.html in your browser. It works offline and includes all nine
fonts. Change any line, then choose Save PNG for a 1440 × 1080 image. Scroll
down to pick a type sample and try it with your own words. Switching layouts
replaces the text, so save any card you want to keep first.

THE TV LOOK

The default uses a pinkish white (#EFE8EC) against near-black (#040303).
Try Pearl for a brighter print or Silver for a dimmer one. Softness rounds the
edges. Glow spreads light onto the background. Fringe shifts red and blue in
opposite directions. Grain adds fine variations in brightness. Choose View
clean to compare the same lettering in sharp white on black. Save PNG exports
the current view, including these effects when they are on.

For a similar treatment in a graphics editor, start with the colors above.
At 1440 × 1080, try a 2.3 px Gaussian blur. Put a second copy underneath,
blur it by 10 px and drop its opacity to about 25%. Add a slight red-blue
fringe of about 1 px along the edges and a little monochrome noise last.
Scale the blur radii with the image size. The font files have crisp outlines.

WHAT TO SET

EVA Genesis     Stacked TV masthead. The capitals have heavy verticals and
                fine horizontal serifs. Lowercase descenders are shortened.
EVA Episode     Episode number and label, with a flag-shaped numeral 1.
EVA Eyecatch    A narrower sans for the title below the episode number.
EVA Finale      Condensed serif for sentence-case episode titles.
EVA Rebuild     Extra-narrow serif with a sans 1, colon and period.
EVA Opening     Wide logo capitals with a crossbarless A.
EVA Countdown   Fixed-width seven-segment digits with narrow sans letters.
EVA Monolith    Outline capitals, a slashed zero and a broad numeral 1.
EVA Relay       Wide, squared lettering for interface labels.

Each font includes printable ASCII and selected typographic punctuation.
Opening and Monolith display lowercase input as capitals. These fonts cover
English. They do not include Japanese characters or a full accented alphabet.

INSTALLATION

On macOS, open the TTF files in Desktop and choose Install in Font Book.
On Windows, select the TTF files, right-click and choose Install. Reopen your
design app and search its font menu for EVA. Each family has one style.

For websites, keep Web/eva.css and the WOFF2 files together and link the
CSS from your page. Set a font with a class such as eva-genesis, or with
font-family: 'EVA Genesis', serif; and font-weight: 400. The display weight
is built into each design.

The same file adds the TV look as classes you can combine, as in
<h1 class="eva-genesis eva-glow eva-fringe">. Prints: eva-pearl, eva-ivory,
eva-violet, eva-silver, eva-red. Effects: eva-soft, eva-glow, eva-fringe,
eva-grain, or eva-tv for the first three. Add a number from 0 to 100 in steps
of 10 to set an amount (eva-glow-80), or set --eva-glow and the like to any
value from 0 to 1. eva-screen fills a panel with the print's black. Put
eva-grain on a container rather than on the text, and add eva-live to
animate it. The effects scale with font size; eva-fixed keeps them at the
editor's 1440 px scale. Web/demo.html shows each class in use.

SOURCES AND RIGHTS

This is an unofficial interpretation of English lettering in Neon Genesis
Evangelion and the films. It contains no production fonts or screen captures.
Visual reference: https://fontsinuse.com/uses/28760/neon-genesis-evangelion

Genesis and Opening use original capitals with supporting glyphs adapted
from Besley. Episode, Eyecatch, Countdown and Monolith use Arimo with new
lettering or numerals. Finale and Rebuild adapt Tinos. Relay adapts Michroma.
The source fonts came from https://github.com/google/fonts/tree/main/ofl

The fonts are licensed under the SIL Open Font License 1.1. You may use them
in personal and commercial designs. Keep the copyright notices and licenses
with any copies of the fonts you redistribute. See Licenses for the terms.
The font license does not grant rights to the series name or artwork.
