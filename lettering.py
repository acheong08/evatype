"""Display lettering. Coordinates run up from the baseline to a 700-unit cap."""
from functools import reduce
import pathops as sk
from fontTools.svgLib.path import parse_path


def path(d):
    p = sk.Path()
    parse_path(d, p.getPen())
    return p


def poly(*pts):
    p = sk.Path()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    p.close()
    return p


def box(x, y, r, t):
    return poly((x, y), (x, t), (r, t), (r, y))


def add(*parts):
    return reduce(lambda a,b: sk.op(a, b, sk.PathOp.UNION), parts)


def cut(a, *parts):
    return sk.op(a, add(*parts), sk.PathOp.DIFFERENCE)


def shift(p, x=0, y=0):
    return p.transform(1, 0, 0, 1, x, y)


def flip(p, w):
    return p.transform(-1, 0, 0, 1, w, 0)


def invert(p):
    return p.transform(1, 0, 0, -1, 0, 700)


def stroke(p, size, join=0):
    a = sk.Path(p)
    a.stroke(size, sk.LineCap.BUTT_CAP, sk.LineJoin(join), 3)
    a.convertConicsToQuads(0.25)
    return sk.simplify(a)


def oval(w, bottom, top, k=.57):
    a, b = w/2, (top-bottom)/2
    y = bottom+b
    p = sk.Path()
    p.moveTo(a, top)
    p.cubicTo(a+a*k, top, w, y+b*k, w, y)
    p.cubicTo(w, y-b*k, a+a*k, bottom, a, bottom)
    p.cubicTo(a-a*k, bottom, 0, y-b*k, 0, y)
    p.cubicTo(0, y+b*k, a-a*k, top, a, top)
    p.close()
    return p


def roman(wide=False):
    # The opening reverses the stress on V and drops A's crossbar.
    t, h = (146, 54) if wide else (130, 46)
    f = {}
    def foot(x, width=t, l=66, r=66):
        return path(f'M{x-l} 0 H{x+width+r} V{h} H{x+width+32} Q{x+width} {h} {x+width} {h+35} H{x} Q{x} {h} {x-32} {h} H{x-l} Z')
    def wedge(x, r, dx, dr, l, end):
        y=h+35
        a,b=x+dx*y,r+dr*y
        return path(f'M{l} 0H{end}V{h}H{r+dr*h+29}Q{r+dr*h} {h} {b} {y}L{b-4} {y+6} H{a+4} L{a} {y} Q{x+dx*h} {h} {x+dx*h-29} {h} H{l}Z')
    def stem(x, width=t, bottom=True, top=True):
        p = box(x, 0, x+width, 700)
        if bottom: p = add(p, foot(x,width))
        if top: p = add(p, invert(foot(x,width)))
        return p
    def arm(w):
        return path(f'M80 0 H{w} L{w+4} 221 H{w-28} C{w-44} 84 {w-69} {h} {w-148} {h} H80 Z')
    bar = path('M120 328 H242 Q292 328 296 223 H326 V484 H296 Q292 376 242 376 H120Z')
    left = stem(69, t, False, False)
    f['E'] = add(left, foot(69), invert(foot(69)), arm(423), invert(arm(415)), bar)
    f['F'] = add(left, foot(69, t, 66, 85), invert(foot(69)), invert(arm(414)), bar)
    f['L'] = add(stem(69), arm(413))
    f['I'] = stem(69)
    f['T'] = add(stem(228-t/2,t,True,False),invert(arm(450)),flip(invert(arm(450)),456))
    f['H'] = add(stem(69),stem(379),box(140,330,440,379))
    f['N'] = add(stem(65,42,True,False),stem(400,42,False,True),
                 box(0,700-h,94,700),poly((65,700),(222 if wide else 185,700),(442,82),(442,-5),(311 if wide else 344,-5),(65,608)))
    f['M'] = add(stem(68,43,True,False),stem(465),box(0,700-h,100,700),
                 poly((68,700),(236,700),(352,256),(471,700),(520,700),(326,0),(257,0),(68,619)))
    a = add(poly((45,0),(240,707),(313,707),(509,0),(362,0),(220,535),(95,0)),
            wedge(45,95,195/707,125/535,0,168),wedge(362,509,-142/535,-196/707,293,555),box(128,202,405,249))
    if wide:
        a = add(poly((25,0),(209,700),(368,700),(550,0),(365,0),(218,578),(68,0)),wedge(25,68,184/700,150/578,0,144),wedge(365,550,-147/578,-182/700,310,572))
        f['V'] = invert(a)
    else:
        f['V'] = invert(add(poly((39,0),(226,704),(305,704),(495,0),(447,0),(309,526),(189,0)),wedge(39,189,187/704,120/526,0,253),wedge(447,495,-138/526,-190/704,381,533)))
    f['A'] = a
    f['W'] = add(invert(wedge(36,180,.198,.198,0,238)),invert(wedge(292,437,.238,.2,246,493)),invert(wedge(640,691,-.219,-.23,576,723)),
                 poly((36,700),(180,700),(276,215),(339,508),(383,490),(275,-5),(199,-5)),
                 poly((292,700),(437,700),(534,215),(640,700),(691,700),(529,-5),(460,-5)))
    f['Y'] = add(invert(wedge(28,176,.392,.405,0,243)),invert(wedge(430,483,-.386,(t-293)/413,352,523)),box(190,0,190+t,285),foot(190),
                 poly((28,700),(176,700),(306,379),(430,700),(483,700),(190+t,287),(190+t,221),(190,221),(190,300)))
    f['X'] = add(wedge(28,82,.581,.581,0,163),wedge(363,516,-.474,-.476,287,555),invert(wedge(31,183,.476,.476,0,253)),invert(wedge(435,489,-.581,-.581,358,531)),
                 poly((31,700),(183,700),(516,0),(363,0)),poly((28,0),(82,0),(489,700),(435,700)))
    f['Z'] = add(arm(433),flip(invert(arm(433)),437),poly((0,0),(0,37),(299,700),(437,700),(437,663),(138,0)))
    def ring(w):
        return cut(oval(w,-13,713),shift(oval(w-2*t,31,669,.66 if wide else .6),t))
    f['O'] = ring(493)
    f['Q'] = add(f['O'],path('M172 15 C235 26 252 -149 399 -149 Q497 -149 511 -17 L486 -12 Q460 -89 398 -49 L291 17 Z'))
    c = path(f'M244 31 C{t+35} 31 {t} 161 {t} 350 C{t} 536 {t+38} 669 244 669 C345 669 389 597 408 480 H442 V703 H415 L384 656 Q328 713 244 713 C103 713 0 565 0 350 C0 135 95 -13 244 -13Z')
    f['C'] = add(c,path('M244 31 C346 31 403 96 422 227 H466 Q432 -13 244 -13Z'))
    f['G'] = add(c,path('M244 31 Q319 31 350 92 L350 294 H474 V77 Q382 -13 244 -13 Z'),
                 box(266,288,516,336),path('M310 293Q350 293 350 255H474Q474 293 511 293V315H310Z'))
    f['D'] = add(stem(68),cut(path('M110 0H228 C412 0 508 109 508 350S410 700 228 700H110Z'),
                       path(f'M{68+t} {h} H228C342 {h} 366 134 366 350S342 {700-h} 228 {700-h} H{68+t}Z')))
    def bowl(y, height, w):
        p = cut(path('M120 310 H268 C412 310 479 387 479 507 C479 636 408 700 260 700 H120Z'),
                path(f'M{68+t} 356 H247 Q340 356 340 508 Q340 654 247 654 H{68+t} Z'))
        return p.transform(w/479,0,0,height/390,0,y-310*height/390)
    f['P'] = add(stem(68),bowl(310,390,479))
    f['B'] = add(stem(68),bowl(337,363,457),bowl(0,384,487))
    f['R'] = add(stem(68),bowl(337,363,472),path('M218 349 C363 349 296 1 422 1 H538 V44 C452 38 481 112 443 225 Q401 358 278 365Z'))
    f['K'] = add(stem(68),invert(wedge(435,494,-274/379,-317/456,337,526)),wedge(390,545,-174/375,-234/464,318,571),poly((161,321),(435,700),(494,700),(177,244)),poly((216,375),(311,464),(545,0),(390,0)))
    f['J'] = add(invert(foot(228)),path(f'M228 700 V162 Q228 33 136 33 Q70 33 65 89 C166 43 189 225 82 225 C-43 225 -17 -13 145 -13 Q{228+t} -13 {228+t} 200 V700Z'))
    f['U'] = add(invert(foot(65)),invert(foot(418,46)),path(f'M65 700 V203 Q65 -13 273 -13 Q464 -13 464 203 V700 H418 V205 Q418 47 288 47 Q{65+t} 47 {65+t} 205 V700 Z'))
    f['S'] = path('M32 0H61L86 50Q145 -13 239 -13 C444 -13 499 295 298 395 L170 459 C37 526 88 670 194 670 C294 670 339 566 349 477 H382 V701 H352 L326 659 Q274 713 191 713 C3 713 -62 425 121 327 L257 257 C402 182 352 31 237 31 C129 31 84 128 65 243 H32 Z')
    if wide:
        f['N'] = add(stem(70,46,True,False),stem(421,46,False,True),box(0,646,92,700),poly((70,700),(287,700),(467,82),(467,0),(254,0),(70,605)))
        f['O'] = cut(oval(505,-11,711,.67),shift(oval(213,39,661,.85),146))
        f['G'] = add(cut(f['O'],box(252.5,-18,545,715)),path('M252.5 711Q348 711 418 660L451 700H479V496H443Q431 661 300 661H252.5Z'),box(252.5,-11,474,39),box(328,0,474,315),box(267,292,516,345))
        f['Q'] = add(f['O'],poly((223,190),(350,190),(522,-119),(386,-119)))
    return f


def timer():
    top = poly((12,700),(386,700),(313,608),(84,608),(12,687))
    left = poly((0,676),(77,591),(77,410),(32,360),(0,397))
    middle = poly((40,350),(84,396),(316,396),(360,350),(316,304),(84,304))
    segments = [top,flip(left,400),invert(flip(left,400)),invert(flip(top,400)),invert(left),left,middle]
    digits = ('abcdef','bc','abdeg','abcdg','bcfg','acdfg','acdefg','abc','abcdefg','abcdfg')
    f = {str(i):add(*(segments[ord(s)-97] for s in pattern)) for i,pattern in enumerate(digits)}
    dot=box(0,0,72,76)
    f.update({':':add(shift(dot,0,154),shift(dot,0,470)),'.':dot,'-':middle})
    return f


def monolith():
    # Wide outer shoulders and a diagonal bridge keep the counter of zero legible.
    outside=path('M0 150 Q0 0 177 0 H401 Q578 0 578 150 V550 Q578 700 401 700 H177 Q0 700 0 550Z')
    inside=path('M191 179 Q191 113 251 113 H327 Q387 113 387 179 V521 Q387 587 327 587 H251 Q191 587 191 521Z')
    return {'0':cut(outside,cut(inside,poly((153,179),(153,59),(440,522),(440,642)))),
            '1':poly((0,593),(205,700),(314,700),(314,0),(107,0),(107,541),(0,541))}


def rebuild():
    return {'1':path('M0 572 Q112 572 120 700 H183 V0 H73 V478 H0 Z'),
            ':':add(box(0,51,46,191),box(0,416,46,556)),'.':box(0,0,47,145)}
