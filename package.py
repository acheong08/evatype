from build import *
import base64, html, zipfile, shutil
import ots
import webcss
import uharfbuzz as hb
from io import BytesIO

licenses=[]
for n in sorted({face.master for face in FACES}):
    text=(SOURCES/f'{n}-OFL.txt').read_text()
    if n=='Arimo': text=load('Arimo',700)['name'].getDebugName(0)+'\n'+text
    (OUT/'Licenses'/f'{n}-OFL.txt').write_text(text)
    licenses.append(text.split('\n\n')[0])
credit='Copyright 2026 EVA Type Project contributors.\n'+'\n'.join(licenses)+'\n\n'+text.split('\n\n',1)[1]
(OUT/'Licenses'/'EVA-Type-OFL.txt').write_text(credit)
css=''; data=''
for face in FACES:
    stem='EVA-'+face.name
    ttf=OUT/'Desktop'/f'{stem}.ttf'
    web=OUT/'Web'/f'{stem}.woff2'
    for path in (ttf,web):
        ots.sanitize(str(path),check=True,capture_output=True)
        f=TTFont(path,checkChecksums=2)
        assert f['name'].getDebugName(1)=='EVA '+face.name
        assert all(i in f.getBestCmap() for i in range(32,127))
        for g in f.getGlyphOrder():
            glyph=f['glyf'][g]
            if g!='space': assert glyph.numberOfContours>0,(stem,g)
        f.flavor=None;buf=BytesIO();f.save(buf)
        hbfont=hb.Font(hb.Face(buf.getvalue()));b=hb.Buffer();b.add_str(' '.join(map(chr,range(32,127))));b.guess_segment_properties();hb.shape(hbfont,b)
        assert all(g.codepoint!=0 for g in b.glyph_infos) and all(p.x_advance>0 for p in b.glyph_positions)
    rule="@font-face{font-family:'EVA "+face.name+"';src:url('"+web.name+"') format('woff2');font-style:normal;font-weight:400;font-display:swap}\n"
    css+=rule;data+=rule.replace(web.name,'data:font/woff2;base64,'+base64.b64encode(web.read_bytes()).decode('ascii'))
(OUT/'Web'/'eva.css').write_text(css+webcss.utilities([(face.name,face.master) for face in FACES]))
print('Validated 18 files and wrote Web/eva.css.')
if (ROOT/'specimen.html').is_file():
    (OUT/'Title-Cards.html').write_text((ROOT/'specimen.html').read_text().replace('/* WEBFONTS */',data).replace('<!-- CREDITS -->',html.escape(credit)))
    print('Built the standalone editor.')

# Release archives: everything, desktop fonts only, and web fonts with CSS.
BUNDLES={'EVA-Type.zip':('',),
         'EVA-Type-Desktop.zip':('Desktop/','Licenses/','README.txt','Title-Cards.html','TV-Print.png'),
         'EVA-Type-Web.zip':('Web/','Licenses/','README.txt')}
if __name__=='__main__' and (OUT/'README.txt').is_file():
    DIST=ROOT/'dist'; DIST.mkdir(exist_ok=True)
    for archive,parts in BUNDLES.items():
        with zipfile.ZipFile(DIST/archive,'w',compression=zipfile.ZIP_DEFLATED) as z:
            for p in sorted(OUT.rglob('*')):
                rel=p.relative_to(OUT).as_posix()
                if p.is_file() and not p.name.startswith('.') and rel.startswith(parts):z.write(p,p.relative_to(ROOT))
        with zipfile.ZipFile(DIST/archive) as z: assert z.testzip() is None;print(archive,len(z.namelist()),'files')
