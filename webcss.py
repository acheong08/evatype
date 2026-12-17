"""Write Web/eva.css: @font-face rules plus utility classes for the TV print look.

The effects mirror expose() in the Title-Cards editor. Lengths are in pixels
of its 1440 x 1080 frame, multiplied by --eva-unit.
"""
from urllib.parse import quote

GENERIC = {'Besley': 'serif', 'Tinos': 'serif'}

# Print: (ink, ground), the "white" and "black" of each stock in the editor.
PRINTS = {'pearl': ((245,245,250),(2,3,1)), 'ivory': ((239,232,236),(4,3,3)),
          'violet': ((226,220,238),(10,6,17)), 'silver': ((214,216,221),(2,3,4)),
          'red': ((252,52,35),(12,2,3)), 'amber': ((255,113,61),(27,11,6))}
DEFAULTS = {'soft': .49, 'glow': .47, 'fringe': .43, 'grain': .38}
STEPS = range(0, 101, 10)

# The editor weights the halo by channel and draws each fringe in one channel.
HALO, RED, BLUE = (.89,.39,.62), (.47,0,0), (0,0,.5)


def mix(ink, ground, k):
    return ' '.join(str(round(g+(i-g)*w)) for i, g, w in zip(ink, ground, k))


def noise(width, height, frequency, seed):
    # sRGB interpolation keeps the noise centred on mid-grey; the matrix
    # stretches its contrast to a standard deviation of about 30%.
    m = '3 0 0 0 -1 '*3 + '0 0 0 0 1'
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' width='{width}' height='{height}'>"
           f"<filter id='n' color-interpolation-filters='sRGB'><feTurbulence type='fractalNoise' "
           f"baseFrequency='{frequency}' numOctaves='2' seed='{seed}' stitchTiles='stitch'/>"
           f"<feColorMatrix values='{m}'/></filter>"
           f"<rect width='{width}' height='{height}' filter='url(#n)'/></svg>")
    return 'url("data:image/svg+xml,' + quote(svg, safe=" '=/:.,()-") + '")'


def classes(effect):
    return [f'.eva-{effect}'] + [f'.eva-{effect}-{n}' for n in STEPS]


def utilities(faces):
    """faces: (name, master) pairs."""
    out = ['', '/* Fonts */']
    for name, master in faces:
        out.append(f".eva-{name.lower()}{{font-family:'EVA {name}',{GENERIC.get(master,'sans-serif')};"
                   "font-weight:400;font-style:normal;font-kerning:normal}")

    out += ['', '/* Prints. Each sets the text color; .eva-screen adds the background. */',
            ':root{--eva-unit:calc(1em / 187);' + ''.join(f'--eva-{k}:{v};' for k, v in DEFAULTS.items()) + '}']
    for name, (ink, ground) in PRINTS.items():
        selector = (':root,' if name == 'ivory' else '') + f'.eva-{name}'
        out.append(f'{selector}{{--eva-ink:{mix(ink,ground,(1,1,1))};--eva-ground:{mix(ink,ground,(0,0,0))};'
                   f'--eva-tint-glow:{mix(ink,ground,HALO)};--eva-tint-red:{mix(ink,ground,RED)};'
                   f'--eva-tint-blue:{mix(ink,ground,BLUE)}}}')
    out.append('.' + ',.'.join(f'eva-{n}' for n in PRINTS) + '{color:rgb(var(--eva-ink))}')
    out.append('.eva-screen{background-color:rgb(var(--eva-ground));color:rgb(var(--eva-ink))}')

    out += ['', '/* Amounts: eva-glow-80 turns glow on at 80. Unnumbered classes use the',
            '   inherited --eva-soft, --eva-glow, --eva-fringe and --eva-grain (0 to 1). */']
    for effect in DEFAULTS:
        for n in STEPS:
            out.append(f'.eva-{effect}-{n}{{--eva-{effect}:{n/100:g}}}')

    soft, glow, fringe = classes('soft') + ['.eva-tv'], classes('glow') + ['.eva-tv'], classes('fringe') + ['.eva-tv']
    out += ['', '/* Softness defocuses the letters and their shadows together. */',
            ','.join(soft) + '{filter:blur(calc(var(--eva-soft) * 4.65 * var(--eva-unit)))}',
            '',
            '/* Glow and fringe share text-shadow, so each class fills its own slot.',
            '   Slots do not inherit: a child with eva-glow under an eva-fringe parent',
            '   gets glow only. */']
    for slot in ('fringe-r', 'fringe-b', 'halo', 'halo-core'):
        out.append(f"@property --eva-{slot}{{syntax:'*';inherits:false}}")
    out += [','.join(dict.fromkeys(glow + fringe)) + '{text-shadow:'
            'var(--eva-fringe-r,0 0 transparent),var(--eva-fringe-b,0 0 transparent),'
            'var(--eva-halo,0 0 transparent),var(--eva-halo-core,0 0 transparent)}',
            ','.join(fringe) + '{'
            '--eva-fringe-r:calc(var(--eva-fringe) * -3.8 * var(--eva-unit)) 0 0 rgb(var(--eva-tint-red));'
            '--eva-fringe-b:calc(var(--eva-fringe) * 3.8 * var(--eva-unit)) 0 0 rgb(var(--eva-tint-blue))}',
            ','.join(glow) + '{'
            '--eva-halo:0 0 calc(20 * var(--eva-unit)) rgb(var(--eva-tint-glow) / var(--eva-glow));'
            '--eva-halo-core:0 0 calc(6 * var(--eva-unit)) rgb(var(--eva-tint-glow) / calc(var(--eva-glow) * .5))}']

    out += ['', '/* LED display: use eva-led on the panel and eva-segments on its digits.',
            '   data-off can supply a different unlit pattern, e.g. 88:88. */',
            '.eva-led{filter:blur(.0042em) drop-shadow(0 0 .018em rgb(var(--eva-tint-glow) / .42))'
            ' drop-shadow(0 0 .061em rgb(var(--eva-tint-glow) / .3))}',
            ".eva-segments{display:inline-block;position:relative;font-family:'EVA Countdown',sans-serif;"
            'font-weight:400;font-style:normal;white-space:nowrap;line-height:1}',
            '.eva-segments::before{content:"88:88:88" / "";position:absolute;inset:0;'
            'opacity:var(--eva-dim,.23);pointer-events:none}',
            '.eva-segments[data-off]::before{content:attr(data-off) / ""}',
            '/* 60 ticks, every fifth tick longer. --eva-level is a percentage. */',
            '.eva-meter{display:block;aspect-ratio:960/42;'
            'background:linear-gradient(to right,currentColor var(--eva-level,100%),'
            'color-mix(in srgb,currentColor calc(var(--eva-dim,.23) * 100%),transparent) 0);',
            'mask:repeating-linear-gradient(to right,#000 0 calc(100% / 120),transparent 0 calc(100% / 60))'
            ' 0 0 / 100% 57% no-repeat,'
            'repeating-linear-gradient(to right,#000 0 calc(100% / 120),transparent 0 calc(100% / 12))}']

    grain = classes('grain')
    out += ['', '/* Grain covers the element with fine noise and faint row-to-row flicker.',
            '   Put it on a container: a soft or glowing element would blur its own grain. */',
            ':where(' + ','.join(grain) + '){position:relative}',
            ','.join(grain) + '{isolation:isolate}',
            ','.join(g + '::after' for g in grain) + "{content:'';position:absolute;inset:0;pointer-events:none;"
            f'background-image:{noise(256,256,".85",7)},{noise(8,512,"0 .45",3)};'
            'background-size:256px 256px,100% 512px;opacity:calc(var(--eva-grain) * .06)}',
            '@keyframes eva-grain{25%{background-position:-91px 47px,0 -173px}'
            '50%{background-position:63px -118px,0 -311px}75%{background-position:-27px 139px,0 -59px}}',
            '.eva-live::after{animation:eva-grain .4s steps(4) infinite}',
            '@media (prefers-reduced-motion:reduce){.eva-live::after{animation:none}}',
            '',
            '/* Scale: effects follow the font size by default (a 187 px font matches the',
            '   editor\'s title line). eva-fixed keeps them at the 1440 px frame\'s pixels. */',
            '.eva-fixed{--eva-unit:1px}']
    return '\n'.join(out) + '\n'
