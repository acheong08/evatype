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
shutil.copy(ROOT/'web-demo.html',OUT/'Web'/'demo.html')
(OUT/'Web'/'eva.css').write_text(css+webcss.utilities([(face.name,face.master) for face in FACES]))
(OUT/'Title-Cards.html').write_text((ROOT/'specimen.html').read_text().replace('/* WEBFONTS */',data).replace('<!-- CREDITS -->',html.escape(credit)))
print('Validated 18 files and built the standalone editor.')
if __name__=='__main__' and (OUT/'README.txt').is_file():
    with zipfile.ZipFile('EVA-Type.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
        for p in sorted(OUT.rglob('*')):
            if p.is_file() and not p.name.startswith('.'):z.write(p,p.relative_to(ROOT))
    with zipfile.ZipFile('EVA-Type.zip') as z: assert z.testzip() is None;print(len(z.namelist()),'files packaged')
