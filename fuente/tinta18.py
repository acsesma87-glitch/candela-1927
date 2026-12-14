"""Letras de máquina de escribir entintadas (día 18). Genera cada letra como PNG con tinta irregular,
granos, huecos y motas de alrededor. Las taras de cada máquina van siempre en el mismo sitio:
  · nota (máquina del dispensario): la «a»/«á» con una motita pegada arriba a la derecha (tipo mellado).
  · las dos: la «e»/«é» con una motita abajo a la izquierda.
  · imprenta: la «o»/«ó» con una mota de tinta seca dentro, arriba.
Se usa como: GLIFOS18[(maquina, letra, variante)] = data URI."""
import base64, io, os, zlib, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FUENTE = '/usr/share/fonts/X11/Type1/c0419bt_.pfb'   # Courier 10 Pitch
FS, ADV = 13, 7.8            # unidades SVG
X0, Y0, CW, CH = -2.2, -12.5, 12.2, 16.5   # caja de la letra respecto a (x, línea base)
S = 6                        # px por unidad en la imagen final
HI = 3                       # sobremuestreo
VARS = 3
LETRAS = 'abcdefghijklmnopqrstuvwxyzñáéNYDJ.'
INK = (24, 22, 30)

def _ruido(rng, h, w, sig):
    n = cv2.GaussianBlur(rng.random((h, w)).astype(np.float32), (0, 0), sig)
    n -= n.min(); return n / (n.max() + 1e-6)

def _mota(a, cx, cy, r, rng, k):
    """mota irregular en coordenadas de unidad (cx,cy relativas a la caja)"""
    h, w = a.shape; s = S*HI
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.hypot(xx - cx*s, yy - cy*s) / (r*s)
    n = _ruido(rng, h, w, 1.2*HI)
    a[:] = np.maximum(a, ((d + .55*(n - .5)) < 1).astype(np.float32) * k)

def glifo(ch, var, tara=None, maq=''):
    s = S*HI; w, h = int(CW*s), int(CH*s)
    rng = np.random.default_rng(zlib.crc32(f'{maq}{ch}{var}v2'.encode()))
    img = Image.new('L', (w, h), 0); d = ImageDraw.Draw(img)
    f = ImageFont.truetype(FUENTE, int(FS*s))
    d.text((-X0*s, -Y0*s), ch, fill=255, font=f, anchor='ls')
    m = np.asarray(img, np.float32) / 255
    # la tinta se corre: engorda y los bordes salen mordidos
    m = cv2.GaussianBlur(m, (0, 0), 1.3*HI)
    m = ((m + .55*(_ruido(rng, h, w, .9*HI) - .5)) > .28).astype(np.float32)
    # el tipo no apoya igual en toda la letra: zonas más claras y granos sin tinta
    luz = .62 + .45*_ruido(rng, h, w, 6*HI)
    grano = (_ruido(rng, h, w, .7*HI) > .2).astype(np.float32)
    a = m * np.clip(luz, 0, 1) * (.35 + .65*grano)
    # motas sueltas alrededor (cada variante las suyas)
    for _ in range(rng.integers(0, 4)):
        _mota(a, rng.uniform(.6, CW-.6), rng.uniform(.8, CH-.6), rng.uniform(.22, .55), rng, rng.uniform(.6, .95))
    # las taras (fijas, iguales en todas las variantes)
    r2 = np.random.default_rng(7)
    if tara == 'a': _mota(a, -X0+6.1, -Y0-5.9, .58, r2, .95)
    if tara == 'e': _mota(a, -X0+1.0, -Y0-.9, .45, r2, .95)
    if tara == 'o': _mota(a, -X0+3.3, -Y0-3.6, .5, r2, .95)
    a = cv2.resize(a, (w//HI, h//HI), interpolation=cv2.INTER_AREA)
    rgba = np.zeros(a.shape + (4,), np.uint8); rgba[..., :3] = INK; rgba[..., 3] = np.clip(a*255, 0, 255)
    return Image.fromarray(rgba, 'RGBA')

def tara(maq, ch):
    if ch in 'eé': return 'e'
    if maq == 'nota' and ch in 'aá': return 'a'
    if maq == 'imp' and ch in 'oó': return 'o'
    return None

def _uri(im):
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

def ident(maq, ch, v):
    # cada máquina tiene sus propias letras (su tinta y sus motas sueltas son distintas)
    return f'g18{maq[0]}u%04x{v}' % ord(ch)

def defs(maqs=('nota', 'imp')):
    """<defs> con las letras de las máquinas pedidas ('nota', 'imp' o 'olaso', la de Capitanía, día 22)"""
    hechos, out = set(), ''
    for maq in maqs:
        for ch in LETRAS:
            for v in range(VARS):
                i = ident(maq, ch, v)
                if i in hechos: continue
                hechos.add(i)
                out += f'<image id="{i}" width="{CW:.1f}" height="{CH:.1f}" href="{_uri(glifo(ch, v, tara(maq, ch), maq))}"/>'
    return out

def var(i, ch, y): return (i*7 + int(y)*3 + ord(ch)) % VARS

def usa(maq, txt, x0, y):
    s = ''
    for i, ch in enumerate(txt):
        if ch == ' ': continue
        x = x0 + i*ADV
        s += f'<use href="#{ident(maq, ch, var(i, ch, y))}" x="{x+X0:.1f}" y="{y+Y0:.1f}"/>'
    return s

if __name__ == '__main__':
    # muestra para mirar
    big = 10
    filas = [('nota', 'No puedo vivir con esta'), ('nota', 'culpa. Yo empujé a'), ('nota', 'Don Julián.'),
             ('imp', 'no puedo vivir con esta'), ('imp', 'culpa yo empuje a'), ('imp', 'don julian')]
    W = int(26*ADV*S); H = int(len(filas)*22*S)
    lien = Image.new('RGBA', (W, H), (236, 227, 204, 255))
    for k, (maq, t) in enumerate(filas):
        y = 16 + k*22
        for i, ch in enumerate(t):
            if ch == ' ': continue
            g = glifo(ch, var(i, ch, y), tara(maq, ch), maq)
            lien.alpha_composite(g, (int((8 + i*ADV + X0)*S), int((y + Y0)*S)))
    lien.save('/tmp/tt/muestra.png')
