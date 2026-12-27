# One-off export of the paper model kits (from the PDF generator in /home/claude/dl2) to JSON + face textures for the 3D preview.
import sys, json, os, math, cairosvg
sys.path.insert(0, '/home/claude/dl2')
from kits import KITS, N
from models import face, MAT
OUT = '/home/claude/gh/src/paper3d'
data = {}
for key, fn in KITS.items():
    parts = fn('en'); names_id = [p for p in fn('id')]; out = []
    for i, p in enumerate(parts):
        k = p[0]; lid = names_id[i]
        if k == 'box':
            _, w, d, h, spec, lab = p; q = dict(t='box', w=w, d=d, h=h, n=lab[0], en=lab[1], id=lid[5][1], mat=spec['mat'])
            for which, fw in (('front', w), ('back', w), ('left', d), ('right', d), ('lid', w)):
                fh = d if which == 'lid' else h; s = min(8, 900 / max(fw, fh))
                svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{fw*s:.0f}" height="{fh*s:.0f}" viewBox="0 0 {fw} {fh}">{face(spec, which, fw, fh)}</svg>'
                fnm = f'{key}-{i}-{which}.png'; cairosvg.svg2png(bytestring=svg.encode(), write_to=os.path.join(OUT, fnm)); q[which] = fnm
        elif k == 'pyr':
            _, b, H, spec, lab = p; q = dict(t='pyr', b=b, H=H, n=lab[0], en=lab[1], id=lid[4][1], mat=spec['mat'])
        elif k == 'fru':
            _, R, r, h, spec, lab, opt = p; q = dict(t='fru', R=R, r=r, h=h, n=lab[0], en=lab[1], id=lid[5][1], mat=spec['mat'], pattern=opt.get('pattern'))
        else:
            _, r, spec, lab, opt = p; q = dict(t='disc', r=r, n=lab[0], en=lab[1], id=lid[3][1], mat=spec['mat'])
        out.append(q)
    data[key] = out
json.dump(dict(kits=data, mat=MAT), open(os.path.join(OUT, 'kits.json'), 'w'), indent=1)
print({k: len(v) for k, v in data.items()})
