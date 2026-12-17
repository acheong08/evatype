# EVA Type

![EVA Type: "NEON GENESIS" in white over "EVA TYPE" in red, with CRT glow](docs/hero.png)

Nine free fonts for the English lettering of Neon Genesis Evangelion, plus `eva.css` for the CRT glow. Inspired by the lettering catalogued on [Fonts In Use](https://fontsinuse.com/uses/28760/neon-genesis-evangelion).

Try them at [evatype.dev](https://evatype.dev).

<p>
  <a href="https://github.com/acheong08/evatype/releases/latest/download/EVA-Type-Web.zip"><img alt="Download for web: WOFF2 and CSS" src="https://img.shields.io/badge/Download-Web%20%C2%B7%20WOFF2%20%2B%20CSS-ff5b1a?style=for-the-badge"></a>
  <a href="https://github.com/acheong08/evatype/releases/latest/download/EVA-Type-Desktop.zip"><img alt="Download for desktop: TTF" src="https://img.shields.io/badge/Download-Desktop%20%C2%B7%20TTF-efe8ec?style=for-the-badge"></a>
</p>

## Use on a website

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

![The effects lab on evatype.dev, set to Monitor red](docs/effects.png)

| | Classes |
|---|---|
| Fonts | `eva-genesis` `eva-episode` `eva-eyecatch` `eva-finale` `eva-rebuild` `eva-opening` `eva-countdown` `eva-monolith` `eva-relay` |
| Prints | `eva-ivory` (default) `eva-pearl` `eva-violet` `eva-silver` `eva-red` `eva-amber`. Each sets the text color. |
| LED | `eva-led` adds glow to the panel. `eva-segments` draws dim `88:88:88` behind the digits (use `data-off="88:88"` for shorter times). `eva-meter` lights a percentage of 60 ticks with `style="--eva-level: 75%"`. |
| Effects | `eva-soft` `eva-glow` `eva-fringe` `eva-grain`, or `eva-tv` for soft, glow and fringe together |
| Amounts | Append 0 to 100 in steps of 10, as in `eva-glow-80`, or use `eva-glow` with `style="--eva-glow: .65"` |
| Other | `eva-screen` fills the print's black, `eva-live` moves the grain, `eva-fixed` sizes the effects for a 1440 × 1080 frame instead of the font size |

## The fonts

The fonts cover English only: ASCII plus curly quotes and dashes.

### EVA Genesis (`eva-genesis`)

Stacked TV masthead, heavy verticals and fine horizontal serifs.

!["NEON GENESIS" set in EVA Genesis](docs/fonts/genesis.png)

### EVA Episode (`eva-episode`)

Episode label, with a flag-shaped 1.

!["EPISODE:01" set in EVA Episode](docs/fonts/episode.png)

### EVA Eyecatch (`eva-eyecatch`)

Narrow sans for the episode title.

!["ANGEL ATTACK" set in EVA Eyecatch](docs/fonts/eyecatch.png)

### EVA Finale (`eva-finale`)

Condensed serif for sentence-case titles.

!["Take care of yourself." set in EVA Finale](docs/fonts/finale.png)

### EVA Rebuild (`eva-rebuild`)

Extra-narrow serif from the films.

!["You are (not) alone." set in EVA Rebuild](docs/fonts/rebuild.png)

### EVA Opening (`eva-opening`)

Logo capitals with a crossbarless A. Lowercase sets as capitals.

!["EVANGELION" set in EVA Opening](docs/fonts/opening.png)

### EVA Countdown (`eva-countdown`)

Seven-segment digits, all the same width.

!["04:59:60" set in EVA Countdown](docs/fonts/countdown.png)

### EVA Monolith (`eva-monolith`)

Outline capitals with a slashed zero. Lowercase sets as capitals.

!["01 SOUND ONLY" set in EVA Monolith](docs/fonts/monolith.png)

### EVA Relay (`eva-relay`)

Wide, squared interface lettering.

!["MAGI / 03" set in EVA Relay](docs/fonts/relay.png)

## Building

```sh
pip install -r requirements.txt
python build.py
python package.py
```

## License

The fonts are under the [SIL Open Font License 1.1](https://openfontlicense.org/). They adapt Besley, Arimo, Tinos and Michroma.

EVA Type is an unofficial fan project and isn't affiliated with khara or Gainax.
