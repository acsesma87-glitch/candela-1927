import json, sys, os
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import scenes
import personajes as PJ
from scenes import SVG, defs, AITOR, CANDELA

eng = open(os.path.join(D, 'engine.html')).read()
laika = open(os.path.join(D, 'laika.svgfrag')).read()
eki = open(os.path.join(D, 'eki.svgfrag')).read()
day1 = open(os.path.join(D, 'day1.js')).read() + '\n' + open(os.path.join(D, 'day2.js')).read() + '\n' + open(os.path.join(D, 'day3.js')).read() + '\n' + open(os.path.join(D, 'day4.js')).read() + '\n' + open(os.path.join(D, 'day5.js')).read() + '\n' + open(os.path.join(D, 'day6.js')).read() + '\n' + open(os.path.join(D, 'day7.js')).read() + '\n' + open(os.path.join(D, 'day8.js')).read() + '\n' + open(os.path.join(D, 'day9.js')).read() + '\n' + open(os.path.join(D, 'day10.js')).read() + '\n' + open(os.path.join(D, 'day11.js')).read() + '\n' + open(os.path.join(D, 'day12.js')).read() + '\n' + open(os.path.join(D, 'day13.js')).read() + '\n' + open(os.path.join(D, 'day14.js')).read() + '\n' + open(os.path.join(D, 'day15.js')).read() + '\n' + open(os.path.join(D, 'day16.js')).read() + '\n' + open(os.path.join(D, 'day17.js')).read() + '\n' + open(os.path.join(D, 'day18.js')).read() + '\n' + open(os.path.join(D, 'day19.js')).read() + '\n' + open(os.path.join(D, 'day20.js')).read() + '\n' + open(os.path.join(D, 'day21.js')).read() + '\n' + open(os.path.join(D, 'day22.js')).read() + '\n' + open(os.path.join(D, 'day23.js')).read() + '\n' + open(os.path.join(D, 'day24.js')).read() + '\n' + open(os.path.join(D, 'resumenes.js')).read() + '\n' + open(os.path.join(D, 'corcho.js')).read()

def face(vb, body, bg='#2a2520'):
    x, y, w, h = vb
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}">{defs()}<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/><circle cx="{x+w*.3}" cy="{y+h*.3}" r="{w*.7}" fill="url(#warm)" opacity=".5"/>{body}</svg>'


# ---- tono general: un poco menos de saturación y un poco más de contraste (se aplica a los colores al generar) ----
import re as _re, colorsys as _cs
SAT, CON = .648, 1.242
def _hex(m):
    h=m.group(1)
    if len(h)==3: h=''.join(c*2 for c in h)
    r,g,bb=(int(h[i:i+2],16)/255 for i in (0,2,4))
    hh,l,s=_cs.rgb_to_hls(r,g,bb); r,g,bb=_cs.hls_to_rgb(hh,l,s*SAT)
    f=lambda c:max(0,min(1,(c-.5)*CON+.5))
    return '#%02x%02x%02x'%tuple(round(f(c)*255) for c in (r,g,bb))

def _por(m, k):
    return f'{m.group(1)}{float(m.group(2))*k:.3g}{m.group(3)}'
def efectos(t):
    # lluvia que cae (solo la que cubre toda la escena) y el patrón de la muestra del faro un 30 % más transparente
    t=t.replace('stroke="#cfdbe0" stroke-width="1" opacity=".2"','stroke="#cfdbe0" stroke-width="1" opacity=".14"')
    t=_re.sub(r'<rect ((?:x="0" y="0" )?)width="800" height="500" fill="url\(#((?:f2|t2)?rain)\)"([^/]*)/>', lambda m:f'<g class="a-lluvia"><rect x="0" y="-70" width="800" height="570" fill="url(#{m.group(2)})"{m.group(3)}/></g>', t)
    # humo y niebla: un 20 % más transparentes
    def hum(m):
        el=m.group(0)
        if 'opacity="' in el: return _re.sub(r'(opacity=")([0-9.]+)(")', lambda q:_por(q,.8), el, count=1)
        return el.replace('/>',' opacity=".8"/>') if el.endswith('/>') else el[:-1]+' opacity=".8">'
    t=_re.sub(r'<(?:rect|g)[^>]*filter="url\(#(?:f2|t2)?(?:fog|smoke|fogW)\)"[^>]*>', hum, t)
    t=_re.sub(r'<g filter="url\(#b5\)" opacity="([0-9.]+)"', lambda m:f'<g filter="url(#b5)" opacity="{float(m.group(1))*.8:.3g}"', t)
    return t

def tono(t): return _re.sub(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-fA-F])', _hex, t)

faces = {
  'FACE_AITOR': face((150, 106, 110, 110), AITOR),
  'FACE_CANDELA': face((-34, -266, 68, 68), CANDELA),
  'FACE_TXOMIN': face((-40, -50, 80, 80), scenes.TXOMIN),
  'FACE_IBARRA': face((-38, -266, 76, 76), scenes.IBARRA),
  'FACE_SALAZAR': face((-44, -252, 68, 68), scenes.SALAZAR),
  'FACE_GUARDIA': face((-38, -262, 72, 72), scenes.GUARDIA),
  'FACE_LEONOR': face((-34, -250, 68, 68), scenes.LEONOR),
  'FACE_PACO': face((-36, -256, 72, 72), scenes.PACO),
  'FACE_INIGO': face((-34, -242, 68, 68), scenes.INIGO),
  'FACE_CLARA': face((-32, -236, 64, 64), scenes.CLARA),
  'FACE_BENIGNA': face((-34, -246, 68, 68), scenes.BENIGNA),
  'FACE_MATEO': face((-34, -244, 68, 68), scenes.MATEO),
  'FACE_REMEDIOS': face((-34, -244, 68, 68), scenes.REMEDIOS),
  'FACE_OBRERA': face((-32, -234, 64, 64), scenes.OBRERA.replace('COL','#2e3a46').replace('PAN','#d8c070')),
  'FACE_LOLA': face((-36, -240, 72, 72), scenes.LOLA),
  'FACE_PORTERO': face((-36, -246, 72, 72), scenes.PORTERO),
  'FACE_CRUPIER': face((-26, -158, 52, 52), PJ.crupier(1)),
  'FACE_JUGADOR': face((-18, -152, 46, 46), PJ.sentado('#2e2018',True,True,False)(1)),
  'FACE_TOMAS': face((-18, -152, 46, 46), PJ.tomas(1)),
  'FACE_ANSELMO': face((-18, -152, 46, 46), PJ.anselmo(1)),
  'FACE_OLASO': face((-18, -152, 46, 46), PJ.olaso(1)),
  'FACE_ZUBELDIA': face((-18, -152, 46, 46), PJ.zubeldia(1)),
  'FACE_ENGRACIA': face((-18, -152, 46, 46), PJ.engracia(1)),
  'FACE_JUANITO': face((-18, -152, 46, 46), PJ.sepulturero(1)),
  'FACE_FERMIN': face((-18, -152, 46, 46), PJ.sentado('#4a4a3a', True)(1)),
  'FACE_JOSEFA': face((-20, -152, 48, 48), PJ.josefa(1)),
  'FACE_PATXI': face((-19, -156, 48, 48), PJ.patxi(1)),
  'FACE_VECINO': face((-20, -154, 48, 48), PJ.depie('#2a2a30')(1)),
  'FACE_EST': face((-32, -234, 64, 64), scenes.ESTIBADOR.replace('COL2','#34404a').replace('COL','#3a4652')),
}
consts = ''.join(f'const {k}={json.dumps(tono(v))};\n' for k, v in faces.items())

out = eng.replace('{{LAIKA}}', laika).replace('{{EKI}}', eki)
out = out.replace('{{SCENES}}', json.dumps({k: efectos(tono(v)) for k, v in SVG.items()}, ensure_ascii=False))
out = out.replace('{{DAY1}}', consts + day1)
open(os.path.join(D, '..', 'prueba', 'altamar.html'), 'w').write(out)
print(len(out))
