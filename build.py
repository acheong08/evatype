"""Build the nine display faces from local OFL masters and drawing functions."""
from pathlib import Path
from dataclasses import dataclass
from functools import lru_cache
import string
import numpy as np
import pathops as sk
from fontTools import agl, subset
from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
import lettering as art

ROOT = Path(__file__).resolve().parent
OUT = ROOT/'EVA-Type'
SOURCES = ROOT/'sources'
EXTRA = ' –—‘’“”•…°×÷±−©®™£€¥¢§¶†‡′″‹›«»'
CHARS = ''.join(map(chr,range(32,127))) + EXTRA


@dataclass(frozen=True)
class Face:
    name: str
    master: str
    weight: int
    scale: float
    space: int
    gap: int
    grow: int = 0
    caps: bool = False
    width_class: int = 5


FACES = [Face('Genesis','Besley',730,.735,172,24,width_class=3),
         Face('Episode','Arimo',700,.83,190,42,16,width_class=4),
         Face('Eyecatch','Arimo',700,.673,155,33,22,width_class=3),
         Face('Finale','Tinos',700,.685,153,21,4,width_class=3),
         Face('Rebuild','Tinos',700,.50,126,14,12,width_class=2),
         Face('Opening','Besley',890,1.21,310,31,caps=True,width_class=7),
         Face('Countdown','Arimo',400,.583,149,36,width_class=2),
         Face('Monolith','Arimo',700,1.04,248,56,15,True),
         Face('Relay','Michroma',400,1.02,302,66,43,width_class=7)]


def name(c):
    return agl.UV2AGL.get(ord(c), 'uni%04X'%ord(c))


@lru_cache(None)
def load(file, weight):
    font = TTFont(SOURCES/(file+'.ttf'))
    sub = subset.Subsetter(options=subset.Options(layout_features=[],hinting=False))
    sub.populate(text=CHARS)
    sub.subset(font)
    if 'fvar' in font:
        instantiateVariableFont(font,{'wght':weight},inplace=True)
    return font


def make_glyph(p):
    pen = TTGlyphPen(None)
    if p:
        p = sk.simplify(p, clockwise=True)
        p.draw(Cu2QuPen(pen, .6))
    glyph = pen.glyph()
    glyph.recalcBounds(None)
    return glyph


def from_master(f, c, face):
    glyphs = f.getGlyphSet()
    p = sk.Path()
    glyphs[f.getBestCmap()[ord(c)]].draw(p.getPen(glyphs))
    height = (700-face.grow)/f['glyf']['H'].yMax
    sx = height*face.scale
    if face.name == 'Rebuild' and c.islower(): sx *= 1.19
    if face.name == 'Rebuild' and c.isdigit(): sx *= 1.15
    if face.name == 'Monolith' and c.isdigit(): sx *= 1.2
    if face.name == 'Opening' and c.isdigit(): sx *= 1.1
    p = p.transform(sx,0,0,height,0,face.grow/2)
    if face.name == 'Genesis':
        # Shorten only the part of each curve that falls below the baseline.
        q = sk.Path()
        pen=q.getPen()
        for verb,pts in p.segments:
            getattr(pen,verb)(*(None if pt is None else (pt[0],max(pt[1],pt[1]*.68)) for pt in pts))
        p = q
    if face.grow:
        p = art.add(p,art.stroke(p,face.grow,1))
    return p


def drawings(face):
    n=face.name
    if n in ('Genesis','Opening'):
        w=n=='Opening'
        return {k:p.transform(1.55 if w else 1.008,0,0,1) for k,p in art.roman(w).items()}
    if n=='Countdown': return art.timer()
    if n=='Monolith': return art.monolith()
    if n=='Rebuild': return art.rebuild()
    if n in ('Episode','Eyecatch'):
        sans= {'1':art.path('M0 560Q155 560 165 700H269V0H136V459H0Z'),
                'R':art.cut(art.path('M0 0V700H320 Q524 700 524 504 Q524 381 429 348 C554 305 481 68 552 0H402 C354 78 434 284 286 284H132V0Z'),art.path('M132 400H290 Q386 400 386 493 Q386 583 288 583 H132Z'))}
        if n=='Eyecatch': return {k:v.transform(.82,0,0,1) for k,v in sans.items()}
        return sans
    return {}


def profile(glyph):
    # Sample quadratic outlines on horizontal scanlines, including control-point extrema.
    from fontTools.pens.basePen import BasePen
    edges=[]
    class Lines(BasePen):
        def _moveTo(self,p): self.start=p
        def _lineTo(self,p): edges.append((self._getCurrentPoint(),p))
        def _qCurveToOne(self,p,q):
            r=self._getCurrentPoint()
            a=r
            for i in range(1,11):
                t=i/10
                b=tuple((1-t)**2*x+2*t*(1-t)*y+t*t*z for x,y,z in zip(r,p,q))
                edges.append((a,b)); a=b
        def _closePath(self): self._lineTo(self.start)
    glyph.draw(Lines(None),None)
    lo,hi=np.full(148,1e5),np.full(148,-1e5)
    for (x,y),(u,v) in edges:
        if y>v: x,y,u,v=u,v,x,y
        j=max(0,int(np.ceil((y+248)/8)))
        k=min(len(lo),int(np.floor((v+248)/8))+1)
        if j>=k: continue
        z=x+(np.arange(j,k)*8-248-y)*(u-x)/(v-y or 1)
        lo[j:k]=np.minimum(lo[j:k],z);hi[j:k]=np.maximum(hi[j:k],z)
    return lo,hi


def kerning(face, glyphs, metrics):
    profiles={c:profile(glyphs[name(c)]) for c in string.ascii_letters+',.:-’' if name(c) in glyphs}
    # Allow projecting serifs and diagonal pairs to tuck into adjacent white space.
    rules=[]
    for a,(_,right) in profiles.items():
        for b,(left,_) in profiles.items():
            if not a.isalpha() and not b.isalpha(): continue
            side=metrics[name(a)][0]-glyphs[name(a)].xMax+glyphs[name(b)].xMin
            if side<5: continue
            if a in '.,:' or b in '.,:':
                if not (a in 'TVWYFPr' and b in '.,'): continue
            if a not in 'ATLVWYFPRKXDOQBJZfvywrko’' and b not in 'ATVWYJXOCGQavwyeoug': continue
            diff=metrics[name(a)][0]+left-right
            gap=diff.min()
            for i in (1,2,3,4):
                gap=min(gap, metrics[name(a)][0]+(left[i:]-right[:-i]).min()+i*4,
                             metrics[name(a)][0]+(left[:-i]-right[i:]).min()+i*4)
            if gap>=1000: continue
            target=face.gap*.84
            amount=min(130 if face.name!='Opening' else 180, gap-target)
            factor=.78 if a+b in ('VA','AV','AW','WA','TA','AT','LY','LT','Yo','AY','To','Te','Ta','Ve','Va') else .48
            kern=-round(max(0,amount)*factor)
            if kern<=-5: rules.append(f'pos {name(a)} {name(b)} {kern};')
    if rules: return 'languagesystem DFLT dflt; languagesystem latn dflt; feature kern {\n'+'\n'.join(rules)+'\n} kern;'


def build(face):
    family='EVA '+face.name
    stem=family.replace(' ','-')
    src=load(face.master,face.weight)
    custom=drawings(face)
    glyphs={'.notdef':make_glyph(art.cut(art.box(40,0,440,700),art.box(80,40,400,660)))}
    metrics={'.notdef':(480,40)}
    cmap={}
    for c in CHARS:
        key=c.upper() if face.caps and c in string.ascii_lowercase else c
        if key==' ': key=' '
        if key not in custom and ord(key) not in src.getBestCmap(): continue
        g=name(key)
        cmap[ord(c)]=g
        if g in glyphs: continue
        if key==' ':
            glyphs[g]=make_glyph(None); metrics[g]=(face.space,0); continue
        p=custom[key] if key in custom else from_master(src,key,face)
        if face.name=='Monolith': p=art.stroke(p,19)
        l,_,r,_=p.bounds
        gap=face.gap
        if key.islower() and face.name in ('Finale','Genesis','Rebuild'): gap+=10
        if not key.isalnum(): gap+=22
        if key in 'ilI': gap+=5
        width=round(r-l+gap)
        offset=(width-r-l)/2
        if key.isdigit():
            if face.name=='Countdown': width=454;offset=27
            elif face.name=='Monolith': width=708;offset=(width-r-l)/2
            elif face.name in ('Episode','Eyecatch'):
                width=474 if face.name=='Episode' else 389;offset=(width-r-l)/2
        if face.name=='Countdown' and key==':': width=158;offset=43
        glyph=make_glyph(art.shift(p,offset))
        glyphs[g]=glyph; metrics[g]=(width,glyph.xMin)
    assert all(i in cmap for i in range(32,127))
    fb=FontBuilder(1000,isTTF=True)
    fb.setupGlyphOrder(list(glyphs)); fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs); fb.setupHorizontalMetrics(metrics)
    high=max(g.yMax for g in glyphs.values()); low=min(g.yMin for g in glyphs.values())
    fb.setupHorizontalHeader(ascent=850,descent=-250,lineGap=0)
    credit=src['name'].getDebugName(0)+'\nCopyright 2026 EVA Type Project contributors.'
    fb.setupNameTable({'familyName':family,'styleName':'Regular','uniqueFontIdentifier':'1.000;EVAT;'+stem,
                       'fullName':family,'psName':stem,'version':'Version 1.000','copyright':credit,
                       'description':f'Unofficial English display lettering. Adapted from {face.master} for the EVA Type project.',
                       'licenseDescription':'Licensed under the SIL Open Font License, Version 1.1.',
                       'licenseInfoURL':'https://openfontlicense.org/'})
    fb.setupOS2(version=4,sTypoAscender=850,sTypoDescender=-250,sTypoLineGap=0,usWinAscent=max(high,850),usWinDescent=max(-low,250),
                usWeightClass=face.weight,usWidthClass=face.width_class,fsSelection=192,fsType=0,achVendID='EVAT',
                sxHeight=glyphs[cmap[120]].yMax,sCapHeight=700)
    fb.setupPost(underlinePosition=-115,underlineThickness=45); fb.setupMaxp()
    rules=kerning(face,glyphs,metrics)
    if rules: addOpenTypeFeaturesFromString(fb.font,rules)
    fb.font['head'].created=fb.font['head'].modified=3849984000
    fb.font.recalcTimestamp=False
    fb.save(OUT/'Desktop'/(stem+'.ttf'))
    fb.font.flavor='woff2';fb.save(OUT/'Web'/(stem+'.woff2'))
    print(family,len(cmap),'codepoints,',rules.count('pos ') if rules else 0,'pairs')


if __name__=='__main__':
    import sys
    for folder in ('Desktop','Web','Licenses'): (OUT/folder).mkdir(exist_ok=True,parents=True)
    for face in FACES:
        if not sys.argv[1:] or face.name in sys.argv: build(face)
