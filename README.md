# EVA Type

![EVA Type title card: "NEON GENESIS / EVA TYPE / EPISODE:1 / NINE DISPLAY FONTS"](docs/hero.png)

Nine free display fonts for the English lettering of *Neon Genesis Evangelion*: the stacked title cards, episode labels, the logo, the countdown timer and the MAGI screens. One stylesheet loads them and adds the softness, glow, color fringe and grain of a 1995 broadcast as CSS classes, so the text stays selectable and readable by screen readers.

Try them at **[evatype.dev](https://evatype.dev)**.

<p>
  <a href="https://github.com/acheong08/evatype/releases/latest/download/EVA-Type-Web.zip"><img alt="Download for web: WOFF2 and CSS" src="https://img.shields.io/badge/Download-Web%20%C2%B7%20WOFF2%20%2B%20CSS-ff5b1a?style=for-the-badge"></a>
  <a href="https://github.com/acheong08/evatype/releases/latest/download/EVA-Type-Desktop.zip"><img alt="Download for desktop: TTF" src="https://img.shields.io/badge/Download-Desktop%20%C2%B7%20TTF-efe8ec?style=for-the-badge"></a>
</p>

## Use on a website

Link the hosted stylesheet:

```html
<link rel="stylesheet" href="https://evatype.dev/v1/eva.css">
```

Then add classes. Fonts and effects are separate classes, so any combination works:

```html
<div class="eva-screen eva-red eva-grain">
  <h1 class="eva-genesis eva-tv">EVANGELION</h1>
  <p class="eva-relay eva-glow-80">MAGI / 03</p>
</div>
```

![The effects lab on evatype.dev, set to Monitor / Red](docs/effects.png)

| | Classes |
|---|---|
| Fonts | `eva-genesis` `eva-episode` `eva-eyecatch` `eva-finale` `eva-rebuild` `eva-opening` `eva-countdown` `eva-monolith` `eva-relay` |
| Prints | `eva-ivory` (default) `eva-pearl` `eva-violet` `eva-silver` `eva-red`. Each sets the text color. |
| Effects | `eva-soft` `eva-glow` `eva-fringe` `eva-grain`, or `eva-tv` for soft, glow and fringe together |
| Amounts | Append 0 to 100 in steps of 10, as in `eva-glow-80`. For other values set `--eva-soft`, `--eva-glow`, `--eva-fringe` or `--eva-grain` to a number from 0 to 1. |
| Panels | `eva-screen` fills the print's black, `eva-live` moves the grain, `eva-fixed` sizes the effects for a 1440 × 1080 frame instead of the font size |

Put `eva-grain` on a container: on the text itself, the softness would blur its own grain. The effects use `@property` and space-separated `rgb()`, supported in Chrome, Edge, Safari 16.4+ and Firefox 128+. Keep them for display sizes; body text is hard to read through them.

Without the classes, the fonts work like any other: `font-family: 'EVA Genesis', serif; font-weight: 400;`. To self-host, unzip the web download and keep `eva.css` next to the WOFF2 files.

## The fonts

![Specimens of EVA Genesis, Episode and Eyecatch](docs/fonts.png)

| Font | Use | Notes |
|---|---|---|
| EVA Genesis | TV masthead | Heavy verticals, fine horizontal serifs, shortened descenders |
| EVA Episode | Episode label | Flag-shaped numeral 1 |
| EVA Eyecatch | Title under the episode number | Narrower sans |
| EVA Finale | Sentence-case episode titles | Condensed serif |
| EVA Rebuild | Film titles | Extra-narrow serif with a sans 1, colon and period |
| EVA Opening | Logo | Wide capitals, crossbarless A; lowercase sets as capitals |
| EVA Countdown | Timers | Fixed-width seven-segment digits, narrow sans letters |
| EVA Monolith | "SOUND ONLY" screens | Outline capitals, slashed zero, broad 1; lowercase sets as capitals |
| EVA Relay | Interface labels | Wide, squared lettering |

Each font covers printable ASCII and common typographic punctuation. There are no Japanese characters and no accented letters.

On macOS, open the TTF files from the desktop download and choose Install in Font Book. On Windows, select them, right-click and choose Install.

## Building

The fonts are drawn in Python from the OFL masters in `sources/` and the outlines in `lettering.py`.

```sh
pip install -r requirements.txt
python build.py      # writes EVA-Type/Desktop/*.ttf and EVA-Type/Web/*.woff2
python package.py    # validates the fonts, writes EVA-Type/Web/eva.css and dist/*.zip
```

`webcss.py` generates the utility classes in `eva.css`. To preview the site, install [Gozer](https://github.com/dannyvankooten/gozer), copy `EVA-Type/Web` to `site/public/v1`, and run `gozer serve` in `site/`.

## Releases and hosting

Publishing a GitHub release runs [`.github/workflows/release.yml`](.github/workflows/release.yml). It builds and validates the fonts, attaches `EVA-Type-Web.zip`, `EVA-Type-Desktop.zip` and `EVA-Type.zip` to the release, and builds the site with the fonts in `/v1/`.

To also deploy to Cloudflare R2, set the repository variable `R2_BUCKET` and the secrets `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID` and `R2_SECRET_ACCESS_KEY` (an R2 API token with Object Read & Write). The deploy job uploads the site and sets cache headers. Three settings live in the Cloudflare dashboard:

- In the bucket's Settings, add evatype.dev as a custom domain and add a CORS policy allowing `GET` and `HEAD` from any origin (`[{"AllowedOrigins":["*"],"AllowedMethods":["GET","HEAD"]}]`).
- R2 doesn't serve `index.html` for `/`. In the evatype.dev zone, add a URL rewrite rule: when the path equals `/`, rewrite the path to `/index.html`.
- Other sites load the fonts cross-origin, and Cloudflare's cache can store a response without the CORS header and serve it to every site. In the evatype.dev zone, add a response header transform rule: when the path starts with `/v1/`, set `Access-Control-Allow-Origin: *`.

## License

The fonts are under the [SIL Open Font License 1.1](https://openfontlicense.org/); each download includes the license files. Genesis and Opening adapt Besley; Episode, Eyecatch, Countdown and Monolith adapt Arimo; Finale and Rebuild adapt Tinos; Relay adapts Michroma. Lettering reference: [Fonts In Use](https://fontsinuse.com/uses/28760/neon-genesis-evangelion).

EVA Type is an unofficial fan project. It contains no production fonts or screen captures and isn't affiliated with khara or Gainax. The font license doesn't grant rights to the series name or artwork.
