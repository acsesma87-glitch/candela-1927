# Genera los SVG de las escenas de Altamar (800x500). Devuelve dict nombre -> svg
import re

def defs(extra=''):
    return f'''<defs>
<linearGradient id="skyD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a4550"/><stop offset=".55" stop-color="#8d8f8a"/><stop offset="1" stop-color="#c9b48e"/></linearGradient>
<radialGradient id="warm"><stop offset="0" stop-color="#ffcf80" stop-opacity=".85"/><stop offset=".4" stop-color="#ffb757" stop-opacity=".28"/><stop offset="1" stop-color="#ff9a30" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".8"/></radialGradient>
<linearGradient id="coatA" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a3f48"/><stop offset=".5" stop-color="#2a2e35"/><stop offset="1" stop-color="#15171b"/></linearGradient>
<linearGradient id="coatC" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9a8a6a"/><stop offset=".5" stop-color="#7a6c52"/><stop offset="1" stop-color="#3e362a"/></linearGradient>
<linearGradient id="skin" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e3bea2"/><stop offset=".6" stop-color="#cfa588"/><stop offset="1" stop-color="#9c7660"/></linearGradient>
<linearGradient id="hairA" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4a3a2e"/><stop offset=".5" stop-color="#33281f"/><stop offset="1" stop-color="#1e1712"/></linearGradient>
<linearGradient id="hairC" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a3e2c"/><stop offset=".5" stop-color="#3a281e"/><stop offset="1" stop-color="#22170f"/></linearGradient>
<filter id="fog" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".008 .03" numOctaves="4" seed="5"/><feColorMatrix values="0 0 0 0 .82 0 0 0 0 .83 0 0 0 0 .84 0 0 0 1.1 -.42"/></filter>
<filter id="b5"><feGaussianBlur stdDeviation="5"/></filter>
<filter id="paperT"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .4 0 0 0 0 .33 0 0 0 0 .22 0 0 0 .22 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<pattern id="cob" width="36" height="16" patternUnits="userSpaceOnUse"><rect width="36" height="16" fill="#3a3530"/><path d="M0 15.5H36M18 0V8M0 7.5H36M9 8V16M27 8V16" stroke="#22201c" stroke-width="1.5"/></pattern>
{extra}<linearGradient id="lgR" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".5"/><stop offset=".55" stop-color="#000" stop-opacity=".05"/><stop offset=".85" stop-color="#ffcf80" stop-opacity=".08"/><stop offset="1" stop-color="#ffcf80" stop-opacity=".28"/></linearGradient>
<linearGradient id="lgL" x1="1" x2="0"><stop offset="0" stop-color="#000" stop-opacity=".5"/><stop offset=".55" stop-color="#000" stop-opacity=".05"/><stop offset=".85" stop-color="#ffcf80" stop-opacity=".08"/><stop offset="1" stop-color="#ffcf80" stop-opacity=".28"/></linearGradient>
<radialGradient id="hole"><stop offset="0" stop-color="#000"/><stop offset=".55" stop-color="#000" stop-opacity=".85"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
<radialGradient id="fire"><stop offset="0" stop-color="#ffb060" stop-opacity=".95"/><stop offset=".4" stop-color="#ff7a20" stop-opacity=".35"/><stop offset="1" stop-color="#c04000" stop-opacity="0"/></radialGradient>
<radialGradient id="pale"><stop offset="0" stop-color="#fff2c8" stop-opacity=".9"/><stop offset="1" stop-color="#fff2c8" stop-opacity="0"/></radialGradient>
<radialGradient id="cold"><stop offset="0" stop-color="#d8f0e0" stop-opacity=".85"/><stop offset=".4" stop-color="#a8d0c0" stop-opacity=".25"/><stop offset="1" stop-color="#80b0a0" stop-opacity="0"/></radialGradient>
<radialGradient id="redL"><stop offset="0" stop-color="#ff7a68" stop-opacity=".95"/><stop offset=".35" stop-color="#e03a2a" stop-opacity=".35"/><stop offset="1" stop-color="#a01010" stop-opacity="0"/></radialGradient>
<filter id="smoke" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".012 .022" numOctaves="3" seed="11"/><feColorMatrix values="0 0 0 0 .86 0 0 0 0 .8 0 0 0 0 .7 0 0 0 1.4 -.45"/></filter>
<pattern id="rain" width="46" height="70" patternUnits="userSpaceOnUse"><path d="M6 0l-5 16M28 26l-5 16M17 48l-5 16M40 10l-5 16" stroke="#cfdbe0" stroke-width="1" opacity=".154"/></pattern>
<pattern id="plkC" width="52" height="500" patternUnits="userSpaceOnUse"><rect width="52" height="500" fill="#2c1c12"/><rect width="3" height="500" fill="#170e08"/><path d="M16 0q5 120 -2 240q-4 120 2 260" stroke="#22150c" stroke-width="1.3" fill="none"/><circle cx="34" cy="170" r="2.6" fill="#170e08"/></pattern><pattern id="tarC" width="70" height="18" patternUnits="userSpaceOnUse"><rect width="70" height="18" fill="#1e130b"/><path d="M0 17.5H70M35 0V18" stroke="#100a05" stroke-width="1.5"/></pattern><filter id="humoB" x="-50%" y="-20%" width="200%" height="140%"><feGaussianBlur stdDeviation="1.3"/></filter><filter id="desA"><feColorMatrix type="saturate" values=".8"/></filter><filter id="blkF"><feColorMatrix values="0 0 0 0 .02 0 0 0 0 .02 0 0 0 0 .03 0 0 0 1 0"/></filter>
<linearGradient id="aitG" gradientUnits="userSpaceOnUse" x1="180" x2="260" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".5"/></linearGradient><mask id="aitM"><rect x="0" y="0" width="400" height="500" fill="url(#aitG)"/></mask>
</defs>'''

def resp(inner, who=None, x=0):
    d = f' data-who="{who}"' if who else ''
    return f'<g class="resp"{d} style="animation-delay:-{int(x*37)%3000}ms">{inner}</g>'

QUIEN = {'LEONOR':'Doña Leonor','SALAZAR':'Dr. Salazar','SALAZAR_D':'Dr. Salazar','IBARRA':'Comisario Ibarra','GUARDIA':'El guardia','PACO':'Paco',
         'INIGO':'Íñigo Arrieta','CLARA':'Clara Arrieta','BENIGNA':'Benigna','MATEO':'Mateo «el Rubio»','TXOMIN':'Txomin'}
def fig(g, x, y, s=1, flip=False, who=None, cls=''):
    who = who or next((v for k, v in QUIEN.items() if globals().get(k) == g), None)
    g2 = f'<g transform="translate({x} {y}) scale({-s if flip else s} {s})">{resp(g, who, x)}</g>'
    return f'<g class="{cls}">{g2}</g>' if cls else g2

def luz(dk, holes, glows=(), humo=0, lluvia=False, tono=.28):
    """Claroscuro: oscuridad con huecos en las fuentes de luz (la linterna la quita) y halos encima."""
    m=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#hole)" opacity="{o}"/>' for x,y,rx,ry,o in holes)
    g=''
    if humo: g+=f'<rect width="800" height="330" filter="url(#smoke)" opacity="{humo}" class="ob"/>'
    if lluvia: g+='<rect width="800" height="500" fill="url(#rain)"/>'
    g+=f'<rect width="800" height="500" fill="#0a0705" opacity="{tono}" class="ob"/>'
    g+=f'<mask id="oscuro"><rect width="800" height="500" fill="#fff"/>{m}</mask><rect width="800" height="500" fill="#030201" opacity="{dk}" mask="url(#oscuro)" class="ob"/>'
    for x,y,r,gr,o,core in glows:
        g+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{gr})" opacity="{o}"/>'+(f'<circle cx="{x}" cy="{y}" r="{core}" fill="url(#{gr})"/>' if core else '')
    return g
VIG='<rect width="800" height="500" fill="url(#vig)"/>'
def conluz(b, *a, **k):
    """Mete la capa de luz justo antes de la viñeta final de la escena.
    El humo va por delante de todo, pero muy transparente para no tapar a la gente."""
    if k.get('humo'): k['humo']=round(k['humo']*.5,3)
    L=luz(*a, **k)
    i=b.rfind(VIG)
    return b[:i]+L+b[i:] if i>=0 else b+L
def wrap(body, extra=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" preserveAspectRatio="none">{defs(extra)}{body}</svg>'

# ---------------- Aitor de sereno (figura de aitor.svg, coords 400x500) ----------------
src = open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'aitor.svg')).read()
i = src.index('<!-- sereno -->'); j = src.index('<rect width="400" height="500" fill="url(#rain)"/>')
AITOR = src[i:j].replace('url(#coat)', 'url(#coatA)').replace('url(#hair)', 'url(#hairA)')
AITOR = AITOR.replace('<rect x="196" y="127" width="18" height="8" rx="1" fill="#c9a24a"/>',
  '<rect x="196" y="127" width="18" height="8" rx="1" fill="#c9a24a"/><text x="205" y="133.6" text-anchor="middle" font-size="4.2" fill="#3a2a10" font-family="Georgia">SERENO 7</text>')

def aitor(x, y, s=1):  # x,y = pies (centro)
    return f'<g transform="translate({x-205*s} {y-462*s}) scale({s})">{resp(AITOR_T, "Aitor", x)}</g>'

# Aitor con los toques del estilo nuevo (color apagado, lado en sombra y media cara)
AITOR_T = f'<g><g filter="url(#desA)">{AITOR}</g><g mask="url(#aitM)"><g filter="url(#blkF)">{AITOR}</g></g><path d="M205 138 A25 30 0 0 1 205 198Z" fill="#000" opacity=".33"/></g>'
import personajes as PJ
def tAit(g): return f'<g><g filter="url(#desA)">{g}</g><g mask="url(#aitM)"><g filter="url(#blkF)">{g}</g></g><path d="M205 138 A25 30 0 0 1 205 198Z" fill="#000" opacity=".33"/></g>'
# ---------------- Candela de pie con maleta ----------------
CANDELA = '''<g>
 <ellipse cx="0" cy="0" rx="42" ry="7" fill="#000" opacity=".45"/>
 <rect x="-15" y="-80" width="11" height="78" fill="#2a2420"/><rect x="3" y="-80" width="11" height="78" fill="#241f1b"/>
 <path d="M-20 -2h16v5h-18zM3 -2h16l2 5h-18z" fill="#140f0c"/>
 <path d="M-24 -190q24-12 48 0l14 128h-76z" fill="url(#coatC)"/>
 <path d="M0 -188v126" stroke="#4e4434" stroke-width="1.5"/>
 <path d="M-26 -120h52" stroke="#5a4c38" stroke-width="5"/>
 <path d="M-12 -188l12 22 12-22" fill="none" stroke="#5a4c38" stroke-width="3"/>
 <!-- brazo con maleta -->
 <path d="M24 -184q12 30 12 78" stroke="#7a6c52" stroke-width="13" fill="none" stroke-linecap="round"/>
 <circle cx="36" cy="-102" r="6" fill="url(#skin)"/>
 <rect x="22" y="-96" width="44" height="34" rx="4" fill="#5a3a22" stroke="#2c1a10" stroke-width="2"/>
 <path d="M32 -96v-5h22v5" fill="none" stroke="#2c1a10" stroke-width="3"/><path d="M22 -80h44" stroke="#c9a24a" stroke-width="2"/>
 <path d="M-24 -184q-10 30-8 70" stroke="#8a7a5e" stroke-width="13" fill="none" stroke-linecap="round"/>
 <circle cx="-32" cy="-112" r="6" fill="url(#skin)"/>
 <!-- cuello y cabeza -->
 <rect x="-5" y="-206" width="10" height="18" fill="#c9a084"/>
 <path d="M-21 -226q-4 40 -6 70q10 6 14 -2l2-60z M21 -226q4 40 6 70q-10 6 -14 -2l-2-60z" fill="url(#hairC)"/>
 <ellipse cx="0" cy="-222" rx="15" ry="19" fill="url(#skin)"/>
 <path d="M-16 -224q2-20 16-20q14 0 16 20q-6-10-16-12q-10 2-16 12z" fill="#3a281e"/>
 <path d="M0 -242v10" stroke="#22170f" stroke-width="1"/>
 <circle cx="-6" cy="-222" r="1.8" fill="#3a2414"/><circle cx="6" cy="-222" r="1.8" fill="#3a2414"/>
 <path d="M-4 -212q4 3 8 0" stroke="#9a5a4a" stroke-width="1.4" fill="none"/>
 <!-- sombrero -->
 <ellipse cx="0" cy="-238" rx="26" ry="6" fill="#2a2420"/>
 <path d="M-15 -239q0-18 15-18t15 18z" fill="#3a322b"/>
 <path d="M-15 -243h30v4h-30z" fill="#8a2a20"/>
</g>'''
CANDELA_OLD = CANDELA
CANDELA = PJ.NF(PJ.candela)
def candela(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">{resp(CANDELA, "Candela", x)}</g>'

SVG = {}

# ======================= PERIÓDICO =======================
def periodico():
    b = '<rect width="800" height="500" fill="#0b0908"/>'
    b += '<g class="diarioG"><g transform="rotate(-1.2 400 250)">'
    b += '<rect x="96" y="14" width="608" height="476" fill="#e6dcc2"/><rect x="96" y="14" width="608" height="476" fill="#000" filter="url(#paperT)"/>'
    b += '<rect x="96" y="14" width="608" height="476" fill="none" stroke="#c9bb98" stroke-width="2"/>'
    ink = '#1f1a14'
    b += f'<text x="400" y="66" text-anchor="middle" font-family="Limelight,Georgia,serif" font-size="46" fill="{ink}" letter-spacing="3">EL FARO DE ALTAMAR</text>'
    b += f'<path d="M116 78H684M116 100H684" stroke="{ink}" stroke-width="1.5"/>'
    b += f'<text x="120" y="94" font-size="11" fill="{ink}" font-family="Georgia">Diario de la mañana</text>'
    b += f'<text x="400" y="94" text-anchor="middle" font-size="11" fill="{ink}" font-family="Georgia">Jueves, 1 de diciembre de 1927</text>'
    b += f'<text x="680" y="94" text-anchor="end" font-size="11" fill="{ink}" font-family="Georgia">10 céntimos</text>'
    # titular
    b += f'<text x="400" y="138" text-anchor="middle" font-size="25" textLength="560" lengthAdjust="spacingAndGlyphs" fill="{ink}" font-family="Georgia" font-weight="bold">LA HUELGA DEL PUERTO CUMPLE TRES SEMANAS</text>'
    b += f'<path d="M116 152H684" stroke="{ink}"/>'
    # columna izq: grabado estibadores
    b += '<g transform="translate(118 162)"><rect width="250" height="130" fill="#d3c7a8"/>'
    b += f'<path d="M150 20h70l10 70h-90z" fill="#5a5040"/><path d="M185 20v-14M160 30h50" stroke="{ink}" stroke-width="2"/>'
    for k in range(5):
        x = 20 + k*26
        b += f'<circle cx="{x}" cy="62" r="7" fill="{ink}"/><path d="M{x-10} 70h20l3 50h-26z" fill="{ink}"/><path d="M{x-9} 82h18" stroke="#d3c7a8" stroke-width="3"/>'
    b += f'<path d="M0 120H250" stroke="{ink}"/></g>'
    lines = ['Los estibadores de Altamar siguen con','los brazos cruzados. Mateo «el Rubio»,','capataz del muelle, no da su brazo a','torcer: «Sin seguridad en la conservera,','no hay descarga». Los barcos esperan.']
    for k,t in enumerate(lines):
        b += f'<text x="120" y="{310+k*14}" font-size="10.5" fill="{ink}" font-family="Georgia">{t}</text>'
    # columna centro: conservera
    b += f'<path d="M382 162V480" stroke="{ink}" stroke-width=".8"/>'
    b += f'<text x="396" y="178" font-size="15.5" fill="{ink}" font-family="Georgia" font-weight="bold">Conservas Arrieta suspende pagos</text>'
    b += '<g transform="translate(396 188)"><rect width="286" height="96" fill="#d3c7a8"/>'
    b += f'<path d="M20 90V40l40-20v20l40-20v20l40-20v70z" fill="{ink}"/><rect x="150" y="10" width="14" height="80" fill="{ink}"/><path d="M157 10q10-14 30-10q-14 4-20 14" fill="#8a8070"/>'
    b += f'<rect x="180" y="50" width="90" height="40" fill="{ink}"/><text x="225" y="74" text-anchor="middle" font-size="9" fill="#d3c7a8" font-family="Georgia">CONSERVAS ARRIETA</text></g>'
    lines = ['Don Julián Arrieta no hace declaraciones.','La conservera, la mayor de Altamar, no','paga a sus proveedores desde octubre.','Su hijo Íñigo fue visto anoche en el','Casino «de excelente humor».']
    for k,t in enumerate(lines):
        b += f'<text x="396" y="{304+k*14}" font-size="10.5" fill="{ink}" font-family="Georgia">{t}</text>'
    # anuncios (letra pequeña: se leen con lupa)
    b += f'<rect x="118" y="386" width="250" height="90" fill="none" stroke="{ink}"/>'
    b += f'<text x="243" y="402" text-anchor="middle" font-size="8" fill="{ink}" font-family="Georgia" font-weight="bold">JARABE DEL DR. SALAZAR</text>'
    b += f'<text x="243" y="414" text-anchor="middle" font-size="5.2" fill="{ink}" font-family="Georgia">Para la tos, los nervios y el insomnio.</text>'
    b += f'<text x="243" y="422" text-anchor="middle" font-size="5.2" fill="{ink}" font-family="Georgia">Dispensario del puerto. Se atiende de noche.</text>'
    b += f'<path d="M136 430H350" stroke="{ink}" stroke-width=".6"/>'
    b += f'<text x="243" y="446" text-anchor="middle" font-size="7.5" fill="{ink}" font-family="Georgia" font-weight="bold">SE BUSCA MOZO</text>'
    b += f'<text x="243" y="457" text-anchor="middle" font-size="5.2" fill="{ink}" font-family="Georgia">para la conservera. Abstenerse huelguistas.</text>'
    b += f'<text x="243" y="467" text-anchor="middle" font-size="5.2" fill="{ink}" font-family="Georgia">Razón: portería de Conservas Arrieta.</text>'
    # breve del sereno
    b += f'<rect x="396" y="386" width="286" height="90" fill="#ddd2b4" stroke="{ink}"/>'
    b += f'<text x="539" y="402" text-anchor="middle" font-size="8" fill="{ink}" font-family="Georgia" font-weight="bold">ECOS DEL BARRIO</text>'
    br = ['El sereno de Altamar espera hoy la visita de','una señorita argentina, llegada en el Topo.','Los vecinos, muy pendientes. Doña Puri ya ha','preguntado dos veces si la señorita es formal.']
    for k,t in enumerate(br):
        b += f'<text x="539" y="{418+k*10}" text-anchor="middle" font-size="5.6" fill="{ink}" font-family="Georgia" font-style="italic">{t}</text>'
    b += f'<text x="539" y="468" text-anchor="middle" font-size="5" fill="{ink}" font-family="Georgia">Mar en calma. Niebla al alba. Pleamar a la 1:30.</text>'
    b += '</g></g>'
    return wrap(b)
SVG['periodico'] = periodico()

# ======================= ESTACIÓN DEL TOPO =======================
def topo():
    b = '<linearGradient id="skyT" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06090c"/><stop offset=".7" stop-color="#1e2428"/><stop offset="1" stop-color="#2c3236"/></linearGradient>'
    b += '<rect width="800" height="500" fill="url(#skyT)"/>'
    # edificios de fondo, con ventanas encendidas sueltas
    for x, w, h in [(0, 150, 270), (140, 120, 310), (470, 130, 290), (590, 210, 250)]:
        b += f'<rect x="{x}" y="{370-h}" width="{w}" height="{h}" fill="#14171a"/><rect x="{x}" y="{370-h}" width="{w}" height="6" fill="#0b0d0f"/>'
        for yy in range(390-h, 340, 34):
            for xx in range(x+14, x+w-14, 26):
                on = (xx*7+yy*3) % 11 < 2 and not (600 < xx < 790)  # nada encendido detrás de Aitor
                b += f'<rect x="{xx}" y="{yy}" width="11" height="16" fill="{"#e8b860" if on else "#0a0c0e"}" opacity="{.75 if on else 1}"/>'
    b += '<rect width="800" height="320" filter="url(#fog)" opacity=".45"/>'
    # cable del trole
    b += '<path d="M0 118L800 104" stroke="#0c0c0c" stroke-width="2"/>'
    # marquesina de hierro del andén
    b += '<path d="M380 92 L800 76 V96 L380 114Z" fill="#191b1d"/><path d="M380 114 L800 96" stroke="#2c2f32" stroke-width="3"/>'
    for x in (430, 600, 770):
        t = 112 - (x-380)*.042
        b += f'<rect x="{x-4}" y="{t}" width="8" height="{372-t}" fill="#111315"/><path d="M{x} {t+24} l-24 -20 M{x} {t+24} l24 -20" stroke="#111315" stroke-width="4"/>'
    # vías y andén (adoquín mojado)
    b += '<rect y="372" width="800" height="128" fill="#121110"/>'
    b += '<rect x="0" y="390" width="800" height="110" fill="url(#cob)" opacity=".55"/>'
    b += '<path d="M0 420H800M0 452H800" stroke="#4a4640" stroke-width="4"/>' + ''.join(f'<rect x="{x}" y="414" width="30" height="44" fill="#1a1612" opacity=".7"/>' for x in range(0, 800, 52))
    b += '<rect x="420" y="360" width="380" height="16" fill="#3a3530"/><path d="M420 360H800" stroke="#6a6258" stroke-width="3"/><rect x="420" y="376" width="380" height="8" fill="#0c0b0a"/>'
    b += '<path d="M440 384h340" stroke="#e8c27a" stroke-width="1.5" opacity=".18"/>'
    # el Topo: tren eléctrico de verdad, a escala de la gente, saliendo del cuadro por la izquierda
    b += '<linearGradient id="carro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a1712"/><stop offset=".5" stop-color="#3a110d"/><stop offset="1" stop-color="#1c0806"/></linearGradient>'
    b += '<g class="a-ralenti">'
    b += '<path d="M150 112 L250 30 M190 112 L250 30" stroke="#0a0a0a" stroke-width="3"/><path d="M236 30h30" stroke="#0a0a0a" stroke-width="4"/>'
    b += '<path d="M-40 128 Q-40 112 -24 110 L360 110 Q384 112 386 136 L392 384 L-40 384Z" fill="url(#carro)"/>'
    b += '<path d="M-40 128 Q-40 112 -24 110 L360 110 Q384 112 386 136" fill="none" stroke="#5a2018" stroke-width="3"/>'
    b += '<rect x="-40" y="110" width="430" height="16" fill="#260a07"/>'
    for k in range(4):
        x = -20 + k*92
        b += f'<rect x="{x}" y="150" width="70" height="96" rx="5" fill="#0c0605"/><rect x="{x+4}" y="154" width="62" height="88" rx="3" fill="#e8b868" opacity=".72"/>'
        b += f'<path d="M{x+4} 196h62" stroke="#3a1a10" stroke-width="3"/>'
        if k in (1, 2): b += f'<path d="M{x+20} 242 q0 -30 14 -34 q14 4 14 34z" fill="#1a0e08" opacity=".75"/><circle cx="{x+34}" cy="200" r="8" fill="#1a0e08" opacity=".75"/>'
    b += '<rect x="352" y="140" width="30" height="210" rx="3" fill="#2a0c08"/><rect x="356" y="150" width="22" height="70" rx="2" fill="#e8b868" opacity=".45"/>'
    b += '<rect x="-40" y="262" width="430" height="7" fill="#7a5a28"/><rect x="-40" y="300" width="430" height="3" fill="#5a4020"/>'
    b += ''.join(f'<circle cx="{x}" cy="282" r="1.6" fill="#140504"/>' for x in range(-30, 386, 18))
    b += '<text x="170" y="292" text-anchor="middle" font-family="Georgia" font-size="16" fill="#b89860" letter-spacing="5" opacity=".85">TOPO</text>'
    b += '<rect x="-40" y="340" width="430" height="44" fill="#120504"/><circle cx="40" cy="388" r="18" fill="#050505"/><circle cx="96" cy="388" r="18" fill="#050505"/><circle cx="250" cy="388" r="18" fill="#050505"/><circle cx="306" cy="388" r="18" fill="#050505"/>'
    b += '<circle cx="372" cy="330" r="7" fill="#ffe0a0"/></g>'
    b += '<rect x="-20" y="392" width="400" height="60" fill="#e8b868" opacity=".08" filter="url(#b5)"/>'
    b += '<g class="a-vapor"><g filter="url(#b5)" opacity=".45"><ellipse cx="120" cy="400" rx="110" ry="24" fill="#a8a6a0"/><ellipse cx="290" cy="394" rx="80" ry="20" fill="#a8a6a0"/></g></g>'
    # letrero esmaltado
    b += '<rect x="540" y="150" width="3" height="40" fill="#111"/><rect x="606" y="150" width="3" height="40" fill="#111"/>'
    b += '<rect x="510" y="120" width="130" height="34" rx="4" fill="#142a40" stroke="#c8c0a8" stroke-width="2"/>'
    b += '<text x="575" y="135" text-anchor="middle" font-family="Georgia" font-size="11" fill="#d8d0b8" letter-spacing="2">TOPO</text>'
    b += '<text x="575" y="148" text-anchor="middle" font-family="Georgia" font-size="6.5" fill="#d8d0b8">Frontera – San Sebastián</text>'
    # farola
    b += '<rect x="780" y="150" width="6" height="214" fill="#0e0c0a"/><path d="M768 150h30l-5 26h-20z" fill="#1c1814"/><rect x="773" y="155" width="20" height="18" fill="#ffd88a"/>'
    # charcos con reflejos
    b += '<ellipse cx="783" cy="440" rx="40" ry="6" fill="#ffd88a" opacity=".16"/><ellipse cx="560" cy="470" rx="70" ry="7" fill="#2a3a44" opacity=".6"/><ellipse cx="560" cy="470" rx="30" ry="3" fill="#ffd88a" opacity=".12"/>'
    b += candela(470, 372, .95)
    b += aitor(690, 374, .74)
    b += '<g class="a-brillo"><circle cx="783" cy="165" r="60" fill="url(#warm)" opacity=".8"/></g>'
    b += '<rect y="380" width="800" height="120" filter="url(#fog)" opacity=".35"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .62, [(783,200,130,240,1),(646,290,130,130,1),(180,250,230,190,1),(470,300,120,150,.7)], [(160,200,200,'warm',.25,0),(783,165,110,'warm',.4,0),(646,273,90,'warm',.55,12)], lluvia=True, tono=.15)
    return wrap(b)
SVG['topo'] = topo()


# ---------------- variantes para casa ----------------
import re as _re
def _cut(t, a, b):
    i = t.index(a); j = t.index(b, i); return t[:i] + t[j:]
AITOR_CASA = AITOR
AITOR_CASA = _cut(AITOR_CASA, '<!-- chuzo -->', '<!-- piernas -->')
AITOR_CASA = _cut(AITOR_CASA, '<!-- farol -->', '<!-- cuello y cabeza -->')
AITOR_CASA = AITOR_CASA.replace('<!-- cuello y cabeza -->', '<circle cx="148" cy="305" r="8" fill="url(#skin)"/>\n <!-- cuello y cabeza -->', 1)  # mano derecha (sin farol)
AITOR_CASA = _cut(AITOR_CASA, '<!-- gorra de sereno -->', '<!-- mechones')
AITOR_CASA = AITOR_CASA.replace('<!-- mechones', '<path d="M175 150q0-30 30-33q30 3 31 33q-9-14-31-15q-21 1-30 15z" fill="url(#hairA)"/><path d="M190 126q8-3 14 0M212 124q8 0 12 5" stroke="#8a8680" stroke-width="1" fill="none"/>\n <!-- mechones')
def aitor_casa(x, y, s=1):
    return f'<g transform="translate({x-205*s} {y-462*s}) scale({s})">{resp(tAit(AITOR_CASA), "Aitor", x)}</g>'
CANDELA_CASA = _cut(CANDELA_OLD, '<!-- brazo con maleta -->', '<path d="M-24 -184q-10 30-8 70"')
CANDELA_CASA = CANDELA_CASA.replace('<path d="M-24 -184q-10 30-8 70"', '<path d="M24 -184q10 30 8 70" stroke="#7a6c52" stroke-width="13" fill="none" stroke-linecap="round"/><circle cx="32" cy="-112" r="6" fill="url(#skin)"/><path d="M-24 -184q-10 30-8 70"')
CANDELA_CASA = CANDELA_CASA[:CANDELA_CASA.index('<!-- sombrero -->')] + '<path d="M-16 -226q0-20 16-21q16 1 16 21q-6-9-16-10q-10 1-16 10z" fill="#3a281e"/><path d="M0 -247v12" stroke="#22170f" stroke-width="1.2"/></g>'
def candela_casa(x, y, s=1):
    return f'<g transform="translate({x} {y}) scale({s})">{resp(CANDELA_CASA, "Candela", x)}</g>'

TXOMIN = """<g>
 <path d="M-34 60q0-46 34-50q34 4 34 50z" fill="#4a3a2a"/>
 <path d="M-20 14q20 10 40 0l4 12q-24 10-48 0z" fill="#8a2a20"/><path d="M14 20l6 26 8-4-6-22z" fill="#8a2a20"/>
 <ellipse cx="0" cy="-12" rx="17" ry="20" fill="url(#skin)"/>
 <path d="M-20 -20q2-18 20-18q22 0 24 16q-12-4-22-4q-12 0-22 6z" fill="#22252a"/><circle cx="2" cy="-38" r="3" fill="#22252a"/>
 <path d="M-13 -24q-2 6 0 10M13 -24q2 6 0 10" stroke="#5a3e2c" stroke-width="3" fill="none"/>
 <circle cx="-6" cy="-12" r="2.2" fill="#2a1d12"/><circle cx="7" cy="-12" r="2.2" fill="#2a1d12"/>
 <ellipse cx="0" cy="0" rx="4" ry="3" fill="#7a3a2a"/>
 <g fill="#b77a5a" opacity=".6"><circle cx="-9" cy="-5" r="1"/><circle cx="-6" cy="-3" r="1"/><circle cx="9" cy="-5" r="1"/><circle cx="6" cy="-3" r="1"/></g>
</g>"""
TXOMIN = PJ.txomin(1)

# ======================= COCINA DE AITOR =======================
def cocina(gente=True, mesa=False):
    # pared de tablones con veta, zócalo y suelo de tarima
    b = '<pattern id="plk" width="52" height="500" patternUnits="userSpaceOnUse"><rect width="52" height="500" fill="#2c1c12"/><rect width="3" height="500" fill="#170e08"/><path d="M16 0q5 120 -2 240q-4 120 2 260" stroke="#22150c" stroke-width="1.3" fill="none"/><circle cx="34" cy="170" r="2.6" fill="#170e08"/><circle cx="26" cy="390" r="2" fill="#170e08"/></pattern>'
    b += '<pattern id="tar" width="70" height="18" patternUnits="userSpaceOnUse"><rect width="70" height="18" fill="#1e130b"/><path d="M0 17.5H70M35 0V18" stroke="#100a05" stroke-width="1.5"/></pattern>'
    b += '<rect width="800" height="500" fill="url(#plk)"/>'
    b += '<rect y="292" width="800" height="48" fill="#22160d"/><path d="M0 292H800" stroke="#120b06" stroke-width="5"/><path d="M0 340H800" stroke="#120b06" stroke-width="3"/>'
    b += '<rect y="340" width="800" height="160" fill="url(#tar)"/>'
    # viga del techo
    b += '<rect y="0" width="800" height="22" fill="#170e08"/><rect y="22" width="800" height="4" fill="#0c0704"/>'
    # ventana al puerto, con lluvia y niebla
    b += '<rect x="548" y="60" width="170" height="170" fill="#0e0907"/><rect x="556" y="68" width="154" height="154" fill="#16222a"/>'
    b += '<path d="M570 222V120M600 222V100M690 222V130" stroke="#0c1216" stroke-width="3"/><path d="M570 130l20 14M600 112l22 18" stroke="#0c1216" stroke-width="1.5"/>'
    b += '<rect x="556" y="68" width="154" height="154" filter="url(#fog)" opacity=".6"/><rect x="556" y="68" width="154" height="154" fill="url(#rain)"/>'
    b += '<path d="M633 68V222M556 145H710" stroke="#0e0907" stroke-width="6"/><rect x="540" y="228" width="186" height="10" fill="#2e1c10"/>'
    b += '<path d="M548 238 q85 30 170 0" fill="#9ab0b8" opacity=".05"/>'
    # tablón de corcho con las cartas
    b += '<rect x="214" y="70" width="170" height="118" rx="3" fill="#5a3e22" stroke="#24160a" stroke-width="5"/>'
    for (x, y, r) in [(232, 84, -6), (282, 80, 4), (334, 88, -3)]:
        b += f'<g transform="rotate({r} {x+20} {y+30})"><rect x="{x}" y="{y}" width="40" height="56" fill="#d8cdb0"/>'
        for l in range(6): b += f'<path d="M{x+5} {y+10+l*7}h{30-(l%3)*6}" stroke="#6a5c48" stroke-width="1.2"/>'
        b += f'<circle cx="{x+20}" cy="{y+4}" r="3" fill="#8a1d14"/></g>'
    b += '<ellipse cx="248" cy="128" rx="9" ry="7" fill="#6a4a2a" opacity=".45"/>'
    b += '<text x="252" y="176" font-size="5" fill="#d8cdb0" font-family="Georgia" opacity=".9">La Plata</text>'
    # estufa de hierro con su tubo
    b += '<rect x="70" y="26" width="30" height="190" fill="#0c0a09"/><rect x="66" y="120" width="38" height="6" fill="#1a1816"/>'
    b += '<rect x="40" y="220" width="160" height="190" rx="6" fill="#121110"/><rect x="40" y="214" width="160" height="12" fill="#22201e"/><path d="M48 230v170" stroke="#1e1c1a" stroke-width="3"/>'
    b += '<rect x="62" y="310" width="70" height="44" rx="4" fill="#ff8a20"/><path class="a-llama" d="M70 350q10-30 20-6q6-24 16 0q8-20 18 4" fill="#ffd27a"/>'
    b += '<rect x="58" y="306" width="78" height="52" rx="4" fill="none" stroke="#2a2622" stroke-width="5"/><path d="M70 306v52M86 306v52M102 306v52M118 306v52" stroke="#2a2622" stroke-width="2" opacity=".7"/>'
    b += '<rect x="150" y="250" width="34" height="140" fill="#1a1816"/>'
    b += '<path d="M40 410 q80 26 160 0" fill="#ff9a30" opacity=".12" filter="url(#b5)"/>'
    # cafetera humeando
    b += '<path d="M90 214l6-34h28l6 34z" fill="#5a5850"/><path d="M130 196q12 2 10 14" stroke="#5a5850" stroke-width="4" fill="none"/>'
    b += '<g class="a-humo"><g filter="url(#b5)" opacity=".55"><ellipse cx="110" cy="160" rx="12" ry="20" fill="#d8d2c6"/><ellipse cx="118" cy="128" rx="10" ry="16" fill="#d8d2c6"/></g></g>'
    # estante con tarros
    b += '<rect x="400" y="96" width="110" height="6" fill="#2e1c10"/>' + ''.join(f'<rect x="{x}" y="{78 if i%2 else 82}" width="14" height="{18 if i%2 else 14}" rx="2" fill="{c}"/>' for i,(x,c) in enumerate(zip(range(408,500,20),['#3a4a3a','#5a3a22','#4a3a2a','#2a3a44','#5a4a2a'])))
    # lámpara colgante sobre la mesa
    b += '<path d="M376 0V150" stroke="#000" stroke-width="2"/><path d="M356 150H396L406 172H346Z" fill="#0e0e0e"/><path d="M356 150H396L398 156H354Z" fill="#5a4a3a"/>'
    # Aitor sentado (detrás de la mesa)
    if gente: b += '<clipPath id="tbl"><rect x="0" y="0" width="800" height="340"/></clipPath>'
    if gente and not mesa: b += f'<g clip-path="url(#tbl)">{aitor_casa(380, 478, .8)}</g>'
    if mesa: b += f'<g clip-path="url(#tbl)">{aitor_casa(318, 478, .8)}<g transform="translate(470 445)">{resp(PJ.NF(PJ.candela_sin), "Candela", 470)}</g></g>'
    # mesa
    b += '<rect x="226" y="330" width="300" height="16" fill="#4a2e18"/><rect x="226" y="346" width="300" height="12" fill="#2a1a0e"/>'
    b += '<rect x="240" y="358" width="12" height="118" fill="#2a1a0e"/><rect x="500" y="358" width="12" height="118" fill="#2a1a0e"/>'
    b += '<ellipse cx="376" cy="476" rx="170" ry="12" fill="#000" opacity=".45"/>'
    # cosas de la mesa
    b += '<ellipse cx="268" cy="328" rx="26" ry="9" fill="#a8763a"/><path d="M250 324q18-8 36 0" stroke="#6a4a2a" stroke-width="1.5" fill="none"/>'
    b += '<path d="M314 316h20l-2 16h-16z" fill="#d8d2c6"/><path d="M334 320q6 2 0 8" stroke="#d8d2c6" stroke-width="2" fill="none"/>'
    b += '<path d="M448 316h20l-2 16h-16z" fill="#d8d2c6"/><path d="M448 320q-6 2 0 8" stroke="#d8d2c6" stroke-width="2" fill="none"/>'
    b += '<g transform="rotate(-4 400 330)"><path d="M366 322h34v14h-34zM400 322h34v14h-34z" fill="#e0d6be" stroke="#6a5a42" stroke-width=".8"/>'
    for l in range(4): b += f'<path d="M370 {325+l*3}h26M404 {325+l*3}h{24-l*3}" stroke="#4a3a2a" stroke-width=".7"/>'
    b += '</g>'
    b += '<circle cx="498" cy="331" r="5" fill="#c9a24a" stroke="#6e5320"/><path d="M495 331h6M498 328v6" stroke="#8a6a2a" stroke-width=".6"/>'
    b += '<text x="498" y="332.4" text-anchor="middle" font-size="1.6" fill="#3a2a10" font-family="Georgia">PortAventura</text>'
    # Candela de pie junto a la ventana
    if gente and not mesa: b += candela(628, 484, .9)
    if mesa: b += '<rect x="556" y="68" width="154" height="154" fill="#0a0e14" opacity=".7"/>'
    # despensa (puerta entreabierta, a oscuras)
    b += '<rect x="716" y="246" width="84" height="232" fill="#0c0806"/>'
    b += '<g class="ol"><path d="M724 280h76M724 330h76" stroke="#5a3a22" stroke-width="5"/><rect x="742" y="258" width="34" height="22" rx="2" fill="#a3271c"/><text x="759" y="272" text-anchor="middle" font-size="6" fill="#f0e0b0" font-family="Georgia">GALLETAS</text>'
    b += '<rect x="732" y="306" width="16" height="24" fill="#6a7a5a"/><rect x="756" y="300" width="14" height="30" fill="#8a6a3a"/></g>'
    b += '<path d="M716 246l-30 10v228l30-6z" fill="#3a2414"/><circle cx="694" cy="370" r="3" fill="#c9a24a"/>'
    b += '<rect x="716" y="246" width="84" height="232" fill="#000" class="ob" opacity=".85"/>'
    if gente: b += f'<g class="txoP" opacity="0"><path d="M800 250L700 500H800z" fill="#ffd28a" opacity=".18"/>{fig(TXOMIN, 760, 430, 1.7)}</g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .62, [(110,320,230,210,1),(376,250,250,200,1),(633,150,110,110,.5)], [(97,332,170,'fire',.5,0),(376,165,190,'warm',.45,26)], humo=.16, tono=.12)
    return wrap(b)
SVG['cocina'] = cocina(); SVG['cocinaMesa'] = cocina(mesa=True)

# ======================= PORTAL =======================
def portal():
    # escalera de vecinos: pared de cal sucia, desconchones, bombilla pelada
    b = '<rect width="800" height="500" fill="#2a2520"/>'
    b += '<rect x="232" y="0" width="568" height="446" fill="#3a332c"/>'
    b += ''.join(f'<path d="M{x} {y}q{w*.4} -6 {w} 2q-4 {h*.6} -{w*.3} {h}q-{w*.5} 4 -{w*.7} -{h*.4}z" fill="#2c2620" opacity=".35"/>' for x,y,w,h in [(640,90,60,40),(260,300,50,60),(700,330,40,50),(600,40,30,22)])
    b += '<path d="M232 380H800" stroke="#2a241e" stroke-width="2"/><rect x="232" y="380" width="568" height="66" fill="#2e2822"/>'
    b += '<path d="M0 0h230v500H0z" fill="#26201b"/>'
    for k in range(7):
        y = 300 + k*28
        b += f'<rect x="0" y="{y}" width="{230-k*14}" height="28" fill="#3e3832"/><path d="M0 {y}h{230-k*14}" stroke="#5a524a" stroke-width="2"/>'
    b += '<path d="M10 300 L200 250" stroke="#1a1612" stroke-width="5"/>' + ''.join(f'<path d="M{20+i*36} {297-i*9.5}v28" stroke="#1a1612" stroke-width="2"/>' for i in range(5))
    b += '<path d="M232 0V500" stroke="#16120e" stroke-width="6"/>'
    # Aitor bajando, de espaldas, poniéndose la gorra
    b += """<g transform="translate(120 360) scale(.62)">
 <path d="M-40 -150q40-16 80 0l12 170h-104z" fill="#1e2228"/>
 <path d="M40 -146q20 -40 6 -86" stroke="#1e2228" stroke-width="20" fill="none" stroke-linecap="round"/>
 <ellipse cx="0" cy="-185" rx="27" ry="31" fill="#2a2018"/>
 <path d="M-26 -196q26-14 52 0l-2-16q-24-12-48 0z" fill="#14161a"/><path d="M-30 -196q30 6 60 0l-2 6q-28 6-56 0z" fill="#0a0b0d"/>
 <circle cx="44" cy="-232" r="9" fill="#a88470"/>
</g>"""
    # bombilla pelada colgando
    b += '<path d="M455 0V40" stroke="#0a0a0a" stroke-width="2"/><rect x="450" y="40" width="10" height="8" fill="#2a2a2a"/><ellipse class="a-parpadeo" cx="455" cy="54" rx="7" ry="9" fill="#ffe8b0"/>'
    # puerta de madera con rendija de luz
    b += '<rect x="330" y="80" width="250" height="360" fill="#2a1a0e" stroke="#120a05" stroke-width="8"/>'
    b += '<rect x="352" y="102" width="206" height="130" fill="none" stroke="#1a1008" stroke-width="5"/><rect x="352" y="256" width="206" height="160" fill="none" stroke="#1a1008" stroke-width="5"/>'
    b += '<path d="M360 110l40 120M500 270l40 130" stroke="#3a2614" stroke-width="2" opacity=".6"/>'
    b += '<circle cx="548" cy="260" r="7" fill="#a88a3a"/><rect x="460" y="196" width="30" height="8" rx="2" fill="#6a5222"/>'
    b += '<rect x="440" y="110" width="30" height="18" fill="#c8bca0"/><text x="455" y="122" text-anchor="middle" font-size="6" fill="#2a2018" font-family="Georgia">2º</text>'
    b += '<rect x="330" y="440" width="250" height="6" fill="#e8d8b0" opacity=".85"/>'
    b += '<rect x="330" y="446" width="250" height="40" fill="#e8d8b0" opacity=".08"/>'
    # suelo de baldosa y felpudo
    b += '<rect y="446" width="800" height="54" fill="#1e1a16"/>' + ''.join(f'<path d="M{x} 446 L{x*1.3-120} 500" stroke="#141210" stroke-width="1.5"/>' for x in range(240,800,40))
    b += '<g class="ol"><path d="M486 456l34-6 6 16-34 6z" fill="#e9dfc7"/><path d="M492 460l20-3M494 465l16-3" stroke="#6a5a42" stroke-width="1"/></g>'
    b += '<rect x="360" y="452" width="190" height="34" rx="3" fill="#6a5030"/>'
    for k in range(18): b += f'<path d="M{366+k*10} 455v28" stroke="#4e3a20" stroke-width="2"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .6, [(455,120,260,260,1),(110,330,130,180,.6)], [(455,54,230,'warm',.4,20)], tono=.12)
    return wrap(b)
SVG['portal'] = portal()

# ======================= LA NOTA (primer plano) =======================
def nota():
    b = '<rect width="800" height="500" fill="#2a1d14"/>'
    for k in range(0, 500, 46): b += f'<path d="M0 {k}H800" stroke="#1e140d" stroke-width="3"/>'
    b += '<g transform="rotate(-4 400 250)">'
    # papel caro con la esquina de arriba a la derecha recortada
    b += '<path d="M190 70H590L620 100V430H190z" fill="#efe6d0"/><path d="M190 70H590L620 100V430H190z" fill="#000" filter="url(#paperT)"/>'
    b += '<path d="M590 70L620 100" stroke="#b8aa88" stroke-width="1.5"/>'
    b += '<text x="604" y="92" font-size="7" fill="#5a4a3a" font-family="Georgia" transform="rotate(45 604 92)">…ETA</text>'
    b += '<path d="M250 150q120-6 300 4M240 300q160 8 320-2" stroke="#d8cdb2" stroke-width="1" fill="none"/>'
    txt = ['NO FUE UN', 'SUICIDIO.', 'QUE LO MIRE', 'LA ARGENTINA.']
    for k, t in enumerate(txt):
        b += f'<text x="405" y="{170+k*62}" text-anchor="middle" font-size="40" fill="#3a3a3e" font-family="Special Elite,Courier New,monospace" letter-spacing="2">{t}</text>'
    b += '</g><rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(b)
SVG['nota'] = nota()

# ======================= PERSONAJES DEL FARO =======================
GUARDIA = """<g>
 <ellipse cx="0" cy="0" rx="34" ry="6" fill="#000" opacity=".45"/>
 <rect x="-14" y="-70" width="11" height="68" fill="#1e2420"/><rect x="3" y="-70" width="11" height="68" fill="#1a201c"/>
 <path d="M-34 -60q-2-118 34-128q36 10 34 128z" fill="#2d3a33"/><path d="M-28 -70q0-100 28-110" fill="none" stroke="#1a221e" stroke-width="2"/>
 <rect x="-6" y="-196" width="12" height="14" fill="#b98f73"/>
 <ellipse cx="0" cy="-208" rx="14" ry="17" fill="url(#skin)"/>
 <path d="M-8 -200q8 4 16 0" stroke="#2a2018" stroke-width="3"/>
 <path d="M-14 -214q-2-22 14-24q16 2 14 24z" fill="#0b0c0d"/><path d="M6 -238q16-2 20 22l-10 2z" fill="#0b0c0d"/><path d="M-22 -213q22-9 46 0l-6 8q-17-6-34 0z" fill="#16181a"/><path d="M-10 -232q8-4 14 0" stroke="#3a3d40" stroke-width="1.5" fill="none"/>
 <path d="M28 -120v34" stroke="#2a2420" stroke-width="2"/><rect x="20" y="-90" width="16" height="22" rx="2" fill="#ffd28a" stroke="#2a2420" stroke-width="2"/>
</g>"""
GUARDIA = PJ.NF(PJ.guardia)
SALAZAR = """<g>
 <ellipse cx="0" cy="0" rx="50" ry="7" fill="#000" opacity=".45"/>
 <path d="M-30 0v-40q0-14 14-14h40v54h-14v-38h-26v38z" fill="#2f3236"/>
 <path d="M-30 -6h16M10 0h14" stroke="#1a2a30" stroke-width="7"/>
 <path d="M-26 -50q26-80 52 0z" fill="#4a4c50"/>
 <path d="M22 -96q20 20 26 54" stroke="#4a4c50" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="48" cy="-40" r="5" fill="url(#skin)"/>
 <rect x="-5" y="-118" width="10" height="12" fill="#c9a084"/>
 <ellipse cx="0" cy="-128" rx="13" ry="15" fill="url(#skin)"/>
 <circle cx="-5" cy="-130" r="4" fill="none" stroke="#2a2a2a" stroke-width="1.4"/><circle cx="6" cy="-130" r="4" fill="none" stroke="#2a2a2a" stroke-width="1.4"/><path d="M-1 -130h3" stroke="#2a2a2a"/>
 <path d="M-6 -119q6 3 12 0" stroke="#7a4f3f" stroke-width="1.4" fill="none"/>
 <ellipse cx="0" cy="-140" rx="19" ry="4" fill="#151515"/><path d="M-11 -141q0-16 11-16t11 16z" fill="#1c1c1c"/>
 <g><rect x="52" y="-22" width="40" height="22" rx="3" fill="#3a2414"/><path d="M52 -22l6-10h28l6 10" fill="#2a180c"/><rect x="60" y="-30" width="4" height="8" fill="#c9c9c9"/></g>
</g>"""
SALAZAR_OLD = SALAZAR
SALAZAR = PJ.NF(PJ.salazar_k)
IBARRA = """<g>
 <ellipse cx="0" cy="0" rx="44" ry="7" fill="#000" opacity=".45"/>
 <rect x="-18" y="-76" width="14" height="74" fill="#2a2420"/><rect x="4" y="-76" width="14" height="74" fill="#241f1b"/>
 <path d="M-40 -70q-6-110 40-118q46 8 40 118z" fill="#5a4630"/><path d="M0 -186v116" stroke="#3a2c1c" stroke-width="2"/>
 <g fill="#c9a24a"><circle cx="-6" cy="-150" r="2.5"/><circle cx="-6" cy="-125" r="2.5"/><circle cx="-6" cy="-100" r="2.5"/></g>
 <path d="M34 -170q16 30 10 66" stroke="#5a4630" stroke-width="15" fill="none" stroke-linecap="round"/>
 <rect x="34" y="-112" width="16" height="20" fill="#e9dfc7" stroke="#6a5a42"/>
 <rect x="-7" y="-200" width="14" height="14" fill="#c9a084"/>
 <ellipse cx="0" cy="-214" rx="18" ry="19" fill="url(#skin)"/>
 <circle cx="-7" cy="-216" r="2" fill="#2a2018"/><circle cx="7" cy="-216" r="2" fill="#2a2018"/>
 <path d="M-14 -204q14-8 28 0q-7 6-14 3q-7 3-14-3z" fill="#3a3a3a"/>
 <g transform="translate(0 -216) scale(1.25 1.15) translate(0 208)"><path d="M-14 -214q-2-22 14-24q16 2 14 24z" fill="#0b0c0d"/><path d="M6 -238q16-2 20 22l-10 2z" fill="#0b0c0d"/><path d="M-22 -213q22-9 46 0l-6 8q-17-6-34 0z" fill="#16181a"/><path d="M-10 -232q8-4 14 0" stroke="#3a3d40" stroke-width="1.5" fill="none"/></g>
</g>"""
IBARRA = PJ.NF(PJ.ibarra)
LEONOR = """<g>
 <ellipse cx="0" cy="0" rx="38" ry="6" fill="#000" opacity=".45"/>
 <path d="M-30 0q4-120 30-170q26 50 30 170z" fill="#121014"/>
 <path d="M-26 -60q26-130 52 0" fill="none" stroke="#2a2630" stroke-width="2"/>
 <path d="M-28 -168q28-16 56 0q4 24-4 40q-24 10-48 0q-8-16-4-40z" fill="#3a2e26"/>
 <rect x="-5" y="-186" width="10" height="14" fill="#d8c0a8"/>
 <ellipse cx="0" cy="-198" rx="13" ry="16" fill="#e2cbb4"/>
 <circle cx="-5" cy="-200" r="1.6" fill="#2a2018"/><circle cx="5" cy="-200" r="1.6" fill="#2a2018"/><path d="M-4 -190h8" stroke="#7a4f3f" stroke-width="1.2"/>
 <path d="M-20 -206q20-20 40 0v4h-40z" fill="#0c0b0d"/><ellipse cx="0" cy="-205" rx="24" ry="5" fill="#0c0b0d"/>
 <path d="M-18 -204q-2 16 2 26h32q4-10 2-26" fill="#000" opacity=".35"/>
</g>"""
LEONOR = PJ.NF(PJ.leonor)
import re as _re
def _muestra(fich, pre):
    t=open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), fich)).read()
    t=t[t.index('>',t.index('<svg'))+1:t.rindex('</svg>')]
    ids=set(_re.findall(r'id="([^"]+)"',t))
    for i in ids:
        t=t.replace(f'id="{i}"',f'id="{pre}{i}"').replace(f'url(#{i})',f'url(#{pre}{i})').replace(f'href="#{i}"',f'href="#{pre}{i}"')
    return t
import os as _os
def faro(leonor=False):
    t=_muestra('muestra_faro.svg','f2')
    t=t.replace('<polygon points="650,62 0,0 0,150" fill="url(#f2beam)"/>','<g class="a-giro"><polygon points="650,62 0,0 0,150" fill="url(#f2beam)"/>',1).replace('fill="url(#f2beam)" opacity=".7" filter="url(#f2blur8)"/>','fill="url(#f2beam)" opacity=".7" filter="url(#f2blur8)"/></g>',1)
    # la oscuridad la quita la linterna; huecos para el comisario y Aitor
    t=t.replace('<polygon points="650,62 0,0 0,150"','<ellipse cx="640" cy="410" rx="100" ry="130" fill="url(#f2hole)"/><ellipse cx="150" cy="420" rx="90" ry="110" fill="url(#f2hole)"/><ellipse cx="720" cy="410" rx="90" ry="120" fill="url(#f2hole)"/><polygon points="650,62 0,0 0,150"')
    # sin la franja gris de niebla a media altura (con la linterna se veía como una banda dura)
    t=_re.sub(r'<rect y="225" width="800" height="50"[^>]*/>','',t)
    t=t.replace('opacity=".78" mask="url(#f2dark)"/>','opacity=".78" mask="url(#f2dark)" class="ob"/>')
    # la ficha del Casino en la mano, tapada por las algas (se apartan con el dedo)
    alg='<path d="M300 440 q-8 6 -18 4 q6 6 18 0 q-4 8 -14 10" stroke="#3e5a34" stroke-width="2.5" fill="none"/>'
    assert alg in t
    t=t.replace(alg,'<rect x="290" y="432" width="12" height="9" rx="2" fill="#a3271c"/><text x="296" y="439.4" text-anchor="middle" font-size="5" fill="#f0d8a0" font-family="Georgia">C</text>'
      '<g id="algas"><path d="M276 444q14-22 40-12q-8 8-4 18q-18-6-36-6z" fill="#22381f"/><path d="M280 446q14-12 32-8M286 450q12-5 24-3" stroke="#142a12" stroke-width="3" fill="none"/><path d="M272 438q12-4 22 4" stroke="#2e4a28" stroke-width="5" fill="none"/></g>')
    # huellas de bota en las rocas del primer plano (solo con luz)
    # huellas de bota claveteada, negras, que van desde el agua hacia el muerto (solo con la linterna)
    import math as _m
    def _bota(x,y,ang):
        g=f'<g transform="translate({x} {y}) rotate({ang}) scale(1.25)"><ellipse cx="4" cy="0" rx="10" ry="5.5" fill="#050505"/><ellipse cx="-10" cy="0" rx="4.5" ry="4.5" fill="#050505"/>'
        g+=''.join(f'<circle cx="{dx}" cy="{dy}" r="1" fill="#3a3a3a"/>' for dx,dy in [(10,-2),(10,2),(5,-3.5),(5,3.5),(0,-3),(0,3),(-10,-2),(-10,2)])
        return g+'</g>'
    x0,y0,x1,y1=34,494,214,462
    ang=_m.degrees(_m.atan2(y1-y0,x1-x0));nx,ny=-_m.sin(_m.radians(ang)),_m.cos(_m.radians(ang))
    extra='<g class="ol" opacity=".9">'+''.join(_bota(x0+(x1-x0)*k/4+nx*(7 if k%2 else -7), y0+(y1-y0)*k/4+ny*(7 if k%2 else -7), ang) for k in range(5))+'</g>'
    extra+='<rect x="20" y="440" width="180" height="60" fill="#000" class="ob" opacity=".55"/>'
    # verja con candado, el comisario y Aitor
    extra+='<g stroke="#0a0a0a" stroke-width="3"><path d="M738 352v96M790 352v96"/>' + ''.join(f'<path d="M{x} 362v84"/>' for x in range(748, 790, 9)) + '<path d="M738 364h52M738 440h52"/></g>'
    extra+='<path d="M752 392a6 6 0 1 1 0 .1" fill="none" stroke="#8a6a2a" stroke-width="2.5"/><rect x="746" y="396" width="12" height="10" rx="1" fill="#8a6a2a"/>'
    extra+=fig(IBARRA, 620, 470, .64)
    extra+=aitor(700, 476, .5)
    if leonor:
        # Leonor llega por la izquierda, lejos del doctor (si no, al tocarla se toca a él)
        extra+='<g class="cocheL"><g transform="translate(800 -36) scale(-1 1)"><path d="M720 490h80v-40h-50l-14 18h-16z" fill="#0a0a0a"/><circle cx="738" cy="492" r="9" fill="#030303"/><rect x="756" y="454" width="30" height="14" fill="#2a3a4a" opacity=".6"/><g class="farosL"><path d="M722 476L600 450v50z" fill="#fff3c4" opacity=".22"/><circle cx="723" cy="477" r="4" fill="#fff3c4"/></g></g></g>'
        extra+=fig(LEONOR, 150, 484, .64, cls='leoF')
    t=t.replace('<!-- niebla baja delante -->',extra+'<!-- niebla baja delante -->')
    t=t.replace('<rect width="800" height="500" fill="url(#f2vig)"/>','<circle cx="670" cy="408" r="60" fill="url(#f2warm)" opacity=".6"/><rect width="800" height="500" fill="url(#f2vig)"/>')
    return wrap(t)
SVG['faro'] = faro(); SVG['faroL'] = faro(True)

def trato():
    b = '<rect width="800" height="500" fill="#4a4c50"/>'
    b += '<g filter="url(#b5)" opacity=".7"><path d="M0 300q200-20 400 0t400 0V500H0z" fill="#2a2622"/><path d="M300 320q70-20 150-6l6 18q-80 10-160 2z" fill="#d6d2c6"/><rect x="620" y="60" width="40" height="160" fill="#d8d4cc"/></g>'
    b += '<rect width="800" height="500" filter="url(#fog)" opacity=".5"/>'
    b += fig(LEONOR, 180, 500, 1.9)
    b += f'<g transform="translate({400-205*1.2} {560-462*1.2}) scale(1.2)">{resp(tAit(AITOR_CASA), "Aitor", 400)}</g>'
    b += '<path d="M330 420q-14 6-10 20q14 6 24-2z" fill="#1d2026"/>'
    b += fig(IBARRA, 630, 520, 1.85)
    b += '<rect width="800" height="500" fill="url(#rain)"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .5, [(400,300,380,300,1)])
    return wrap(b)
SVG['trato'] = trato()

def noche():
    c = cocina(False)
    c = c.replace('<rect width="800" height="500" fill="url(#vig)"/></svg>',
      '<rect width="800" height="500" fill="#05070c" opacity=".72"/>'
      '<rect x="62" y="310" width="70" height="44" fill="#ff7a20" opacity=".5"/>'
      '<circle class="verde" cx="572" cy="190" r="4" fill="#5dff8a" opacity="0"/>'
      '<rect width="800" height="500" fill="url(#vig)"/></svg>')
    return c
SVG['noche'] = noche()

# ======================= PERIÓDICO GENÉRICO =======================
def diario(fecha, titular, a_tit, a_grab, a_txt, b_tit, b_grab, b_txt, ads, breve_tit, breve, pie):
    ink = '#1f1a14'
    b = '<rect width="800" height="500" fill="#0b0908"/><g class="diarioG"><g transform="rotate(1 400 250)">'
    b += '<rect x="96" y="14" width="608" height="476" fill="#e6dcc2"/><rect x="96" y="14" width="608" height="476" fill="#000" filter="url(#paperT)"/>'
    b += '<rect x="96" y="14" width="608" height="476" fill="none" stroke="#c9bb98" stroke-width="2"/>'
    b += f'<text x="400" y="66" text-anchor="middle" font-family="Limelight,Georgia,serif" font-size="46" fill="{ink}" letter-spacing="3">EL FARO DE ALTAMAR</text>'
    b += f'<path d="M116 78H684M116 100H684" stroke="{ink}" stroke-width="1.5"/>'
    b += f'<text x="120" y="94" font-size="11" fill="{ink}" font-family="Georgia">Diario de la mañana</text>'
    b += f'<text x="400" y="94" text-anchor="middle" font-size="11" fill="{ink}" font-family="Georgia">{fecha}</text>'
    b += f'<text x="680" y="94" text-anchor="end" font-size="11" fill="{ink}" font-family="Georgia">10 céntimos</text>'
    b += f'<text x="400" y="138" text-anchor="middle" font-size="25" textLength="560" lengthAdjust="spacingAndGlyphs" fill="{ink}" font-family="Georgia" font-weight="bold">{titular}</text>'
    b += f'<path d="M116 152H684" stroke="{ink}"/>'
    b += f'<text x="120" y="176" font-size="15.5" fill="{ink}" font-family="Georgia" font-weight="bold">{a_tit}</text>'
    b += f'<g transform="translate(118 186)"><rect width="250" height="104" fill="#d3c7a8"/>{a_grab}</g>'
    for k,t in enumerate(a_txt): b += f'<text x="120" y="{310+k*14}" font-size="10.5" fill="{ink}" font-family="Georgia">{t}</text>'
    b += f'<path d="M382 162V480" stroke="{ink}" stroke-width=".8"/>'
    b += f'<text x="396" y="178" font-size="15.5" fill="{ink}" font-family="Georgia" font-weight="bold">{b_tit}</text>'
    b += f'<g transform="translate(396 188)"><rect width="286" height="96" fill="#d3c7a8"/>{b_grab}</g>'
    for k,t in enumerate(b_txt): b += f'<text x="396" y="{304+k*14}" font-size="10.5" fill="{ink}" font-family="Georgia">{t}</text>'
    b += f'<rect x="118" y="386" width="250" height="90" fill="none" stroke="{ink}"/>'
    (t1, l1), (t2, l2) = ads
    b += f'<text x="243" y="402" text-anchor="middle" font-size="8" fill="{ink}" font-family="Georgia" font-weight="bold">{t1}</text>'
    for k,t in enumerate(l1): b += f'<text x="243" y="{414+k*8}" text-anchor="middle" font-size="5.2" fill="{ink}" font-family="Georgia">{t}</text>'
    b += f'<path d="M136 430H350" stroke="{ink}" stroke-width=".6"/>'
    b += f'<text x="243" y="446" text-anchor="middle" font-size="7.5" fill="{ink}" font-family="Georgia" font-weight="bold">{t2}</text>'
    for k,t in enumerate(l2): b += f'<text x="243" y="{457+k*10}" text-anchor="middle" font-size="5.2" fill="{ink}" font-family="Georgia">{t}</text>'
    b += f'<rect x="396" y="386" width="286" height="90" fill="#ddd2b4" stroke="{ink}"/>'
    b += f'<text x="539" y="402" text-anchor="middle" font-size="8" fill="{ink}" font-family="Georgia" font-weight="bold">{breve_tit}</text>'
    for k,t in enumerate(breve): b += f'<text x="539" y="{418+k*10}" text-anchor="middle" font-size="5.6" fill="{ink}" font-family="Georgia" font-style="italic">{t}</text>'
    b += f'<text x="539" y="468" text-anchor="middle" font-size="5" fill="{ink}" font-family="Georgia">{pie}</text>'
    b += '</g></g>'
    return wrap(b)

ink = '#1f1a14'
G_FARO = f'<path d="M20 100q60-20 120-6t110 6V104H20z" fill="{ink}"/><path d="M180 20h22l6 70h-34z" fill="{ink}"/><rect x="183" y="10" width="16" height="10" fill="{ink}"/><path d="M200 15l46-10v20z" fill="#8a8070"/><path d="M60 84q20-8 50-2l2 8q-28 4-52 0z" fill="#e6dcc2"/>'
G_PALACE = f'<rect x="40" y="30" width="200" height="66" fill="{ink}"/><path d="M30 32l110-26 110 26z" fill="{ink}"/>' + ''.join(f'<rect x="{56+i*36}" y="44" width="16" height="22" fill="#d3c7a8"/>' for i in range(6)) + '<rect x="128" y="70" width="28" height="26" fill="#d3c7a8"/>'
SVG['periodico2'] = diario('Viernes, 2 de diciembre de 1927', 'HALLADO MUERTO DON JULIÁN ARRIETA AL PIE DEL FARO',
  'La policía apunta a un suicidio', G_FARO,
  ['El comisario Ibarra da el caso por cerrado.','El doctor Salazar certificó la muerte «a las','tres de la madrugada, por la caída». La empresa','de Don Julián estaba en la ruina, y los','vecinos hablan de un hombre «hundido».'],
  'La viuda no recibe visitas', G_PALACE,
  ['Doña Leonor Arrieta guarda luto en el palacete.','Se comenta en el barrio que el seguro de vida','de Don Julián se subió hace apenas un mes.','Su hijo Íñigo no ha querido hablar con este','diario. Su hija Clara, tampoco.'],
  [('POMPAS FÚNEBRES OLAZABAL', ['Coches de caballos y de motor.','Discreción absoluta. Calle del Farol, 3.']),
   ('SIDRERÍA EL ANCLA', ['Esta noche, bertsolaris. Se fía a los huelguistas.'])],
  'ECOS DEL BARRIO',
  ['Una señorita argentina fue vista ayer en el faro,','tomando notas junto al cuerpo. Doña Puri insiste:','«formal, lo que se dice formal, no es». Los','estibadores, en asamblea hoy a mediodía en el muelle.'],
  'Mar de fondo. Niebla por la mañana. Pleamar a las 2:10.')

# ======================= EL MUELLE =======================
ESTIBADOR = """<g>
 <rect x="-12" y="-60" width="10" height="58" fill="#2a2622"/><rect x="2" y="-60" width="10" height="58" fill="#24201c"/>
 <path d="M-14 -2h12v4h-14zM2 -2h12l2 4h-14z" fill="#111"/>
 <path d="M-20 -130q20-10 40 0l6 72h-52z" fill="COL"/>
 <path d="M-22 -104q22 12 44 0" stroke="COL2" stroke-width="12" stroke-linecap="round" fill="none"/>
 <rect x="-5" y="-142" width="10" height="12" fill="#b98f73"/><ellipse cx="0" cy="-152" rx="11" ry="13" fill="url(#skin)"/>
 <path d="M-12 -158q12-12 24 0q2 4-2 4h-20q-4 0-2-4z" fill="#1d1d1d"/><path d="M8 -156l8 2" stroke="#1d1d1d" stroke-width="3"/>
</g>"""
ESTIBADOR = PJ.NF(PJ.estibador)
MATEO = """<g>
 <ellipse cx="0" cy="0" rx="40" ry="6" fill="#000" opacity=".45"/>
 <rect x="-17" y="-80" width="14" height="76" fill="#3a3630"/><rect x="3" y="-80" width="14" height="76" fill="#34302a"/>
 <path d="M-20 -6h18v8h-20zM3 -6h18l3 8h-21z" fill="#1a1410"/><g fill="#9a9a9a"><circle cx="-16" cy="1" r="1"/><circle cx="-11" cy="1" r="1"/><circle cx="-6" cy="1" r="1"/><circle cx="7" cy="1" r="1"/><circle cx="12" cy="1" r="1"/><circle cx="17" cy="1" r="1"/></g>
 <path d="M-30 -170q30-12 60 0l8 92h-76z" fill="#d6cfc0"/>
 <path d="M-14 -170l-4 92M14 -170l4 92" stroke="#5a3a22" stroke-width="4"/>
 <path d="M-32 -132q32 16 64 0" stroke="#d6cfc0" stroke-width="18" stroke-linecap="round" fill="none"/><path d="M-30 -128q30 14 60 0" stroke="#c9b09a" stroke-width="6" stroke-linecap="round" fill="none"/>
 <rect x="-7" y="-186" width="14" height="16" fill="#c9a084"/>
 <ellipse cx="0" cy="-198" rx="16" ry="18" fill="url(#skin)"/>
 <path d="M-17 -204q2-20 17-20q16 0 17 20q-6-8-17-9q-11 1-17 9z" fill="#d8b860"/>
 <circle cx="-6" cy="-198" r="2" fill="#2a2018"/><circle cx="6" cy="-198" r="2" fill="#2a2018"/>
 <path d="M-6 -188q6 2 12 0" stroke="#7a4f3f" stroke-width="1.6" fill="none"/><path d="M-10 -192q10-3 20 0" stroke="#b89a50" stroke-width="2" fill="none"/>
</g>"""
MATEO = PJ.NF(PJ.mateo)
def est(x, y, s, col, col2, flip=False):
    g = ESTIBADOR.replace('COL2', col2).replace('COL', col)
    return fig(g, x, y, s, flip)

def muelle():
    b = '<linearGradient id="fogsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e2428"/><stop offset="1" stop-color="#4a4c4a"/></linearGradient>'
    b += '<rect width="800" height="500" fill="url(#fogsky)"/>'
    # grúas al fondo
    b += '<g fill="none" stroke="#3a3c3e" stroke-width="6"><path d="M90 300V60l140 20M90 120l120 -40"/><path d="M620 300V40l-150 30M620 110l-130-30"/></g><path d="M226 80v80" stroke="#3a3c3e" stroke-width="2"/><path d="M474 70v70" stroke="#3a3c3e" stroke-width="2"/>'
    b += '<path d="M0 236 L110 196 L170 212 L260 176 L340 204 L460 190 L560 172 L680 198 L800 186 V252 H0Z" fill="#141a1e" opacity=".9"/>'
    # agua
    b += '<rect y="250" width="800" height="90" fill="#1a262c"/>'
    b += '<g class="a-agua">'
    for k in range(4): b += f'<path d="M-160 {262+k*20}q40-6 80 0' + 't80 0'*11 + '" stroke="#5a6a72" stroke-width="1.5" fill="none"/>'
    b += '</g>'
    # barcas amarradas (la Gaviota, sin farol)
    def barca(x, col, nombre, farol=True, w=120):
        s = f'<path d="M{x} 270h{w}l-14 22h-{w-28}z" fill="{col}"/><path d="M{x+w/2} 270v-60" stroke="#2a2622" stroke-width="3"/>'
        if farol: s += f'<rect x="{x+w/2-4}" y="206" width="8" height="10" fill="#e8e2d0" stroke="#2a2622"/>'
        else: s += f'<path d="M{x+w/2} 210h6v4" stroke="#2a2622" stroke-width="1.5" fill="none"/>'
        s += f'<text x="{x+w/2}" y="284" text-anchor="middle" font-size="5" fill="{"#8a8780" if nombre == "GAVIOTA" else "#e8e2d0"}" font-family="Georgia" letter-spacing="1">{nombre}</text>'
        return s
    for k, bc in enumerate([barca(150, '#3a5a6a', 'SAN TELMO'), barca(300, '#f0ece0', 'GAVIOTA', False, 100), barca(440, '#6a3a2a', 'ARANTZAZU')]):
        b += f'<g class="a-barca" style="animation-delay:-{k*1.3}s">{bc}</g>'
    b += '<g class="a-gaviota"><path d="M0 0q7-7 14 0q7-7 14 0" stroke="#2a2a2a" stroke-width="2.2" fill="none"/></g>'
    b += '<path d="M330 270q-10 20-24 30" stroke="#2a2622" stroke-width="1.5" fill="none"/>'
    # muelle
    b += '<rect y="320" width="800" height="180" fill="#2a2724"/><rect y="330" width="800" height="170" fill="url(#cob)" opacity=".35"/><path d="M0 320H800" stroke="#2a2622" stroke-width="5"/>'
    for k in range(0, 800, 60): b += f'<path d="M{k} 320v180" stroke="#4a463f" stroke-width="2"/>'
    b += '<rect x="250" y="310" width="16" height="18" rx="4" fill="#2a2622"/><rect x="540" y="310" width="16" height="18" rx="4" fill="#2a2622"/>'
    b += ''.join(f'<path d="M{x} 320 L{x*1.4-160} 500" stroke="#1a1816" stroke-width="2"/>' for x in range(0,800,70))
    b += '<path d="M258 318 q30 30 80 26 M548 318 q-20 40 -70 30" stroke="#4a3a24" stroke-width="3" fill="none"/>'
    b += '<ellipse cx="330" cy="470" rx="70" ry="6" fill="#3a4a52" opacity=".5"/><ellipse cx="690" cy="440" rx="50" ry="5" fill="#3a4a52" opacity=".5"/><rect width="800" height="500" fill="url(#rain)" opacity=".5"/>'
    # cajas de conservas
    b += '<g><rect x="40" y="350" width="70" height="44" fill="#7a5a34"/><rect x="50" y="320" width="56" height="32" fill="#8a6a3e"/><text x="75" y="378" text-anchor="middle" font-size="7" fill="#2a1d10" font-family="Georgia">ARRIETA</text></g>'
    # caseta con la pizarra
    b += '<rect x="640" y="200" width="150" height="150" fill="#4a3424"/><path d="M630 204l85-34 85 34z" fill="#2a1d14"/>'
    b += '<rect x="660" y="228" width="80" height="58" fill="#1e2a24" stroke="#6a4a2a" stroke-width="4"/>'
    for k in range(5): b += f'<path d="M668 {242+k*9}h{30+(k*13)%34}" stroke="#d8d6cc" stroke-width="1.4" opacity=".7"/>'
    b += '<rect x="752" y="260" width="28" height="90" fill="#2a1d14"/>'
    # estibadores en huelga
    cols = [('#3a4652', '#34404a'), ('#5a4a3a', '#4e3f30'), ('#2e3a30', '#283228'), ('#4a3a40', '#40323a'), ('#36414a', '#30393f')]
    for i, (x, s) in enumerate([(120, .95), (175, 1.02), (228, .96), (455, 1.0), (510, .94)]):
        b += est(x, 440, s, *cols[i], flip=i % 2 == 1)
    # Mateo en primer plano
    b += fig(MATEO, 592, 470, 1.05)
    b += '<rect width="800" height="300" filter="url(#fog)" opacity=".35"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .42, [(400,390,460,200,1),(700,270,120,120,.6)], tono=.1)
    return wrap(b)
SVG['muelle'] = muelle()

# ======================= LA PIZARRA DE TURNOS (puzle) =======================
def pizarra():
    b = '<pattern id="plkG" width="56" height="500" patternUnits="userSpaceOnUse"><rect width="56" height="500" fill="#262420"/><rect width="3" height="500" fill="#121110"/><path d="M18 0q6 130 -2 250q-4 120 2 250M40 0q-4 100 2 200" stroke="#1c1a17" stroke-width="1.4" fill="none"/><circle cx="30" cy="80" r="2" fill="#0e0d0c"/><circle cx="30" cy="420" r="2" fill="#0e0d0c"/></pattern><rect width="800" height="500" fill="url(#plkG)"/>'
    b += '<path d="M40 40 q-24 50 0 100 q24 50 0 100 q-24 50 0 100" stroke="#6a5432" stroke-width="8" fill="none"/><path d="M40 40 q-24 50 0 100 q24 50 0 100 q-24 50 0 100" stroke="#3a2c18" stroke-width="8" stroke-dasharray="3 6" fill="none"/><circle cx="40" cy="34" r="6" fill="#3a3a3a"/>'
    b += '<path d="M756 0V70" stroke="#000" stroke-width="2"/><path d="M742 70h28l5 40h-38z" fill="#16140f"/><rect x="747" y="78" width="18" height="24" fill="#ffd88a"/><path d="M747 78h18M756 78v24" stroke="#16140f" stroke-width="2"/>'
    b += '<rect x="98" y="40" width="620" height="420" fill="#000" opacity=".45"/>'
    b += '<rect x="90" y="30" width="620" height="420" fill="#6a4a2a"/><rect x="104" y="44" width="592" height="392" fill="#1f2c26"/>'
    b += '<rect x="104" y="44" width="592" height="392" fill="#000" opacity=".15" filter="url(#paperT)"/>'
    b += '<path d="M90 30h620l-14 14H104z" fill="#8a6a40"/><path d="M90 30v420l14-14V44z" fill="#7a5a34"/><path d="M710 30v420l-14-14V44z" fill="#4a321a"/><path d="M90 450h620l-14-14H104z" fill="#3a2614"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#1a120a"/>' for x in (97,703) for y in (60,240,420))
    b += '<radialGradient id="tiza"><stop offset="0" stop-color="#e2e0d6" stop-opacity=".09"/><stop offset="1" stop-color="#e2e0d6" stop-opacity="0"/></radialGradient>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#tiza)"/>' for x,y,rx,ry in [(220,90,160,50),(560,130,140,60),(300,300,200,70),(600,380,150,50),(400,200,240,90)])
    b += '<rect x="180" y="452" width="440" height="14" fill="#5a3e22"/><rect x="180" y="452" width="440" height="3" fill="#8a6a40"/><rect x="240" y="444" width="28" height="8" rx="4" fill="#e8e4d8"/><rect x="278" y="446" width="16" height="6" rx="3" fill="#d8d4c8"/><rect x="520" y="438" width="40" height="14" rx="3" fill="#6a5a42"/><rect x="520" y="448" width="40" height="4" fill="#c8c4b8" opacity=".6"/>'
    ch = '#e2e0d6'
    b += f'<text x="400" y="88" text-anchor="middle" font-size="26" fill="{ch}" font-family="Special Elite,Courier New,monospace">GUARDIA DE AMARRAS</text>'
    b += f'<text x="400" y="114" text-anchor="middle" font-size="15" fill="{ch}" font-family="Special Elite,Courier New,monospace" opacity=".85">noche del 30 de noviembre</text>'
    slots = [('23:00 – 1:00', 160), ('1:00 – 3:00', 222), ('3:00 – 5:00', 284), ('5:00 – 7:00', 346)]
    frag = ['…teo', 'K…l…', '…ixen…', 'P…tx…']
    for i, (h, y) in enumerate(slots):
        b += f'<text x="150" y="{y+8}" font-size="20" fill="{ch}" font-family="Special Elite,Courier New,monospace">{h}</text>'
        b += f'<path d="M360 {y+12}h300" stroke="{ch}" stroke-width="1.5" opacity=".5"/>'
        # restos de tiza borrada (se leen con la lupa)
        b += f'<g opacity=".28"><path d="M372 {y-4}q60-14 140 4q60 10 120-6" stroke="{ch}" stroke-width="14" fill="none" opacity=".25"/></g>'
        b += f'<text x="392" y="{y+6}" font-size="9" fill="{ch}" font-family="Special Elite,Courier New,monospace" opacity=".45">{frag[i]}</text>'
        b += f'<text class="slot" data-i="{i}" x="520" y="{y+8}" font-size="22" fill="#f3dc9a" font-family="Special Elite,Courier New,monospace"></text>'
    b += f'<text x="150" y="410" font-size="11" fill="{ch}" font-family="Special Elite,Courier New,monospace" opacity=".7">Andoni: de baja (mano).   Firma: el capataz.</text>'
    b += f'<text x="604" y="418" font-size="6.5" fill="{ch}" font-family="Special Elite,Courier New,monospace" opacity=".55" transform="rotate(-8 604 418)">Mateo deja la guardia 0:00</text>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .5, [(400,250,470,330,1),(756,90,90,90,.8)], [(756,90,280,'warm',.35,22)], tono=.06)
    return wrap(b)
SVG['pizarra'] = pizarra()

# ======================= DÍA 3 =======================
G_ASAMBLEA = f'<path d="M0 104V70h250v34z" fill="{ink}"/>' + ''.join(f'<circle cx="{20+i*24}" cy="60" r="8" fill="{ink}"/><path d="M{12+i*24} 70h16l2 34h-20z" fill="{ink}"/>' for i in range(10)) + f'<path d="M126 30l14-20 14 20z" fill="{ink}"/><rect x="120" y="30" width="40" height="20" fill="{ink}"/>'
G_FABRICA = f'<path d="M20 90V40l40-20v20l40-20v20l40-20v70z" fill="{ink}"/><rect x="150" y="10" width="14" height="80" fill="{ink}"/><rect x="180" y="40" width="90" height="50" fill="{ink}"/><text x="225" y="70" text-anchor="middle" font-size="8" fill="#d3c7a8" font-family="Georgia">LUTO · CERRADO</text>'
SVG['periodico3'] = diario('Sábado, 3 de diciembre de 1927', 'TENSIÓN EN EL MUELLE: «ARRIETA TUVO LO QUE SE MERECÍA»',
  'Asamblea de estibadores', G_ASAMBLEA,
  ['Mateo «el Rubio» no se mordió la lengua ante','sus hombres: «Arrieta tuvo lo que se merecía».','Después, ya más calmado, pidió que «nadie','haga tonterías». La huelga sigue. Los barcos','de la conservera no se descargan.'],
  'La conservera, en manos de la viuda', G_FABRICA,
  ['Doña Leonor Arrieta tomará las riendas de','Conservas Arrieta hasta que se lea el','testamento. El notario, Sr. Etxeberria, no','confirma la fecha. La fábrica cierra tres','días por luto.'],
  [('CASINO DE ALTAMAR', ['Esta noche, ruleta y orquesta.','Se ruega etiqueta. Socios y señoritas.']),
   ('DISPENSARIO DEL PUERTO', ['Vacunas gratis los martes. Dr. R. Salazar.'])],
  'ECOS DEL BARRIO',
  ['La señorita argentina interrogó ayer a los estibadores','en pleno muelle. Doña Puri, escandalizada, ha','comprado otra libreta para apuntarlo todo. En El Ancla','dicen que el tabernero ya le guarda sitio.'],
  'Mar rizada. Lluvia por la tarde. Pleamar a las 2:50.')

PACO = """<g>
 <path d="M-46 0q-4-120 46-130q50 10 46 130z" fill="#3a2c24"/>
 <path d="M-30 -110h60l6 110h-72z" fill="#e8e2d4"/><path d="M-30 -110q30 10 60 0" stroke="#bfb7a6" stroke-width="2" fill="none"/>
 <path d="M44 -100q18 20 14 54" stroke="#3a2c24" stroke-width="18" fill="none" stroke-linecap="round"/><g class="a-vaso"><path d="M50 -66h18l-2 22h-14z" fill="#d8e4e0" opacity=".75"/><path d="M46 -52q12-10 26 -2l-4 10q-10-6-20 2z" fill="#e8e2d4"/></g><circle cx="58" cy="-44" r="9" fill="url(#skin)"/>
 <rect x="-9" y="-146" width="18" height="18" fill="#c9a084"/>
 <ellipse cx="0" cy="-162" rx="22" ry="24" fill="url(#skin)"/>
 <path d="M-22 -168q2 -18 22-18q20 0 22 18q-4-8-22-9q-18 1-22 9z" fill="#d8b89a" opacity=".6"/>
 <path d="M-24 -160q-4 8 0 16M24 -160q4 8 0 16" stroke="#5a4a3a" stroke-width="4" fill="none"/>
 <circle cx="-8" cy="-164" r="2.4" fill="#2a2018"/><circle cx="8" cy="-164" r="2.4" fill="#2a2018"/>
 <path d="M-18 -152q18-12 36 0q-9 8-18 4q-9 4-18-4z" fill="#3a2e26"/>
 <path d="M-8 -142q8 3 16 0" stroke="#7a4f3f" stroke-width="1.6" fill="none"/>
</g>"""
PACO = PJ.NF(PJ.paco)
def taberna():
    t=_muestra('muestra_bar.svg','t2')
    t=t.replace('<path d="M318 270','<path class="a-humoP" d="M318 270',1)
    # la lámpara de delante de la pizarra, a la derecha: entre el velero y las estanterías
    for x0,x1 in (('M250 62 V118','M385 62 V118'),('M234 118 H266 L274 140 H226Z','M369 118 H401 L409 140 H361Z'),('M234 118 H266 L268 124 H232Z','M369 118 H401 L403 124 H367Z'),('<ellipse cx="250" cy="144"','<ellipse cx="385" cy="144"'),('<circle cx="250" cy="146"','<circle cx="385" cy="146"')):
        t=t.replace(x0,x1)
    # pizarra de fiados en lugar del menú
    i=t.index('<g fill="#d6d6cc" font-family="Georgia,serif" font-size="11">');j=t.index('</g>',i)+4
    fi='<text x="245" y="128" text-anchor="middle" font-size="9" fill="#e2e0d6" font-family="Special Elite,Courier New">FIADOS</text>'
    for k,x in enumerate(['Koldo ... 4 sidras','Mateo ... 2 sidras (30-XI)','Patxi ... 1 txakoli','Bixente ... 6 sidras (!)']):
        fi+=f'<text x="200" y="{142+k*11}" font-size="6.4" fill="#e2e0d6" font-family="Special Elite,Courier New">{x}</text>'
    t=t[:i]+fi+t[j:]
    # diana en la pared, puerta de la trastienda y la sangre bajo los barriles
    # sin las redes de pesca: la diana va a la izquierda, a la altura de la cabeza de Paco (se puede jugar)
    i=t.index('<!-- red de pesca con corchos -->');j=t.index('<!-- pizarra -->')
    t=t[:i]+t[j:]
    add='<g id="dianaPared" transform="translate(100 192) scale(.8) translate(-650 -150)"><circle cx="650" cy="150" r="40" fill="#141414"/><circle cx="650" cy="150" r="32" fill="#cfc4a8"/><circle cx="650" cy="150" r="22" fill="#222"/><circle cx="650" cy="150" r="12" fill="#8a1d14"/><circle cx="650" cy="150" r="4" fill="#2a6a3a"/><path d="M640 132l-14-10M664 160l14 6M650 140l2-16" stroke="#c9a24a" stroke-width="2"/></g>'
    add+='<rect x="764" y="96" width="40" height="182" fill="#160d07" stroke="#0c0703" stroke-width="5"/><circle cx="772" cy="196" r="3" fill="#6a5222"/><text x="783" y="112" text-anchor="middle" font-size="5.5" fill="#8a7a5a" font-family="Georgia">PRIVADO</text>'
    t=t.replace('<!-- maqueta de barco -->',add+'<!-- maqueta de barco -->')
    sangre='<g class="ol"><path d="M14 476l30-34M26 486l12-40M10 452h40" stroke="#7a5a36" stroke-width="5"/><g fill="#8a1a12">'+''.join(f'<ellipse cx="{48+i*11}" cy="{462+(i%2)*7}" rx="{4+i%2}" ry="2.6"/>' for i in range(6))+'<ellipse cx="70" cy="476" rx="9" ry="3"/></g></g><path d="M0 500V420l120-10v90z" fill="#000" class="ob" opacity=".6"/>'
    t=t.replace('<!-- marinero A (gorra) -->',sangre+'<!-- marinero A (gorra) -->')
    t=t.replace('opacity=".8" mask="url(#t2dark)"/>','opacity=".8" mask="url(#t2dark)" class="ob"/>')
    i=t.index('<!-- barriles -->');j=t.index('\n',t.index('\n',i)+1)
    esc='<g><path d="M0 250 L118 404 L118 418 L0 268Z" fill="#2a170d"/>'+''.join(f'<path d="M{k*14} {250+k*18.3}h16v6h-16z" fill="#3a2214"/>' for k in range(9))+'<path d="M0 268 L118 418 V500 H0Z" fill="#0e0804"/><path d="M60 330 V500" stroke="#1e1009" stroke-width="6"/></g>'
    t=t[:i]+'<!-- escalera -->'+esc+t[j:]
    t=t.replace('<ellipse cx="702" cy="150" rx="90" ry="90" fill="url(#t2hole)" opacity=".7"/>','<ellipse cx="702" cy="150" rx="90" ry="90" fill="url(#t2hole)" opacity=".7"/><ellipse cx="782" cy="190" rx="50" ry="110" fill="url(#t2hole)" opacity=".7"/>')
    t=t.replace('<ellipse cx="702" cy="150" rx="90" ry="90" fill="url(#t2hole)" opacity=".7"/>','<ellipse cx="702" cy="150" rx="90" ry="90" fill="url(#t2hole)" opacity=".7"/><ellipse cx="100" cy="192" rx="70" ry="70" fill="url(#t2hole)" opacity=".7"/>')
    return wrap(t)
SVG['taberna'] = taberna()

def diana():
    b = '<rect width="800" height="500" fill="url(#plkC)"/>'
    b += '<rect x="196" y="40" width="408" height="420" rx="14" fill="#5a3e22"/><circle cx="365" cy="121" r="1.4" fill="#4a3218"/><circle cx="224" cy="81" r="2" fill="#3e2a14"/><circle cx="387" cy="342" r="1" fill="#4a3218"/><circle cx="309" cy="63" r="1" fill="#6e5030"/><circle cx="414" cy="79" r="1" fill="#3e2a14"/><circle cx="482" cy="261" r="1" fill="#4a3218"/><circle cx="263" cy="158" r="2" fill="#4a3218"/><circle cx="498" cy="75" r="2" fill="#4a3218"/><circle cx="403" cy="69" r="1" fill="#3e2a14"/><circle cx="485" cy="112" r="1.4" fill="#6e5030"/><circle cx="273" cy="320" r="1" fill="#4a3218"/><circle cx="357" cy="330" r="2" fill="#3e2a14"/><circle cx="252" cy="341" r="2" fill="#4a3218"/><circle cx="296" cy="234" r="1" fill="#4a3218"/><circle cx="564" cy="76" r="2" fill="#3e2a14"/><circle cx="516" cy="149" r="1.4" fill="#4a3218"/><circle cx="472" cy="262" r="1.4" fill="#6e5030"/><circle cx="499" cy="276" r="1.4" fill="#6e5030"/><circle cx="327" cy="450" r="1" fill="#4a3218"/><circle cx="599" cy="168" r="1" fill="#4a3218"/><circle cx="353" cy="312" r="1.4" fill="#6e5030"/><circle cx="573" cy="273" r="1.4" fill="#4a3218"/><circle cx="237" cy="104" r="2" fill="#6e5030"/><circle cx="284" cy="431" r="1.4" fill="#3e2a14"/><circle cx="450" cy="259" r="1" fill="#4a3218"/><circle cx="239" cy="435" r="2" fill="#4a3218"/><circle cx="360" cy="218" r="2" fill="#6e5030"/><circle cx="504" cy="298" r="2" fill="#6e5030"/><circle cx="235" cy="91" r="1.4" fill="#6e5030"/><circle cx="556" cy="384" r="1" fill="#3e2a14"/><circle cx="574" cy="403" r="1.4" fill="#4a3218"/><circle cx="495" cy="392" r="1.4" fill="#6e5030"/><circle cx="566" cy="241" r="2" fill="#6e5030"/><circle cx="211" cy="280" r="1.4" fill="#3e2a14"/><circle cx="512" cy="103" r="1.4" fill="#3e2a14"/><circle cx="311" cy="437" r="1.4" fill="#3e2a14"/><circle cx="578" cy="170" r="1.4" fill="#6e5030"/><circle cx="454" cy="85" r="1" fill="#6e5030"/><circle cx="405" cy="325" r="1.4" fill="#3e2a14"/><circle cx="420" cy="325" r="1.4" fill="#4a3218"/><circle cx="412" cy="227" r="2" fill="#6e5030"/><circle cx="318" cy="121" r="1" fill="#3e2a14"/><circle cx="277" cy="162" r="2" fill="#3e2a14"/><circle cx="206" cy="292" r="2" fill="#3e2a14"/><circle cx="334" cy="188" r="1" fill="#3e2a14"/><circle cx="414" cy="317" r="1.4" fill="#4a3218"/><circle cx="489" cy="207" r="1" fill="#4a3218"/><circle cx="463" cy="360" r="2" fill="#4a3218"/><circle cx="578" cy="71" r="1.4" fill="#4a3218"/><circle cx="486" cy="244" r="1.4" fill="#6e5030"/><circle cx="401" cy="97" r="1.4" fill="#4a3218"/><circle cx="405" cy="75" r="1" fill="#3e2a14"/><circle cx="306" cy="269" r="1" fill="#3e2a14"/><circle cx="374" cy="351" r="1" fill="#3e2a14"/><circle cx="200" cy="334" r="1" fill="#4a3218"/><circle cx="251" cy="230" r="2" fill="#3e2a14"/><circle cx="236" cy="150" r="2" fill="#6e5030"/><circle cx="276" cy="368" r="1.4" fill="#6e5030"/><circle cx="508" cy="230" r="1.4" fill="#3e2a14"/><circle cx="259" cy="293" r="1.4" fill="#6e5030"/><circle cx="447" cy="203" r="1" fill="#3e2a14"/><circle cx="252" cy="427" r="1.4" fill="#4a3218"/><circle cx="335" cy="289" r="2" fill="#3e2a14"/><circle cx="464" cy="55" r="1" fill="#4a3218"/><circle cx="385" cy="119" r="2" fill="#4a3218"/><circle cx="213" cy="432" r="2" fill="#6e5030"/><circle cx="529" cy="90" r="2" fill="#6e5030"/><circle cx="465" cy="231" r="1" fill="#6e5030"/><circle cx="595" cy="158" r="2" fill="#4a3218"/><circle cx="598" cy="301" r="1.4" fill="#4a3218"/><circle cx="314" cy="357" r="1" fill="#3e2a14"/><circle cx="405" cy="422" r="1" fill="#3e2a14"/><circle cx="465" cy="296" r="1.4" fill="#4a3218"/><circle cx="214" cy="58" r="1.4" fill="#6e5030"/><circle cx="332" cy="143" r="2" fill="#4a3218"/><circle cx="376" cy="272" r="2" fill="#6e5030"/><circle cx="386" cy="85" r="1" fill="#3e2a14"/><circle cx="316" cy="284" r="1" fill="#6e5030"/><circle cx="304" cy="291" r="2" fill="#4a3218"/><circle cx="200" cy="289" r="2" fill="#6e5030"/><circle cx="529" cy="87" r="2" fill="#3e2a14"/><circle cx="398" cy="444" r="2" fill="#3e2a14"/><circle cx="444" cy="135" r="1.4" fill="#4a3218"/><circle cx="370" cy="88" r="2" fill="#6e5030"/><circle cx="437" cy="249" r="2" fill="#3e2a14"/><circle cx="571" cy="125" r="1" fill="#3e2a14"/><circle cx="214" cy="121" r="2" fill="#6e5030"/><circle cx="535" cy="118" r="2" fill="#4a3218"/><circle cx="442" cy="380" r="1.4" fill="#3e2a14"/><circle cx="480" cy="324" r="1" fill="#3e2a14"/><circle cx="207" cy="453" r="2" fill="#4a3218"/><circle cx="252" cy="313" r="2" fill="#3e2a14"/><circle cx="422" cy="143" r="1" fill="#3e2a14"/><circle cx="328" cy="152" r="1.4" fill="#4a3218"/><circle cx="323" cy="435" r="2" fill="#6e5030"/><circle cx="332" cy="322" r="1.4" fill="#3e2a14"/><circle cx="231" cy="422" r="1.4" fill="#6e5030"/><circle cx="539" cy="342" r="2" fill="#6e5030"/><circle cx="456" cy="110" r="2" fill="#3e2a14"/><circle cx="468" cy="305" r="1" fill="#6e5030"/><circle cx="597" cy="137" r="2" fill="#3e2a14"/><circle cx="597" cy="453" r="1" fill="#3e2a14"/><circle cx="272" cy="286" r="2" fill="#4a3218"/><circle cx="261" cy="328" r="1" fill="#6e5030"/><circle cx="549" cy="309" r="2" fill="#4a3218"/><circle cx="447" cy="445" r="1" fill="#4a3218"/><circle cx="229" cy="171" r="1" fill="#6e5030"/><circle cx="221" cy="439" r="1" fill="#4a3218"/><circle cx="431" cy="331" r="1" fill="#3e2a14"/><circle cx="426" cy="210" r="2" fill="#4a3218"/><circle cx="510" cy="306" r="1" fill="#4a3218"/><circle cx="341" cy="275" r="2" fill="#4a3218"/><circle cx="444" cy="303" r="1" fill="#4a3218"/><circle cx="467" cy="176" r="2" fill="#3e2a14"/><circle cx="429" cy="114" r="1.4" fill="#3e2a14"/><circle cx="400" cy="270" r="1.4" fill="#3e2a14"/><circle cx="543" cy="167" r="1.4" fill="#3e2a14"/><circle cx="308" cy="386" r="1.4" fill="#3e2a14"/><circle cx="597" cy="123" r="2" fill="#4a3218"/><circle cx="538" cy="231" r="1" fill="#6e5030"/><circle cx="270" cy="283" r="1" fill="#4a3218"/><circle cx="248" cy="247" r="1.4" fill="#3e2a14"/><circle cx="541" cy="158" r="1" fill="#4a3218"/><circle cx="420" cy="307" r="1.4" fill="#6e5030"/><circle cx="415" cy="144" r="1.4" fill="#6e5030"/><circle cx="247" cy="413" r="1.4" fill="#3e2a14"/><circle cx="373" cy="327" r="1.4" fill="#6e5030"/><circle cx="560" cy="53" r="1.4" fill="#6e5030"/><circle cx="464" cy="363" r="1.4" fill="#4a3218"/><circle cx="232" cy="101" r="1" fill="#3e2a14"/><circle cx="243" cy="179" r="1.4" fill="#3e2a14"/><circle cx="598" cy="136" r="1.4" fill="#3e2a14"/><circle cx="416" cy="390" r="1.4" fill="#6e5030"/><circle cx="276" cy="318" r="2" fill="#4a3218"/><circle cx="453" cy="402" r="1.4" fill="#3e2a14"/><circle cx="342" cy="73" r="2" fill="#3e2a14"/><circle cx="417" cy="81" r="1.4" fill="#3e2a14"/><circle cx="524" cy="89" r="1.4" fill="#3e2a14"/><circle cx="511" cy="157" r="1" fill="#6e5030"/><circle cx="262" cy="276" r="1" fill="#6e5030"/><circle cx="483" cy="257" r="1.4" fill="#4a3218"/><circle cx="266" cy="66" r="2" fill="#4a3218"/><circle cx="322" cy="100" r="1" fill="#6e5030"/><circle cx="225" cy="136" r="1" fill="#6e5030"/><circle cx="521" cy="200" r="2" fill="#3e2a14"/><circle cx="348" cy="272" r="2" fill="#4a3218"/><circle cx="291" cy="182" r="1.4" fill="#3e2a14"/><circle cx="328" cy="62" r="1" fill="#3e2a14"/><circle cx="575" cy="302" r="2" fill="#3e2a14"/><circle cx="463" cy="287" r="1" fill="#6e5030"/><circle cx="254" cy="381" r="2" fill="#6e5030"/><circle cx="536" cy="297" r="2" fill="#6e5030"/><circle cx="459" cy="201" r="2" fill="#3e2a14"/><circle cx="317" cy="219" r="1" fill="#4a3218"/><circle cx="573" cy="369" r="1" fill="#6e5030"/><circle cx="377" cy="71" r="1" fill="#3e2a14"/><circle cx="236" cy="364" r="2" fill="#6e5030"/><circle cx="420" cy="127" r="1" fill="#3e2a14"/><circle cx="540" cy="239" r="2" fill="#4a3218"/><circle cx="344" cy="350" r="1" fill="#4a3218"/><circle cx="350" cy="67" r="1.4" fill="#3e2a14"/><circle cx="280" cy="181" r="1.4" fill="#3e2a14"/><circle cx="334" cy="230" r="1.4" fill="#4a3218"/><circle cx="365" cy="169" r="1" fill="#6e5030"/><circle cx="311" cy="226" r="1" fill="#3e2a14"/><circle cx="371" cy="239" r="1" fill="#6e5030"/><circle cx="342" cy="301" r="2" fill="#3e2a14"/><circle cx="327" cy="302" r="1" fill="#3e2a14"/><circle cx="335" cy="89" r="1" fill="#6e5030"/><circle cx="500" cy="65" r="1.4" fill="#3e2a14"/><circle cx="353" cy="199" r="2" fill="#3e2a14"/><circle cx="243" cy="343" r="2" fill="#3e2a14"/><circle cx="536" cy="410" r="2" fill="#6e5030"/><circle cx="591" cy="210" r="2" fill="#6e5030"/><circle cx="276" cy="189" r="2" fill="#4a3218"/><circle cx="529" cy="118" r="1" fill="#4a3218"/><circle cx="462" cy="365" r="1.4" fill="#4a3218"/><circle cx="558" cy="302" r="1" fill="#4a3218"/><circle cx="585" cy="302" r="2" fill="#3e2a14"/><circle cx="551" cy="343" r="2" fill="#4a3218"/><circle cx="554" cy="373" r="1" fill="#3e2a14"/><circle cx="215" cy="65" r="1" fill="#4a3218"/><circle cx="384" cy="97" r="1.4" fill="#6e5030"/><circle cx="485" cy="69" r="2" fill="#3e2a14"/><circle cx="520" cy="316" r="2" fill="#3e2a14"/><circle cx="450" cy="179" r="1" fill="#6e5030"/><circle cx="235" cy="427" r="2" fill="#4a3218"/><circle cx="247" cy="381" r="2" fill="#3e2a14"/><circle cx="581" cy="421" r="1.4" fill="#6e5030"/><circle cx="238" cy="179" r="1" fill="#4a3218"/><circle cx="587" cy="149" r="1" fill="#4a3218"/><circle cx="532" cy="279" r="1.4" fill="#6e5030"/><circle cx="239" cy="289" r="2" fill="#6e5030"/><circle cx="592" cy="67" r="2" fill="#4a3218"/><circle cx="529" cy="145" r="1" fill="#4a3218"/><circle cx="275" cy="213" r="1.4" fill="#4a3218"/><circle cx="580" cy="398" r="1.4" fill="#4a3218"/><circle cx="490" cy="112" r="1" fill="#6e5030"/><circle cx="231" cy="292" r="1.4" fill="#4a3218"/><circle cx="250" cy="398" r="1" fill="#4a3218"/><circle cx="450" cy="192" r="2" fill="#4a3218"/><circle cx="346" cy="281" r="1.4" fill="#6e5030"/><circle cx="592" cy="104" r="2" fill="#3e2a14"/><circle cx="359" cy="87" r="1.4" fill="#3e2a14"/><circle cx="348" cy="278" r="1" fill="#4a3218"/><circle cx="430" cy="181" r="1.4" fill="#3e2a14"/><circle cx="307" cy="82" r="2" fill="#3e2a14"/><circle cx="272" cy="426" r="2" fill="#6e5030"/><circle cx="384" cy="111" r="2" fill="#4a3218"/><circle cx="460" cy="187" r="1" fill="#4a3218"/><circle cx="386" cy="162" r="1.4" fill="#6e5030"/><circle cx="401" cy="56" r="1" fill="#3e2a14"/><circle cx="451" cy="392" r="1.4" fill="#6e5030"/><circle cx="354" cy="416" r="1" fill="#6e5030"/><circle cx="376" cy="236" r="1.4" fill="#3e2a14"/><circle cx="369" cy="44" r="1.4" fill="#6e5030"/><circle cx="403" cy="105" r="1" fill="#4a3218"/><circle cx="206" cy="422" r="1.4" fill="#6e5030"/><circle cx="390" cy="77" r="1.4" fill="#6e5030"/><circle cx="501" cy="83" r="1.4" fill="#6e5030"/><circle cx="586" cy="184" r="1" fill="#6e5030"/><circle cx="252" cy="70" r="2" fill="#6e5030"/><circle cx="525" cy="120" r="1" fill="#6e5030"/><circle cx="423" cy="305" r="1.4" fill="#3e2a14"/><circle cx="595" cy="235" r="1.4" fill="#3e2a14"/><circle cx="589" cy="367" r="1.4" fill="#4a3218"/><circle cx="481" cy="148" r="2" fill="#3e2a14"/><circle cx="225" cy="418" r="1.4" fill="#6e5030"/><circle cx="514" cy="429" r="1" fill="#4a3218"/><circle cx="346" cy="292" r="1" fill="#4a3218"/><circle cx="265" cy="131" r="1.4" fill="#6e5030"/><circle cx="375" cy="188" r="1.4" fill="#6e5030"/><circle cx="578" cy="422" r="2" fill="#6e5030"/><circle cx="407" cy="379" r="1" fill="#6e5030"/><circle cx="447" cy="329" r="2" fill="#6e5030"/><circle cx="261" cy="129" r="2" fill="#3e2a14"/><circle cx="238" cy="150" r="2" fill="#6e5030"/><circle cx="481" cy="156" r="1.4" fill="#6e5030"/><circle cx="588" cy="274" r="1.4" fill="#3e2a14"/><circle cx="480" cy="142" r="1" fill="#3e2a14"/><circle cx="289" cy="219" r="2" fill="#3e2a14"/><circle cx="363" cy="166" r="1.4" fill="#6e5030"/><circle cx="491" cy="147" r="1" fill="#4a3218"/><circle cx="411" cy="240" r="1.4" fill="#4a3218"/><circle cx="468" cy="151" r="1.4" fill="#6e5030"/><circle cx="373" cy="429" r="1" fill="#6e5030"/><circle cx="342" cy="338" r="1.4" fill="#3e2a14"/><circle cx="551" cy="301" r="2" fill="#4a3218"/><circle cx="310" cy="91" r="1.4" fill="#3e2a14"/><circle cx="396" cy="248" r="2" fill="#6e5030"/><circle cx="421" cy="203" r="1" fill="#3e2a14"/><circle cx="216" cy="261" r="2" fill="#6e5030"/><circle cx="500" cy="294" r="1" fill="#3e2a14"/><circle cx="400" cy="314" r="1.4" fill="#6e5030"/><circle cx="327" cy="444" r="1" fill="#3e2a14"/><circle cx="279" cy="121" r="2" fill="#4a3218"/><circle cx="255" cy="413" r="2" fill="#4a3218"/><circle cx="591" cy="278" r="1" fill="#4a3218"/><circle cx="597" cy="64" r="1" fill="#3e2a14"/><circle cx="319" cy="335" r="1" fill="#4a3218"/><circle cx="566" cy="199" r="1" fill="#4a3218"/><circle cx="328" cy="314" r="2" fill="#6e5030"/><circle cx="557" cy="435" r="1" fill="#3e2a14"/><circle cx="236" cy="197" r="2" fill="#4a3218"/><circle cx="298" cy="242" r="1.4" fill="#3e2a14"/><circle cx="507" cy="44" r="1" fill="#4a3218"/><circle cx="354" cy="279" r="1.4" fill="#6e5030"/><circle cx="530" cy="168" r="1.4" fill="#4a3218"/><circle cx="320" cy="324" r="1" fill="#3e2a14"/><circle cx="410" cy="404" r="2" fill="#6e5030"/><circle cx="228" cy="55" r="1" fill="#6e5030"/><circle cx="545" cy="375" r="1.4" fill="#3e2a14"/><circle cx="331" cy="160" r="2" fill="#6e5030"/><circle cx="389" cy="160" r="1.4" fill="#3e2a14"/><circle cx="556" cy="217" r="2" fill="#6e5030"/><circle cx="385" cy="393" r="1.4" fill="#3e2a14"/><circle cx="203" cy="452" r="1.4" fill="#4a3218"/><circle cx="458" cy="78" r="1" fill="#6e5030"/><circle cx="302" cy="203" r="1" fill="#3e2a14"/><circle cx="438" cy="157" r="1.4" fill="#6e5030"/><circle cx="255" cy="363" r="1.4" fill="#4a3218"/><circle cx="295" cy="158" r="1.4" fill="#6e5030"/><circle cx="540" cy="72" r="2" fill="#3e2a14"/><circle cx="401" cy="71" r="1" fill="#3e2a14"/><circle cx="505" cy="116" r="1.4" fill="#3e2a14"/><circle cx="563" cy="74" r="1" fill="#6e5030"/><circle cx="430" cy="408" r="1.4" fill="#4a3218"/><circle cx="257" cy="84" r="1" fill="#6e5030"/><circle cx="297" cy="138" r="2" fill="#4a3218"/><circle cx="582" cy="283" r="1" fill="#6e5030"/><circle cx="540" cy="415" r="1.4" fill="#6e5030"/><circle cx="369" cy="270" r="1" fill="#3e2a14"/><circle cx="201" cy="84" r="1.4" fill="#3e2a14"/><circle cx="379" cy="259" r="1" fill="#4a3218"/><circle cx="588" cy="150" r="1.4" fill="#6e5030"/><circle cx="593" cy="202" r="1.4" fill="#3e2a14"/><circle cx="225" cy="405" r="1.4" fill="#3e2a14"/><circle cx="390" cy="321" r="1.4" fill="#3e2a14"/><circle cx="365" cy="230" r="2" fill="#6e5030"/><circle cx="215" cy="367" r="1.4" fill="#3e2a14"/><circle cx="520" cy="436" r="1.4" fill="#3e2a14"/><circle cx="392" cy="61" r="1.4" fill="#3e2a14"/><circle cx="231" cy="175" r="1" fill="#4a3218"/><circle cx="232" cy="354" r="1.4" fill="#6e5030"/><circle cx="339" cy="215" r="2" fill="#3e2a14"/><circle cx="334" cy="426" r="2" fill="#4a3218"/><circle cx="362" cy="185" r="1.4" fill="#3e2a14"/><circle cx="569" cy="430" r="2" fill="#4a3218"/><circle cx="233" cy="56" r="1" fill="#3e2a14"/><circle cx="443" cy="410" r="1.4" fill="#6e5030"/><circle cx="328" cy="264" r="1.4" fill="#3e2a14"/><circle cx="454" cy="137" r="1" fill="#4a3218"/><circle cx="355" cy="398" r="1" fill="#4a3218"/><circle cx="320" cy="211" r="1.4" fill="#6e5030"/><circle cx="385" cy="445" r="2" fill="#3e2a14"/><circle cx="462" cy="145" r="1.4" fill="#3e2a14"/><circle cx="326" cy="252" r="1" fill="#4a3218"/><circle cx="217" cy="290" r="2" fill="#4a3218"/><circle cx="366" cy="126" r="1.4" fill="#3e2a14"/><circle cx="236" cy="179" r="2" fill="#3e2a14"/><circle cx="306" cy="93" r="1.4" fill="#6e5030"/><circle cx="563" cy="272" r="1" fill="#3e2a14"/><circle cx="268" cy="257" r="1.4" fill="#4a3218"/><circle cx="545" cy="164" r="2" fill="#4a3218"/><circle cx="596" cy="384" r="1" fill="#6e5030"/><circle cx="350" cy="187" r="2" fill="#6e5030"/><circle cx="390" cy="174" r="2" fill="#6e5030"/><circle cx="301" cy="268" r="1" fill="#3e2a14"/><circle cx="325" cy="164" r="1" fill="#6e5030"/><circle cx="496" cy="140" r="1.4" fill="#3e2a14"/><circle cx="402" cy="172" r="1" fill="#4a3218"/><circle cx="469" cy="162" r="2" fill="#3e2a14"/><circle cx="534" cy="281" r="1" fill="#3e2a14"/><circle cx="202" cy="287" r="1" fill="#6e5030"/><circle cx="391" cy="64" r="1.4" fill="#3e2a14"/><circle cx="261" cy="69" r="1" fill="#4a3218"/><circle cx="498" cy="143" r="1" fill="#6e5030"/><circle cx="462" cy="135" r="1.4" fill="#4a3218"/><circle cx="333" cy="440" r="2" fill="#3e2a14"/><circle cx="254" cy="370" r="2" fill="#4a3218"/><circle cx="517" cy="223" r="1" fill="#3e2a14"/><circle cx="388" cy="218" r="1" fill="#3e2a14"/><circle cx="304" cy="174" r="1" fill="#4a3218"/><circle cx="574" cy="377" r="1" fill="#3e2a14"/><circle cx="367" cy="253" r="2" fill="#6e5030"/><circle cx="294" cy="361" r="1.4" fill="#3e2a14"/><circle cx="304" cy="60" r="1.4" fill="#4a3218"/><circle cx="447" cy="76" r="1.4" fill="#3e2a14"/><circle cx="402" cy="383" r="2" fill="#3e2a14"/><circle cx="527" cy="317" r="1" fill="#4a3218"/><circle cx="283" cy="247" r="2" fill="#6e5030"/><circle cx="409" cy="189" r="2" fill="#6e5030"/><circle cx="413" cy="70" r="1.4" fill="#4a3218"/><circle cx="490" cy="226" r="1.4" fill="#6e5030"/><circle cx="209" cy="436" r="1.4" fill="#4a3218"/><circle cx="300" cy="244" r="2" fill="#6e5030"/><circle cx="304" cy="47" r="1.4" fill="#3e2a14"/><circle cx="416" cy="102" r="1" fill="#6e5030"/><circle cx="495" cy="230" r="1.4" fill="#3e2a14"/><circle cx="266" cy="51" r="1" fill="#4a3218"/><circle cx="272" cy="372" r="1.4" fill="#3e2a14"/><circle cx="493" cy="362" r="1.4" fill="#4a3218"/><circle cx="458" cy="131" r="1" fill="#6e5030"/><circle cx="345" cy="126" r="2" fill="#3e2a14"/><circle cx="234" cy="99" r="1.4" fill="#6e5030"/><circle cx="585" cy="456" r="1" fill="#6e5030"/><circle cx="264" cy="66" r="1.4" fill="#6e5030"/><circle cx="227" cy="355" r="2" fill="#6e5030"/><circle cx="244" cy="408" r="2" fill="#4a3218"/><circle cx="282" cy="371" r="1" fill="#4a3218"/><circle cx="407" cy="358" r="1" fill="#6e5030"/><circle cx="293" cy="333" r="1" fill="#3e2a14"/><circle cx="404" cy="309" r="1" fill="#6e5030"/><circle cx="383" cy="107" r="1" fill="#3e2a14"/><circle cx="571" cy="142" r="1" fill="#4a3218"/><circle cx="587" cy="388" r="1" fill="#4a3218"/><circle cx="365" cy="104" r="1.4" fill="#4a3218"/><circle cx="433" cy="325" r="2" fill="#6e5030"/><circle cx="532" cy="259" r="1.4" fill="#4a3218"/><circle cx="327" cy="261" r="1.4" fill="#4a3218"/><circle cx="388" cy="272" r="2" fill="#6e5030"/><circle cx="291" cy="55" r="1" fill="#4a3218"/><circle cx="450" cy="282" r="1" fill="#6e5030"/><circle cx="590" cy="360" r="1.4" fill="#3e2a14"/><circle cx="442" cy="248" r="1" fill="#3e2a14"/><circle cx="265" cy="227" r="1.4" fill="#6e5030"/><circle cx="246" cy="454" r="1.4" fill="#4a3218"/><circle cx="461" cy="380" r="1" fill="#3e2a14"/><circle cx="525" cy="110" r="1" fill="#4a3218"/><circle cx="360" cy="442" r="2" fill="#4a3218"/><circle cx="240" cy="71" r="2" fill="#6e5030"/><circle cx="534" cy="445" r="1" fill="#3e2a14"/><circle cx="233" cy="358" r="2" fill="#4a3218"/><circle cx="256" cy="143" r="1" fill="#6e5030"/><circle cx="347" cy="451" r="1" fill="#4a3218"/><circle cx="569" cy="157" r="1" fill="#6e5030"/><circle cx="512" cy="431" r="1.4" fill="#3e2a14"/><circle cx="365" cy="358" r="1.4" fill="#6e5030"/><circle cx="273" cy="174" r="2" fill="#6e5030"/><circle cx="306" cy="347" r="1.4" fill="#4a3218"/><circle cx="459" cy="165" r="1.4" fill="#6e5030"/><circle cx="218" cy="145" r="1" fill="#6e5030"/><circle cx="282" cy="369" r="1.4" fill="#4a3218"/><circle cx="367" cy="236" r="1" fill="#6e5030"/><circle cx="258" cy="437" r="2" fill="#3e2a14"/><circle cx="525" cy="228" r="1.4" fill="#4a3218"/><circle cx="466" cy="340" r="2" fill="#3e2a14"/><circle cx="329" cy="318" r="2" fill="#6e5030"/><circle cx="577" cy="452" r="1.4" fill="#6e5030"/><circle cx="392" cy="232" r="2" fill="#3e2a14"/><circle cx="384" cy="213" r="1" fill="#6e5030"/><circle cx="317" cy="134" r="2" fill="#4a3218"/><circle cx="224" cy="195" r="2" fill="#6e5030"/><circle cx="358" cy="371" r="2" fill="#4a3218"/><circle cx="360" cy="419" r="1" fill="#4a3218"/><circle cx="217" cy="157" r="1" fill="#6e5030"/><circle cx="515" cy="364" r="1.4" fill="#6e5030"/><circle cx="462" cy="230" r="1" fill="#3e2a14"/><circle cx="450" cy="160" r="2" fill="#4a3218"/><circle cx="223" cy="55" r="1" fill="#3e2a14"/><rect x="196" y="40" width="408" height="420" rx="14" fill="none" stroke="#24160a" stroke-width="6"/><circle cx="232" cy="90" r="1.8" fill="#140a04"/><circle cx="240" cy="96" r="1.8" fill="#140a04"/><circle cx="560" cy="120" r="1.8" fill="#140a04"/><circle cx="566" cy="128" r="1.8" fill="#140a04"/><circle cx="572" cy="118" r="1.8" fill="#140a04"/><circle cx="250" cy="400" r="1.8" fill="#140a04"/><circle cx="258" cy="392" r="1.8" fill="#140a04"/><circle cx="540" cy="420" r="1.8" fill="#140a04"/><circle cx="548" cy="410" r="1.8" fill="#140a04"/><circle cx="586" cy="300" r="1.8" fill="#140a04"/><circle cx="214" cy="260" r="1.8" fill="#140a04"/>'
    b += '<rect x="30" y="80" width="130" height="100" fill="#3a2614"/><rect x="38" y="88" width="114" height="84" fill="#1c2220"/><g fill="#d6d6cc" font-family="Special Elite,Courier New" font-size="9" opacity=".8"><text x="46" y="106">KOLDO  301</text><text x="46" y="124">PATXI  245</text><text x="46" y="142">MATEO  ---</text><text x="46" y="160">BIXENTE 188</text></g>'
    # hueco en la pared con el papel (debajo de la diana)
    b += '<rect x="330" y="180" width="140" height="140" fill="#160c06"/><g transform="rotate(-6 400 250)"><rect x="362" y="214" width="76" height="62" fill="#e9dfc7"/><path d="M362 245h76M400 214v62" stroke="#c9bb98"/></g>'
    b += '<g id="diana"><g class="dianaG"><circle cx="408" cy="262" r="176" fill="#000" opacity=".45"/><circle cx="400" cy="250" r="176" fill="#0e0e0e"/><circle cx="400" cy="250" r="170" fill="#161616"/>'
    cols = ['#e8dcc0', '#1a1a1a']
    for i in range(20):
        a0 = i*18-9; a1 = a0+18
        import math
        def pt(r, a): return f'{400+r*math.cos(math.radians(a)):.1f} {250+r*math.sin(math.radians(a)):.1f}'
        b += f'<path d="M400 250L{pt(150,a0)}A150 150 0 0 1 {pt(150,a1)}z" fill="{cols[i%2]}"/>'
        b += f'<path d="M{pt(150,a0)}A150 150 0 0 1 {pt(150,a1)}L{pt(140,a1)}A140 140 0 0 0 {pt(140,a0)}z" fill="{["#a3271c","#2a7a3a"][i%2]}"/>'
        b += f'<path d="M{pt(95,a0)}A95 95 0 0 1 {pt(95,a1)}L{pt(86,a1)}A86 86 0 0 0 {pt(86,a0)}z" fill="{["#a3271c","#2a7a3a"][i%2]}"/>'
    b += '<circle cx="400" cy="250" r="16" fill="#2a7a3a"/><circle cx="400" cy="250" r="7" fill="#a3271c"/><path d="M415.8 247.5L548.2 226.5" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M415.8 252.5L548.2 273.5" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M414.3 257.3L533.7 318.1" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M411.3 261.3L506.1 356.1" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M407.3 264.3L468.1 383.7" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M402.5 265.8L423.5 398.2" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M397.5 265.8L376.5 398.2" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M392.7 264.3L331.9 383.7" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M388.7 261.3L293.9 356.1" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M385.7 257.3L266.3 318.1" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M384.2 252.5L251.8 273.5" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M384.2 247.5L251.8 226.5" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M385.7 242.7L266.3 181.9" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M388.7 238.7L293.9 143.9" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M392.7 235.7L331.9 116.3" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M397.5 234.2L376.5 101.8" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M402.5 234.2L423.5 101.8" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M407.3 235.7L468.1 116.3" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M411.3 238.7L506.1 143.9" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><path d="M414.3 242.7L533.7 181.9" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><circle cx="400" cy="250" r="16" fill="none" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><circle cx="400" cy="250" r="86" fill="none" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><circle cx="400" cy="250" r="95" fill="none" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><circle cx="400" cy="250" r="140" fill="none" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><circle cx="400" cy="250" r="150" fill="none" stroke="#b8b8b0" stroke-width=".8" opacity=".7"/><text x="400.0" y="95.0" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">20</text><text x="449.4" y="102.8" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">1</text><text x="494.0" y="125.6" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">18</text><text x="529.4" y="161.0" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">4</text><text x="552.2" y="205.6" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">13</text><text x="560.0" y="255.0" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">6</text><text x="552.2" y="304.4" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">10</text><text x="529.4" y="349.0" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">15</text><text x="494.0" y="384.4" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">2</text><text x="449.4" y="407.2" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">17</text><text x="400.0" y="415.0" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">3</text><text x="350.6" y="407.2" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">19</text><text x="306.0" y="384.4" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">7</text><text x="270.6" y="349.0" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">16</text><text x="247.8" y="304.4" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">8</text><text x="240.0" y="255.0" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">11</text><text x="247.8" y="205.6" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">14</text><text x="270.6" y="161.0" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">9</text><text x="306.0" y="125.6" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">12</text><text x="350.6" y="102.8" text-anchor="middle" font-size="13" fill="#e8e0cc" font-family="Georgia">5</text><radialGradient id="sisal" cx=".42" cy=".38"><stop offset="0" stop-color="#fff" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></radialGradient><circle cx="400" cy="250" r="150" fill="url(#sisal)"/>'
    for (x, y, a) in [(360, 210, -30), (452, 280, 20), (410, 160, -5)]:
        b += f'<g transform="rotate({a} {x} {y})"><path d="M{x+3} {y+2}l2 -42" stroke="#000" stroke-width="4" opacity=".35"/><rect x="{x-1}" y="{y-8}" width="2" height="8" fill="#d8d8d8"/><rect x="{x-3}" y="{y-26}" width="6" height="18" rx="2" fill="#b8902e"/><path d="M{x-3} {y-22}h6M{x-3} {y-18}h6M{x-3} {y-14}h6" stroke="#6a5218" stroke-width="1"/><rect x="{x-1.5}" y="{y-42}" width="3" height="16" fill="#2a2a2a"/><path d="M{x} {y-40}l-9 -16h7z M{x} {y-40}l9 -16h-7z" fill="#a3271c"/><path d="M{x} {y-40}v-16" stroke="#e8dcc0" stroke-width="1"/></g>'
    b += '</g></g><path d="M400 76v8" stroke="#8a8a8a" stroke-width="4"/><rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .5, [(400,250,300,300,1)], [(330,-30,440,'warm',.4,0)], tono=.06)
    return wrap(b)
SVG['diana'] = diana()

def notaC():
    b = '<rect width="800" height="500" fill="#2a1d14"/>'
    b += '<g transform="rotate(3 400 250)"><rect x="230" y="110" width="340" height="270" fill="#efe6d0"/><rect x="230" y="110" width="340" height="270" fill="#000" filter="url(#paperT)"/>'
    b += '<path d="M230 245h340M400 110v270" stroke="#d8cdb2" stroke-width="1.5"/>'
    for k, t in enumerate(['A las doce,', 'donde siempre.', 'Trae los papeles.']):
        b += f'<text x="400" y="{190+k*44}" text-anchor="middle" font-size="30" fill="#2a3a5a" font-family="Georgia" font-style="italic">{t}</text>'
    b += '<text x="520" y="350" text-anchor="middle" font-size="26" fill="#2a3a5a" font-family="Georgia" font-style="italic">— C.</text>'
    b += '<text x="300" y="368" font-size="6" fill="#8a7a5a" font-family="Georgia">Papelería · Imprenta Ugalde</text>'
    b += '</g><rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(b)
SVG['notaC'] = notaC()

# ======================= DÍA 4 =======================
G_VELA = f'<rect x="80" y="40" width="90" height="40" fill="{ink}"/><path d="M70 40h110l-10-8h-90z" fill="{ink}"/>' + ''.join(f'<rect x="{x}" y="20" width="4" height="20" fill="{ink}"/><path d="M{x+2} 12q4 4 0 8q-4-4 0-8z" fill="{ink}"/>' for x in (60, 190)) + f'<path d="M20 100q105-14 210 0" stroke="{ink}" stroke-width="3" fill="none"/>'
G_NOTARIO = f'<rect x="90" y="16" width="100" height="70" fill="{ink}"/><rect x="104" y="28" width="72" height="8" fill="#d3c7a8"/><rect x="104" y="44" width="60" height="4" fill="#d3c7a8"/><rect x="104" y="54" width="66" height="4" fill="#d3c7a8"/><circle cx="160" cy="74" r="8" fill="#a3271c"/>'
SVG['periodico4'] = diario('Domingo, 4 de diciembre de 1927', 'VELATORIO DE DON JULIÁN, HOY EN EL PALACETE',
  'El barrio despide a Arrieta', G_VELA,
  ['La capilla ardiente se abre hoy de diez a','dos en el palacete de la familia. El entierro,','mañana a las once. Se espera a medio Altamar:','unos por respeto, otros por curiosidad, y','algunos, dicen, para asegurarse.'],
  '¿Quién heredará la conservera?', G_NOTARIO,
  ['El notario Etxeberria guarda silencio. Se','rumorea que Don Julián cambió el testamento','días antes de morir. La familia lo niega.','Íñigo Arrieta, el heredero, fue visto anoche','otra vez en el Casino.'],
  [('JOYERÍA ZUBELDIA', ['Compramos oro y alhajas al mejor precio.','Discreción. Pago en el acto.']),
   ('FLORISTERÍA LAS DALIAS', ['Coronas y ramos para todo momento. Servicio nocturno.'])],
  'ECOS DEL BARRIO',
  ['Doña Puri irá al velatorio «a dar el pésame».','Lleva la libreta nueva en el bolso. La señorita','argentina, nos dicen, también irá, del brazo','del sereno. Habrá que verlo.'],
  'Mar en calma. Niebla al alba. Pleamar a las 3:30.')

INIGO = """<g>
 <ellipse cx="0" cy="0" rx="34" ry="6" fill="#000" opacity=".45"/>
 <rect x="-14" y="-80" width="11" height="78" fill="#1c1c22"/><rect x="3" y="-80" width="11" height="78" fill="#18181e"/>
 <path d="M-16 -2h14v5h-16zM3 -2h14l2 5h-16z" fill="#0a0a0a"/>
 <path d="M-26 -176q26-12 52 0l6 98h-64z" fill="#2a2a34"/><path d="M-8 -176l8 30 8-30" fill="#e8e2d4"/><path d="M-2 -158h4l2 14h-8z" fill="#5a1a1a"/>
 <path d="M-26 -170q-12 40-6 82" stroke="#2a2a34" stroke-width="13" fill="none" stroke-linecap="round"/><circle cx="-31" cy="-86" r="6" fill="url(#skin)"/>
 <path d="M-32 -86l-6 86" stroke="#4a2a14" stroke-width="4"/><circle cx="-31" cy="-88" r="5" fill="#c9a24a"/>
 <path d="M26 -170q14 20 6 42" stroke="#2a2a34" stroke-width="13" fill="none" stroke-linecap="round"/><circle cx="30" cy="-126" r="6" fill="url(#skin)"/>
 <path d="M34 -128l16-4" stroke="#e8e2d4" stroke-width="2.5"/><circle class="a-brasa" cx="50" cy="-132" r="1.6" fill="#ff8a3a"/><g class="a-humoC"><path d="M51 -135q-5 -7 1 -14q6 -7 0 -14" stroke="#d8d8d8" stroke-width="1.6" fill="none" opacity=".45"/></g>
 <rect x="-6" y="-192" width="12" height="16" fill="#c9a084"/>
 <ellipse cx="0" cy="-206" rx="15" ry="18" fill="url(#skin)"/>
 <path d="M-16 -210q0-18 16-20q18 2 17 18q-8-12-18-10q-8 2-15 12z" fill="#1a120c"/>
 <circle cx="-5" cy="-206" r="1.8" fill="#2a2018"/><circle cx="6" cy="-206" r="1.8" fill="#2a2018"/>
 <path d="M-5 -196q6 4 11 0" stroke="#7a4f3f" stroke-width="1.4" fill="none"/>
</g>"""
INIGO = PJ.NF(PJ.inigo)
CLARA = """<g>
 <ellipse cx="0" cy="0" rx="30" ry="6" fill="#000" opacity=".45"/>
 <path d="M-24 0q2-110 24-160q22 50 24 160z" fill="#2a1c24"/>
 <path d="M-22 -150q22-16 44 0l2 40h-48z" fill="#2a1c24"/>
 <path d="M22 -146q12 30 6 64" stroke="#2a1c24" stroke-width="11" fill="none" stroke-linecap="round"/><circle cx="28" cy="-82" r="5" fill="url(#skin)"/><circle cx="30" cy="-80" r="1.6" fill="#1a2a5a"/><circle cx="26" cy="-79" r="1.2" fill="#1a2a5a"/>
 <path d="M-22 -146q-10 30-4 60" stroke="#2a1c24" stroke-width="11" fill="none" stroke-linecap="round"/><circle cx="-26" cy="-86" r="5" fill="url(#skin)"/>
 <rect x="-5" y="-166" width="10" height="14" fill="#d8b49a"/>
 <ellipse cx="0" cy="-180" rx="13" ry="16" fill="url(#skin)"/>
 <path d="M-15 -176q-2-22 15-22q17 0 15 22q-2 8-4 10v-14q-11-6-22 0v14q-2-2-4-10z" fill="#3a2414"/>
 <circle cx="-5" cy="-180" r="1.7" fill="#2a2018"/><circle cx="5" cy="-180" r="1.7" fill="#2a2018"/>
 <path d="M-4 -170h8" stroke="#8a4a3a" stroke-width="1.4"/>
</g>"""
CLARA = PJ.NF(PJ.clara_sv)
BENIGNA = """<g>
 <ellipse cx="0" cy="0" rx="32" ry="6" fill="#000" opacity=".45"/>
 <path d="M-28 0q0-100 28-150q28 50 28 150z" fill="#1e1e24"/>
 <path d="M-18 -120h36l6 120h-48z" fill="#e8e2d4"/>
 <path d="M-24 -136q-6 20 10 34h34q8-10 4-34" fill="#1e1e24"/>
 <path d="M-16 -104h56" stroke="#8a8a8a" stroke-width="4"/><ellipse cx="22" cy="-106" rx="26" ry="4" fill="#b8b8b8"/><path d="M8 -110v-8h6v8M28 -110v-10h5v10" fill="#e8e2d4"/>
 <rect x="-5" y="-158" width="10" height="12" fill="#c9a084"/>
 <ellipse cx="0" cy="-170" rx="13" ry="15" fill="url(#skin)"/>
 <path d="M-14 -174q2-16 14-16q12 0 14 16q-6-8-14-8t-14 8z" fill="#8a8680"/><circle cx="0" cy="-190" r="7" fill="#8a8680"/>
 <circle cx="-5" cy="-171" r="1.6" fill="#2a2018"/><circle cx="5" cy="-171" r="1.6" fill="#2a2018"/><path d="M-5 -161q5-2 10 0" stroke="#7a4f3f" stroke-width="1.3" fill="none"/>
</g>"""
BENIGNA = PJ.NF(PJ.benigna)

def salon(caida=0):  # 0: Benigna con la bandeja · 1: bandeja en el suelo · 2: la bandeja cayendo
    b = '<rect width="800" height="500" fill="#2a1418"/>'
    b += '<rect width="800" height="330" fill="#2a1218"/>'
    for k in range(0, 800, 60): b += f'<path d="M{k} 0V330" stroke="#30161c" stroke-width="18" opacity=".5"/>'
    b += '<path d="M0 330H800" stroke="#1a0c0e" stroke-width="6"/>'
    # retratos
    for (x, w) in [(60, 70), (560, 60)]:
        b += f'<rect x="{x}" y="60" width="{w}" height="{w*1.3}" fill="#2a1a0e" stroke="#8a6a2a" stroke-width="5"/><ellipse cx="{x+w/2}" cy="{60+w*.55}" rx="{w*.25}" ry="{w*.32}" fill="#4a3a2a"/>'
    # ventana con cortinas
    b += '<rect x="640" y="50" width="120" height="200" fill="#5a6a72"/><rect x="640" y="50" width="120" height="200" filter="url(#fog)" opacity=".7"/><path d="M630 40q30 120 10 220h-14V40zM770 40q-30 120-10 220h14V40z" fill="#5a1a22"/>'
    # puerta del despacho (izquierda, entreabierta)
    b += '<rect x="170" y="110" width="80" height="220" fill="#1a0e08" stroke="#4a2a14" stroke-width="5"/><circle cx="240" cy="230" r="3" fill="#c9a24a"/><text x="210" y="102" text-anchor="middle" font-size="7" fill="#8a7a5a" font-family="Georgia">DESPACHO</text>'
    b += ''.join(f'<rect x="{x}" y="0" width="14" height="330" fill="#1e0c10" opacity=".6"/>' for x in range(0,800,40))
    b += '<rect y="290" width="800" height="40" fill="#1a0c0a"/><path d="M0 290H800" stroke="#3a2014" stroke-width="3"/>'
    b += '<path d="M420 0V40" stroke="#0a0a0a" stroke-width="2"/><path d="M380 40h80l-10 16h-60z" fill="#3a2a10"/>' + ''.join(f'<path d="M{x} 56 q0 14 -6 18" stroke="#3a2a10" stroke-width="2" fill="none"/><rect x="{x-9}" y="70" width="6" height="10" fill="#cfc4a8" opacity=".6"/>' for x in (396,420,444))
    b += '<g fill="#d8d2c4" opacity=".85">' + ''.join(f'<circle cx="{x}" cy="{y}" r="6"/>' for x,y in [(296,286),(306,280),(316,288),(524,286),(534,280),(544,288)]) + '</g>'
    # ataúd y velas
    b += '<path d="M300 300h220l20 30h-260z" fill="#2a1a10"/><path d="M296 290h228v14H296z" fill="#4a2e18"/><path d="M300 290h220l-10-14H310z" fill="#3a2414"/><path d="M410 278v10M402 283h16" stroke="#c9a24a" stroke-width="2"/>'
    for x in (360, 490):
        b += f'<rect x="{x-3}" y="230" width="6" height="66" fill="#c9a24a"/><rect x="{x-4}" y="212" width="8" height="18" fill="#efe6d0"/><path class="a-llama" d="M{x} 202q5 6 0 10q-5-4 0-10z" fill="#ffd27a"/><g class="a-brillo"><circle cx="{x}" cy="208" r="70" fill="url(#warm)"/></g>'
    # alfombra y suelo
    b += '<rect y="330" width="800" height="170" fill="#2a1a12"/><path d="M120 360h560l40 140H80z" fill="#4a1a1e"/><path d="M140 372h520l34 120H106z" fill="none" stroke="#8a6a2a" stroke-width="2"/>'
    # personajes
    b += fig(LEONOR, 420, 470, 1.05)
    b += fig(INIGO, 680, 470, 1.0)
    b += fig(CLARA, 120, 470, .98)
    if not caida: b += fig(PJ.NF(PJ.benigna_bandeja), 300, 480, .95, who='Benigna')
    else:
        b += fig(PJ.NF(PJ.benigna_sorpresa), 300, 480, .95, who='Benigna')
        MANCHA='<ellipse cx="44" cy="0" rx="24" ry="5" fill="#6e1f2e" opacity=".6"/>'
        BANDEJA='<ellipse cx="36" cy="-3" rx="26" ry="4" fill="#b8b8b8" transform="rotate(-5 36 -3)"/><ellipse cx="36" cy="-4" rx="22" ry="2.6" fill="#d4d4d4" transform="rotate(-5 36 -4)"/><rect x="50" y="-10" width="11" height="5" rx="1.5" fill="#e8e2d4" transform="rotate(-18 55 -7)"/><rect x="12" y="-8" width="10" height="5" rx="1.5" fill="#e8e2d4" transform="rotate(14 17 -5)"/><path d="M66 -3l4-3l1 4zM6 -2l-3-4l5 1zM60 1l5-1l-2 3z" fill="#f2efe8"/>'
        if caida == 1: b += f'<g transform="translate(300 480) scale(.95)">{MANCHA}{BANDEJA}</g>'
        else:
            b += ('<style>.bjCae{animation:bjCae .7s cubic-bezier(.5,0,.75,0) both}.bjCae>g{animation:bjRebota .35s .7s ease-out both}.bjMan{animation:bjMan .6s .75s ease-out both}'
                  '@keyframes bjCae{0%{transform:translate(-36px,-112px)}100%{transform:none}}@keyframes bjRebota{0%{transform:none}40%{transform:translateY(-6px)}100%{transform:none}}@keyframes bjMan{from{opacity:0}to{opacity:1}}</style>')
            b += f'<g transform="translate(300 480) scale(.95)"><g class="bjMan">{MANCHA}</g><g class="bjCae"><g>{BANDEJA}</g></g></g>'

    b += f'<g transform="translate({560-205*.78} {478-462*.78}) scale(.78)">{resp(tAit(AITOR_CASA), "Aitor", 560)}</g>'
    b += '<path d="M548 380q-8 6-4 14l10-2z" fill="#1d2026"/>'
    # platito con horquillas en el velador
    b += '<rect x="752" y="380" width="40" height="6" fill="#4a2e18"/><rect x="768" y="386" width="6" height="90" fill="#4a2e18"/><ellipse cx="772" cy="379" rx="14" ry="4" fill="#d8d0c0"/><path d="M764 377l6-2M770 378l6-3M772 376l4 3" stroke="#3a3a3a" stroke-width="1.2"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .6, [(360,240,170,240,1),(490,240,170,240,1),(120,360,110,150,.8),(300,360,110,150,.8),(560,360,110,150,.8),(680,360,110,150,.8),(700,150,100,140,.5)], [(360,215,160,'warm',.5,0),(490,215,160,'warm',.5,0)], humo=.12, tono=.1)
    return wrap(b)
SVG['salon'] = salon(); SVG['salonC'] = salon(1); SVG['salonCa'] = salon(2)

# --- día 23: el mismo salón de los Arrieta, sin el ataúd: Doña Leonor de pie, Ibarra con el pañuelo, Aitor ---
def salon23():
    b = '<rect width="800" height="500" fill="#2a1418"/>'
    b += '<rect width="800" height="330" fill="#2a1218"/>'
    for k in range(0, 800, 60): b += f'<path d="M{k} 0V330" stroke="#30161c" stroke-width="18" opacity=".5"/>'
    b += '<path d="M0 330H800" stroke="#1a0c0e" stroke-width="6"/>'
    # retratos
    for (x, w) in [(60, 70), (560, 60)]:
        b += f'<rect x="{x}" y="60" width="{w}" height="{w*1.3}" fill="#2a1a0e" stroke="#8a6a2a" stroke-width="5"/><ellipse cx="{x+w/2}" cy="{60+w*.55}" rx="{w*.25}" ry="{w*.32}" fill="#4a3a2a"/>'
    # ventana con cortinas
    b += '<rect x="640" y="50" width="120" height="200" fill="#5a6a72"/><rect x="640" y="50" width="120" height="200" filter="url(#fog)" opacity=".7"/><path d="M630 40q30 120 10 220h-14V40zM770 40q-30 120-10 220h14V40z" fill="#5a1a22"/>'
    # puerta del despacho (izquierda, entreabierta)
    b += '<rect x="170" y="110" width="80" height="220" fill="#1a0e08" stroke="#4a2a14" stroke-width="5"/><circle cx="240" cy="230" r="3" fill="#c9a24a"/><text x="210" y="102" text-anchor="middle" font-size="7" fill="#8a7a5a" font-family="Georgia">DESPACHO</text>'
    b += ''.join(f'<rect x="{x}" y="0" width="14" height="330" fill="#1e0c10" opacity=".6"/>' for x in range(0,800,40))
    b += '<rect y="290" width="800" height="40" fill="#1a0c0a"/><path d="M0 290H800" stroke="#3a2014" stroke-width="3"/>'
    b += '<path d="M420 0V40" stroke="#0a0a0a" stroke-width="2"/><path d="M380 40h80l-10 16h-60z" fill="#3a2a10"/>' + ''.join(f'<path d="M{x} 56 q0 14 -6 18" stroke="#3a2a10" stroke-width="2" fill="none"/><rect x="{x-9}" y="70" width="6" height="10" fill="#cfc4a8" opacity=".6"/>' for x in (396,420,444))
    # alfombra y suelo
    b += '<rect y="330" width="800" height="170" fill="#2a1a12"/><path d="M120 360h560l40 140H80z" fill="#4a1a1e"/><path d="M140 372h520l34 120H106z" fill="none" stroke="#8a6a2a" stroke-width="2"/>'
    # una butaca junto a la pared, con el costurero de Leonor
    b += '<path d="M60 470 V380 q0 -26 26 -26 h60 q26 0 26 26 V470" fill="#4a1a22"/><rect x="52" y="410" width="128" height="40" rx="10" fill="#5a2228"/><rect x="58" y="450" width="10" height="24" fill="#2a1410"/><rect x="164" y="450" width="10" height="24" fill="#2a1410"/>'
    b += '<g class="cost23"><rect x="96" y="396" width="44" height="18" rx="3" fill="#6a4a2a" stroke="#3a2412" stroke-width="2"/><path d="M96 402 h44" stroke="#c9a24a" stroke-width="1.5"/><circle cx="118" cy="405" r="2.4" fill="#c9a24a"/></g>'
    b += '<g class="leo23" style="transition:transform 2.6s ease-in-out,opacity 1s ease 2s">' + fig(LEONOR, 300, 470, 1.05, who='Doña Leonor') + '</g>'
    # el velador, a la derecha, donde Ibarra deja el pañuelo
    b += '<ellipse cx="610" cy="474" rx="34" ry="5" fill="#000" opacity=".45"/><path d="M604 384 V468 h12 V384z" fill="#3a2010"/><path d="M586 472 q24 -12 48 0" stroke="#3a2010" stroke-width="6" fill="none"/><ellipse cx="610" cy="380" rx="42" ry="9" fill="#5a3018"/><ellipse cx="610" cy="377" rx="42" ry="9" fill="#6a3a1e"/>'
    b += '<g class="panuelo23" style="display:none"><path d="M596 376 q10 -6 22 -2 q4 4 -2 7 q-12 3 -20 -1z" fill="#efe8d8"/><text x="607" y="379" font-family="Georgia" font-size="5" fill="#8a2a20">A</text></g>'
    # Ibarra: camina hasta el velador, deja el pañuelo y se vuelve hacia Leonor
    b += '<g class="ib23" style="transition:transform 1.6s ease-in-out"><g class="ib23f" style="transform-box:fill-box;transform-origin:50% 50%;transition:transform .3s">' + fig(IBARRA.replace('<rect x="28" y="-70" width="12" height="16" fill="#e9dfc7" transform="rotate(8 34 -62)"/>', ''), 470, 474, 1.02, True, who='Comisario Ibarra') + '</g></g>'
    b += f'<g transform="translate({735-205*.78} {478-462*.78}) scale(.78)">{resp(tAit(AITOR_CASA), "Aitor", 735)}</g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .5, [(300,330,170,220,1),(520,330,170,220,.9),(735,340,120,180,.8),(700,150,100,140,.5),(120,400,90,90,.6)], [(420,120,240,'warm',.35,0)], tono=.08)
    return wrap(b)
SVG['salon23'] = salon23()

def despacho(leonor=False, noche=False, inigo=False, abrigo=False):
    b = '<rect width="800" height="500" fill="#20140c"/>'
    b += '<rect width="800" height="320" fill="url(#plkC)"/>'
    for k in range(0, 800, 50): b += f'<path d="M{k} 40V320" stroke="#26180e" stroke-width="3"/>'
    # librería
    b += '<rect x="20" y="40" width="200" height="280" fill="#1a0e08"/>'
    for r in range(5):
        for c in range(9):
            h = 30 + (r*7+c*13) % 14
            b += f'<rect x="{30+c*21}" y="{88+r*52-h}" width="16" height="{h}" fill="{["#5a2a1a","#2a3a4a","#4a4a2a","#3a2a3a"][(r+c)%4]}"/>'
        b += f'<rect x="24" y="{88+r*52}" width="192" height="5" fill="#3a2414"/>'
    # retrato de Don Julián (tapa la caja fuerte)
    b += '<rect x="330" y="60" width="120" height="150" fill="#2a1a0e" stroke="#8a6a2a" stroke-width="6"/><ellipse cx="390" cy="125" rx="32" ry="40" fill="#5a4a3a"/><path d="M360 200q30-40 60 0" fill="#2a2a2a"/><path d="M372 140q18 8 36 0" stroke="#3a2a1a" stroke-width="5"/>'
    # secreter de Leonor (derecha)
    b += '<rect x="560" y="150" width="160" height="200" fill="#4a2a18"/><path d="M560 230h160" stroke="#2a180c" stroke-width="3"/><rect x="574" y="164" width="132" height="56" fill="#3a2014"/><circle cx="640" cy="196" r="7" fill="#c9a24a"/><rect x="637" y="194" width="6" height="10" fill="#1a0e08"/>'
    b += '<rect x="560" y="350" width="10" height="40" fill="#3a2014"/><rect x="710" y="350" width="10" height="40" fill="#3a2014"/>'
    if noche:
        # reloj de pie, parado
        b += '<rect x="486" y="66" width="56" height="266" fill="#3a2010" stroke="#1e1008" stroke-width="3"/><path d="M482 66h64l-6-12h-52z" fill="#2a160a"/>'
        b += '<circle cx="514" cy="104" r="21" fill="#e8dcc0" stroke="#8a6a2a" stroke-width="3"/><path d="M514 104H499" stroke="#1a1a1a" stroke-width="1.6"/><path d="M514 104L519.5 111.1" stroke="#1a1a1a" stroke-width="2.6"/>'
        b += '<rect x="498" y="142" width="32" height="150" fill="#140a04" stroke="#8a6a2a" stroke-width="2"/><path d="M514 146v104" stroke="#c9a24a" stroke-width="2"/><circle cx="514" cy="258" r="9" fill="#c9a24a"/>'
        b += '<g class="ol"><rect x="501" y="196" width="26" height="18" fill="#efe6d0" transform="rotate(-4 514 205)"/><path d="M504 201h20M504 205h16M504 209h18" stroke="#3a2a1a" stroke-width=".8" transform="rotate(-4 514 205)"/></g>'
    # escritorio de Julián con el bloc, el lápiz y la póliza
    b += '<rect y="0" width="800" height="18" fill="#120a05"/><path d="M110 500 L170 360 L640 360 L700 500Z" fill="#2a0e10" opacity=".85"/><path d="M130 490 L182 372 L628 372 L682 490Z" fill="none" stroke="#6a4a20" stroke-width="2" opacity=".5"/>'
    b += '<rect x="180" y="320" width="360" height="22" fill="#5a3a22"/><rect x="190" y="342" width="60" height="140" fill="#3a2414"/><rect x="470" y="342" width="60" height="140" fill="#3a2414"/>'
    b += '<rect x="260" y="300" width="70" height="20" fill="#efe6d0"/><path d="M262 304h66M262 309h50" stroke="#cfc4a8" stroke-width=".8"/><path d="M336 316l40-8" stroke="#c9a24a" stroke-width="3"/>'
    b += '<rect x="400" y="302" width="64" height="18" fill="#e8dcc0" transform="rotate(4 432 311)"/><text x="432" y="313" text-anchor="middle" font-size="4" fill="#2a1d10" font-family="Georgia" transform="rotate(4 432 311)">LA PREVISORA</text>'
    b += '<path d="M490 300v20h14v-20z" fill="#2a2a2a"/>' + ('' if noche else '<g class="a-brillo"><circle cx="497" cy="296" r="70" fill="url(#warm)" opacity=".7"/></g>') + '<path d="M486 300l11-24 11 24z" fill="#6a4a2a"/>'
    # suelo
    b += '<rect y="482" width="800" height="18" fill="#1a0e08"/>'
    if noche:
        # inscripción del retrato (letra pequeña)
        b += '<text x="444" y="204" text-anchor="end" font-size="4.6" fill="#c9a24a" font-family="Georgia" font-style="italic">Julián y Leonor · 12 · IV · 1898</text>'
        # la Biblia familiar, sobre el escritorio
        b += '<rect x="194" y="300" width="56" height="20" rx="2" fill="#2a1408"/><rect x="196" y="300" width="52" height="6" fill="#e8dcc0"/><path d="M222 307v10M217 311h10" stroke="#c9a24a" stroke-width="2"/>'
        # gotas de lacre rojo, secas, del retrato hacia la puerta del pasillo (solo con la linterna)
        b += '<g class="ol">' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r*1.3}" ry="{r*.75}" fill="#d0301e"/><ellipse cx="{x-r*.4}" cy="{y-r*.25}" rx="{r*.4}" ry="{r*.2}" fill="#ff9a80" opacity=".8"/>' for x, y, r in ((392, 470, 3.2), (468, 474, 2.4), (560, 477, 2.8), (650, 474, 2.2), (722, 478, 2.6))) + '</g>'
        if abrigo:
            # el abrigo de Íñigo, empapado, en el sillón
            b += '<g transform="translate(-75 0)"><path d="M600 400h110v70h-110z" fill="#3a2018"/><path d="M594 380h16v90h-16zM700 380h16v90h-16z" fill="#2a160e"/>'
            b += '<path d="M610 384q40-14 84 2l6 70q-48 8-96-2z" fill="#2c2c36"/><path d="M640 392l14 50M664 392l-8 52" stroke="#16161c" stroke-width="3"/><path d="M676 420h16v12h-16z" fill="#1a1a20"/><g class="ol"><path d="M679 422l12-14 8 6-10 12z" fill="#e8dcc0"/><path d="M683 418l8-8" stroke="#8a7a5a" stroke-width=".8"/></g>'
            b += '<g fill="#7a9ab0" opacity=".7"><circle cx="630" cy="458" r="1.6"/><circle cx="672" cy="461" r="1.4"/></g></g>'
        if not inigo:
            # Clara con una vela
            b += fig(CLARA, 735, 488, 1.12)
            b += '<rect x="764" y="380" width="5" height="16" fill="#efe6d0"/><path class="a-llama" d="M766 372q4 5 0 8q-4-3 0-8z" fill="#ffd27a"/><g class="a-brillo"><circle cx="766" cy="378" r="90" fill="url(#warm)" opacity=".8"/></g>'
        else:
            # Clara y Candela, escondidas tras la cortina de la derecha; Íñigo entra por la puerta de la izquierda
            b += '<rect class="luzI" x="0" y="100" width="60" height="390" fill="#c9b48e" opacity=".22"/>'
            b += fig(INIGO, 120, 488, 1.12, cls='borracho')
            b += '<path d="M800 0h-70q20 140 0 500H800z" fill="#3a0e12"/><path d="M740 0q16 140 -4 500" stroke="#2a080c" stroke-width="6" fill="none"/>'
        b += '<rect width="800" height="500" fill="#05070c" opacity=".45"/>'
    if leonor:
        b += '<rect class="luzL" x="740" y="100" width="60" height="390" fill="#c9b48e" opacity=".25"/>'
        b += fig(LEONOR, 760, 488, 1.15, cls='leoD')
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, (.4 if noche else .55), [(497,296,210,190,1),(390,130,150,160,.5)]+([(766,390,110,150,1)] if noche and not inigo else [])+([(110,360,130,180,1)] if inigo else []), ([] if noche else [(497,296,150,'warm',.45,0)]), tono=.1)
    return wrap(b)
SVG['despacho'] = despacho(); SVG['despachoL'] = despacho(True)
SVG['despachoN'] = despacho(noche=True); SVG['despachoI'] = despacho(noche=True, inigo=True); SVG['despachoNA'] = despacho(noche=True, abrigo=True)

def escritorio():
    b = '<rect width="800" height="500" fill="#2c1a0e"/>'
    for k in range(0, 500, 22): b += f'<path d="M0 {k}q400 {8 if k%44 else -6} 800 0" stroke="#1e1208" stroke-width="2" fill="none"/>'
    b += '<rect x="130" y="22" width="592" height="456" rx="5" fill="#1c2c20"/><rect x="130" y="22" width="592" height="456" rx="5" fill="none" stroke="#0e1610" stroke-width="4"/><rect x="144" y="36" width="564" height="428" fill="none" stroke="#b8963e" stroke-width="1.6" opacity=".55"/><rect x="150" y="42" width="552" height="416" fill="none" stroke="#b8963e" stroke-width=".8" opacity=".4"/>'
    b += '<g transform="translate(662 100)"><ellipse cx="4" cy="34" rx="32" ry="8" fill="#000" opacity=".4"/><rect x="-26" y="-4" width="52" height="36" rx="5" fill="#121212"/><rect x="-22" y="0" width="10" height="28" fill="#ffffff" opacity=".08"/><ellipse cx="0" cy="-4" rx="26" ry="8" fill="#2a2a2a"/><ellipse cx="0" cy="-4" rx="11" ry="4" fill="#0a0a1e"/></g><path d="M604 168 l86 -58" stroke="#141414" stroke-width="4" stroke-linecap="round"/><path d="M604 168 l-9 6" stroke="#c9a24a" stroke-width="3"/>'
    b += '<circle cx="646" cy="404" r="30" fill="none" stroke="#4a2c12" stroke-width="5" opacity=".45"/><g transform="translate(632 300) rotate(-12)" fill="none" stroke="#8a7a5a" stroke-width="2.4"><circle cx="-14" cy="0" r="11"/><circle cx="14" cy="0" r="11"/><path d="M-3 0h6M-25 0l-16 -4M25 0l16 -4"/></g>'
    b += '<path d="M800 0 L740 0 Q720 40 744 90" fill="none" stroke="#7a6028" stroke-width="12"/><ellipse cx="768" cy="24" rx="40" ry="26" fill="#1a3a24"/>'
    b += '<rect x="206" y="70" width="320" height="380" fill="#000" opacity=".4" transform="rotate(-3 360 250)"/>'
    b += '<mask id="rubMask"><rect width="800" height="500" fill="#000"/><g id="rubPts"></g></mask>'
    b += '<g transform="rotate(-3 360 250)"><rect x="200" y="60" width="320" height="380" fill="#efe6d0"/><rect x="200" y="60" width="320" height="380" fill="#000" filter="url(#paperT)"/>'
    for k in range(14): b += f'<path d="M214 {100+k*24}H506" stroke="#cfd8e0" stroke-width="1"/>'
    b += '<path d="M236 60V440" stroke="#e0a0a0" stroke-width="1.2"/>'
    b += '<g mask="url(#rubMask)"><rect x="200" y="60" width="320" height="380" fill="#4a4a50"/>'
    b += '<g transform="rotate(-28 435 362)">' + ''.join(f'<text x="435" y="{334+k*20}" text-anchor="middle" font-size="15" fill="#efe6d0" font-family="Georgia" font-style="italic">{t}</text>' for k, t in enumerate(['Esta noche se acaba todo.', 'Que Dios me perdone.', 'J.'])) + '</g></g>'
    b += '<g id="rubFull" opacity="0"><rect x="200" y="60" width="320" height="380" fill="#4a4a50"/>'
    b += '<g transform="rotate(-28 435 362)">' + ''.join(f'<text x="435" y="{334+k*20}" text-anchor="middle" font-size="15" fill="#efe6d0" font-family="Georgia" font-style="italic">{t}</text>' for k, t in enumerate(['Esta noche se acaba todo.', 'Que Dios me perdone.', 'J.'])) + '</g></g></g>'
    # lápiz (se arrastra)
    b += '<g id="lapiz"><g transform="translate(640 330) rotate(-35)"><rect x="-6" y="-110" width="12" height="100" fill="#c9a24a"/><rect x="-6" y="-120" width="12" height="12" fill="#e8a0a0"/><path d="M-6 -10l6 18 6-18z" fill="#e8d0a8"/><path d="M-2 2l2 6 2-6z" fill="#2a2a2a"/></g></g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .45, [(380,250,360,320,1),(700,120,120,110,.8)], [(760,30,400,'warm',.38,0)], tono=.05)
    return wrap(b)
SVG['escritorio'] = escritorio()

def secreter(abierto=False):
    b = '<rect width="800" height="500" fill="#2a180c"/>'
    b += '<rect x="128" y="50" width="560" height="420" fill="#000" opacity=".45"/><rect x="120" y="40" width="560" height="420" fill="#3e2412"/>' + ''.join(f'<path d="M120 {y} q280 {7 if i%2 else -7} 560 0" stroke="#2c180a" stroke-width="2" fill="none"/>' for i,y in enumerate(range(52,460,24))) + '<path d="M120 40h560l-10 10H130z" fill="#6a4424"/><path d="M120 40v420l10-10V50z" fill="#5a381c"/><path d="M680 40v420l-10-10V50z" fill="#24140a"/><path d="M120 460h560l-10-10H130z" fill="#1e1008"/>'
    b += '<rect x="150" y="70" width="500" height="360" fill="#3a2014" stroke="#2a180c" stroke-width="6"/><rect x="176" y="96" width="448" height="308" fill="none" stroke="#8a6a3a" stroke-width="2" opacity=".6"/><path d="M400 110 l40 140 -40 140 -40 -140z" fill="#5a3a1c" opacity=".6"/><path d="M400 110 l40 140 -40 140 -40 -140z" fill="none" stroke="#c9a24a" stroke-width="1.2" opacity=".5"/>'
    b += '<g fill="#b8902e"><ellipse cx="400" cy="420" rx="22" ry="8"/><circle cx="400" cy="250" r="12"/></g><path d="M400 244v12M397 256h6" stroke="#1a0e06" stroke-width="3"/>'
    if abierto:
        b += '<rect x="170" y="90" width="460" height="320" fill="#1a0e08"/>'
        tapa = '<rect class="tapaS" x="150" y="70" width="500" height="360" fill="#3a2014" stroke="#2a180c" stroke-width="6" opacity="0"/>'
        b += '<path d="M220 380q0-50 30-60h40q10 30 0 60z" fill="#1a1a1a"/><path d="M300 380q0-50 30-60h40q10 30 0 60z" fill="#1a1a1a"/><path d="M220 372h80M300 372h80" stroke="#6a5a3a" stroke-width="6"/><g fill="#6a5a3a" opacity=".8"><ellipse cx="240" cy="378" rx="10" ry="3"/><ellipse cx="330" cy="379" rx="12" ry="3"/></g>'
        b += '<g transform="rotate(-8 520 250)"><rect x="450" y="200" width="150" height="100" fill="#efe6d0"/>'
        for k, t in enumerate(['FLORISTERÍA LAS DALIAS', 'Servicio nocturno', '30 de noviembre', 'Entrega: 23:00', '1 ramo blanco', 'Cobrado. Gracias.']):
            b += f'<text x="525" y="{218+k*14}" text-anchor="middle" font-size="{8 if k==0 else 6.5}" fill="#2a1d10" font-family="Georgia">{t}</text>'
        b += '</g>' + tapa
    else:
        b += '<circle cx="400" cy="250" r="90" fill="url(#warm)" opacity=".5"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .45, [(400,250,330,280,1)], [(400,-30,460,'warm',.4,0)], tono=.05)
    return wrap(b)
SVG['secreter'] = secreter(); SVG['secreterA'] = secreter(True)

# ======================= DÍA 5 =======================
G_CRUZ = f'<path d="M0 104q125-30 250 0z" fill="{ink}"/>' + ''.join(f'<rect x="{x-3}" y="{y}" width="6" height="{90-y}" fill="{ink}"/><rect x="{x-12}" y="{y+10}" width="24" height="5" fill="{ink}"/>' for x, y in ((60, 40), (125, 20), (190, 46))) + f'<path d="M100 96q25-10 50 0" stroke="{ink}" stroke-width="4" fill="none"/>'
SVG['periodico5'] = diario('Lunes, 5 de diciembre de 1927', 'ALTAMAR DA HOY SEPULTURA A DON JULIÁN ARRIETA',
  'Entierro a las once en el alto', G_CRUZ,
  ['Toda la familia acompañará al féretro desde','el palacete hasta el cementerio del alto. La','casa quedará cerrada a las visitas hasta la','tarde. El comisario Ibarra asistirá «a título','personal».'],
  'La conservera, todavía parada', G_FABRICA,
  ['Tercera semana de huelga. Los obreros piden','el pago de octubre y noviembre. Nadie de la','familia ha querido decir si la fábrica volverá','a abrir. En el muelle se habla de cerrarla','«para siempre».'],
  [('DISPENSARIO DEL PUERTO', ['Dr. R. Salazar. Consultas de 10 a 13.','Urgencias, a cualquier hora del día o de la noche.']),
   ('CASA DE EMPEÑOS EL MONTE', ['Se presta sobre alhajas, relojes y papeles. Reserva total.'])],
  'ECOS DEL BARRIO',
  ['Doña Puri ha pedido sitio en primera fila para el','entierro. Dice que es «por cercanía». Del sereno y','de la señorita argentina no se sabe si irán.','En el palacete, solo se quedará el servicio.'],
  'Lluvia fina. Viento del noroeste. Pleamar a las 4:10.')

def cocinaP():
    b = '<rect width="800" height="500" fill="#2a2118"/>'
    b += '<rect width="800" height="340" fill="#2e2418"/>'
    for y in range(0, 340, 26):
        o = 0 if (y//26) % 2 else 30
        for x in range(-30, 800, 60): b += f'<rect x="{x+o}" y="{y}" width="58" height="24" fill="#54432f" opacity=".55"/>'
    # puerta de servicio (izquierda) y cajas
    b += '<rect x="30" y="110" width="90" height="230" fill="#2a1c10" stroke="#1a1008" stroke-width="5"/><rect x="44" y="126" width="62" height="70" fill="#6a7a82" opacity=".5"/><circle cx="110" cy="230" r="4" fill="#8a7a5a"/>'
    for (x, y) in ((130, 290), (178, 290), (150, 246)):
        b += f'<rect x="{x}" y="{y}" width="46" height="44" fill="#7a5a32" stroke="#4a3418" stroke-width="2"/><text x="{x+23}" y="{y+20}" text-anchor="middle" font-size="5" fill="#2a1c0c" font-family="Georgia">CONSERVAS</text><text x="{x+23}" y="{y+28}" text-anchor="middle" font-size="5" fill="#2a1c0c" font-family="Georgia">ARRIETA</text><text x="{x+23}" y="{y+36}" text-anchor="middle" font-size="3.4" fill="#2a1c0c" font-family="Georgia">envases vacíos</text>'
    # cobres colgados
    b += '<path d="M260 60H520" stroke="#2a1c10" stroke-width="4"/>'
    for k, x in enumerate((280, 330, 385, 440, 495)):
        r = 18 + (k % 3) * 5
        b += f'<path d="M{x} 60v14" stroke="#2a1c10" stroke-width="2"/><circle cx="{x}" cy="{74+r}" r="{r}" fill="#b0643a"/><path d="M{x-r+4} {74+r}a{r-4} {r-4} 0 0 1 {2*r-8} 0" fill="#d4885a" opacity=".6"/>'
    # fogón
    b += '<rect x="250" y="200" width="250" height="140" fill="#1c1c1e"/><rect x="250" y="190" width="250" height="14" fill="#2c2c30"/><rect x="270" y="250" width="70" height="50" fill="#2c2c30"/><rect class="a-llama" x="282" y="262" width="46" height="26" fill="#ff8a30" opacity=".85"/><rect x="400" y="250" width="80" height="70" fill="#2c2c30"/>'
    b += '<path d="M300 160h50v32h-50z" fill="#8a8a8a"/><path d="M304 160q21-12 42 0" fill="#9a9a9a"/><g class="a-humo"><path d="M325 150q-8-20 4-40M318 140q-6-14 2-26" stroke="#d8d0c0" stroke-width="5" fill="none" opacity=".35"/></g>'
    b += '<g class="a-brillo"><circle cx="305" cy="275" r="90" fill="url(#warm)" opacity=".7"/></g>'
    # mesa
    b += '<rect x="420" y="360" width="260" height="16" fill="#6a4a2a"/><rect x="430" y="376" width="14" height="110" fill="#4a3018"/><rect x="656" y="376" width="14" height="110" fill="#4a3018"/>'
    b += '<ellipse cx="480" cy="356" rx="26" ry="6" fill="#d8d0c0"/><path d="M560 356l40-10l6 8l-40 8z" fill="#c9b48e"/><path d="M610 352h30v6h-30z" fill="#8a8680"/>'
    # despensa (derecha, oscura)
    b += '<rect x="620" y="80" width="150" height="260" fill="#0c0906" stroke="#2a1c10" stroke-width="6"/>'
    for k in range(4): b += f'<rect x="628" y="{130+k*52}" width="134" height="5" fill="#1a120a"/>'
    for k in range(4):
        for j in range(5):
            if (k, j) == (3, 3): continue
            b += f'<rect x="{634+j*26}" y="{100+k*52}" width="16" height="30" rx="3" fill="#2a2418"/>'
    # frasquito del dispensario (escondido detrás de los tarros)
    b += '<g><rect x="714" y="270" width="12" height="22" rx="2" fill="#2a3a4a"/><rect x="716" y="264" width="8" height="7" fill="#1a1a1a"/><rect x="715" y="276" width="10" height="9" fill="#d8d0c0"/></g>'
    b += '<rect x="620" y="80" width="150" height="260" fill="#000" opacity=".55"/>'
    # suelo
    b += '<rect y="340" width="800" height="160" fill="#3a2c1e"/>'
    for x in range(0, 800, 50): b += f'<path d="M{x} 340l{(x-400)*.25} 160" stroke="#2a2016" stroke-width="2"/>'
    # Benigna junto al fogón, con la escoba
    b += fig(who='Benigna', g=PJ.NF(PJ.benigna_base), x=545, y=470, s=1.25)
    # la escoba, delante, en su mano derecha
    # la escoba, delante, agarrada con las dos manos
    b += ('<g class="a-escoba"><path d="M566 300L600 452" stroke="#8a6a3a" stroke-width="5" stroke-linecap="round"/><path d="M588 448h26l10 30h-46z" fill="#b89a5a"/><path d="M584 462h34M582 470h38" stroke="#8a6a3a" stroke-width="1.5"/>'
          '<path d="M515 268Q528 330 571 336M575 268Q600 340 586 394" stroke="#1e1e24" stroke-width="14" fill="none" stroke-linecap="round"/>'
          '<circle cx="574" cy="335" r="7" fill="url(#skin)"/><circle cx="587" cy="395" r="7" fill="url(#skin)"/></g>')
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .55, [(305,275,230,210,1),(545,330,170,230,1),(75,160,90,120,.6)], [(305,275,170,'fire',.5,0)], humo=.15, tono=.1)
    return wrap(b)
SVG['cocinaP'] = cocinaP()

SALAZAR_D = SALAZAR_OLD.replace('<ellipse cx="0" cy="-140" rx="19" ry="4" fill="#151515"/>',
  '<path d="M-13 -132q0-6 2-8M13 -132q0-6-2-8" stroke="#b8b4ac" stroke-width="3" fill="none"/><ellipse cx="0" cy="-140" rx="19" ry="4" fill="#151515"/>')  # siempre con su bombín
SALAZAR_D = SALAZAR_D.replace('<rect x="-5" y="-118"', '<path d="M-22 -96q-20 20 -26 54" stroke="#4a4c50" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="-48" cy="-40" r="5" fill="url(#skin)"/><rect x="-5" y="-118"', 1)
SALAZAR_D = re.sub(r'<g><rect x="52" y="-22".*?</g>', '', SALAZAR_D, flags=re.S)
SALAZAR_D = PJ.NF(PJ.salazar)

def dispensario(doctor=True, libro=False):
    b = '<defs><pattern id="tile" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="#8e948c"/><path d="M0 23.5H24M23.5 0V24" stroke="#b8b6aa" stroke-width="1"/></pattern></defs>'
    b += '<rect width="800" height="500" fill="#2a2a28"/><rect width="800" height="350" fill="url(#tile)"/><rect y="330" width="800" height="20" fill="#2a4a4a"/>'
    # diploma
    b += '<rect x="360" y="50" width="90" height="66" fill="#efe6d0" stroke="#4a3a1a" stroke-width="5"/><text x="405" y="72" text-anchor="middle" font-size="6.5" fill="#2a1d10" font-family="Georgia">LICENCIADO EN MEDICINA</text><text x="405" y="86" text-anchor="middle" font-size="5" fill="#2a1d10" font-family="Georgia">Ramón Salazar Ortiz</text><text x="405" y="98" text-anchor="middle" font-size="4.5" fill="#2a1d10" font-family="Georgia">Valladolid, 1901</text><circle cx="430" cy="106" r="5" fill="#a3271c"/>'
    # estantería detrás del mostrador
    for k in range(2):
        y = 150 + k * 60
        b += f'<rect x="300" y="{y+40}" width="250" height="5" fill="#5a4a3a"/>'
        for j in range(9):
            col = ['#7a3a2a', '#2a4a6a', '#5a6a3a', '#8a7a5a'][(j + k) % 4]
            b += f'<rect x="{308+j*27}" y="{y+12}" width="16" height="28" rx="3" fill="{col}" opacity=".85"/><rect x="{310+j*27}" y="{y+22}" width="12" height="8" fill="#efe6d0"/>'
    # armario de cristal (izquierda)
    b += '<rect x="40" y="90" width="170" height="320" fill="#4a3a2a"/><rect x="52" y="102" width="146" height="230" fill="#9aa8a8" opacity=".35"/>'
    for k in range(3): b += f'<rect x="52" y="{170+k*70}" width="146" height="5" fill="#4a3a2a"/>'
    for j in range(6): b += f'<rect x="{60+j*23}" y="{140+(j%2)*4}" width="15" height="28" rx="3" fill="{["#7a3a2a","#2a4a6a","#5a6a3a"][j%3]}"/>'
    b += '<path d="M125 102V332" stroke="#4a3a2a" stroke-width="4"/><circle cx="118" cy="230" r="3" fill="#c9a24a"/><circle cx="132" cy="230" r="3" fill="#c9a24a"/>'
    b += '<rect x="52" y="345" width="146" height="50" fill="#3a2c1e"/><circle cx="125" cy="370" r="3" fill="#c9a24a"/>'
    b += '<path d="M70 110l40 200" stroke="#fff" stroke-width="6" opacity=".15"/>'
    # perchero con el impermeable de mar (derecha)
    b += '<path d="M700 470V110" stroke="#3a2a1a" stroke-width="7"/><path d="M670 120h60" stroke="#3a2a1a" stroke-width="5"/><path d="M680 470h40" stroke="#3a2a1a" stroke-width="8"/>'
    b += '<path d="M686 124q-30 10-34 60l-10 170h104l-10-170q-4-50-34-60z" fill="#3a4a2a"/><path d="M700 126v228" stroke="#2a3820" stroke-width="2"/><path d="M660 200q8 40 2 120M740 200q-8 40-2 120" stroke="#4a5a38" stroke-width="3" fill="none" opacity=".7"/>'
    b += '<g fill="#e8e6e0" opacity=".55"><circle cx="664" cy="240" r="1.6"/><circle cx="676" cy="300" r="1.4"/><circle cx="722" cy="260" r="1.6"/><circle cx="732" cy="320" r="1.3"/><circle cx="690" cy="340" r="1.5"/></g>'
    b += ''.join(f'<g class="a-gota" style="animation-delay:-{d}s"><path d="M{x} 356q2 6 0 8q-2-2 0-8z" fill="#9ab8c8" opacity=".8"/></g>' for x, d in ((660, 0), (700, 1.1), (736, 2.0)))
    b += '<ellipse cx="700" cy="470" rx="34" ry="4" fill="#5a6a72" opacity=".5"/>'
    # suelo
    b += '<rect y="350" width="800" height="150" fill="#1e1e1c"/><g class="a-lampara" style="transform-origin:430px 0px"><path d="M430 0V96" stroke="#000" stroke-width="2"/><path d="M406 96H454L466 118H394Z" fill="#1c2a22"/><path d="M406 96H454L456 102H404Z" fill="#3a5a48"/></g>'
    for x in range(0, 900, 60): b += f'<path d="M{x} 350l-60 150" stroke="#2e2e2a" stroke-width="2"/>'
    # doctor
    if doctor: b += fig(SALAZAR_D, 430, 545, 1.18, cls='docG')
    b += f'<g class="chaval" opacity="0">{fig(TXOMIN, 770, 330, 1.5)}</g>'
    # mostrador
    b += '<rect x="250" y="440" width="340" height="14" fill="#5a4a3a"/><rect x="260" y="454" width="320" height="46" fill="#4a3a2a"/><path d="M260 480h320" stroke="#3a2c1e" stroke-width="3"/>'
    b += '<path d="M300 440v-26h4v26M290 414h24M292 414l-6 12h16zM312 414l-6 12h16z" stroke="#c9a24a" stroke-width="2" fill="#c9a24a" opacity=".85"/>'
    b += '<rect x="500" y="424" width="60" height="16" fill="#2a3a2a"/><rect x="504" y="427" width="52" height="10" fill="#efe6d0"/>'
    if libro:
        # una esquina del registro de morfina asoma por el borde del mostrador
        b += '<path d="M262 440L292 436L286 451Q274 449 264 447Z" fill="#efe6d0" stroke="#b8ac90" stroke-width=".7"/><path d="M268 442H284M267 445H282" stroke="#7a6a52" stroke-width=".6"/>'
    b += '<rect width="800" height="500" fill="url(#vig)" opacity=".7"/>'
    b = conluz(b, .55, [(430,260,310,270,1)], [(430,118,250,'cold',.45,26)], tono=.14)
    return wrap(b)
SVG['dispensario'] = dispensario(); SVG['dispensarioV'] = dispensario(False); SVG['dispensario17'] = dispensario(libro=True)

# frascos del armario: (etiqueta, dosis)
# ordenados de menos a más granos (la solución): 36 · 44 · 48 · 57,6 · 96 · 108
FRASCOS = [('Bicarbonato', 'ʒ ½'), ('Ruibarbo', 'gr. 44'), ('Bromuro potásico', '℈ 2'),
           ('Sal de Epsom', '℥ 1/10'), ('Tint. de valeriana', '℈ 4'), ('Polvo de quina', 'ʒ 1½')]
FR_COL = ['#7a3a2a', '#2a4a6a', '#5a6a3a', '#6a4a7a', '#8a6a2a', '#3a6a6a']
def armario():
    b = '<rect width="800" height="500" fill="#1e1a16"/>'
    b += '<rect x="68" y="28" width="620" height="470" fill="#000" opacity=".45"/><path d="M60 20 Q370 -14 680 20Z" fill="#3a2a1a"/><rect x="60" y="20" width="620" height="470" fill="#4a3a2a"/>' + ''.join(f'<path d="M60 {y} q300 5 620 0" stroke="#3a2c1e" stroke-width="1.4" fill="none"/>' for y in (24,30,476,482,486)) + '<path d="M60 20h620l-8 8H68z" fill="#6a5238"/><path d="M60 20v470l8-8V28z" fill="#5a4430"/>' + '<rect x="80" y="40" width="580" height="430" fill="#cfd6d2"/><rect x="80" y="40" width="580" height="430" fill="#000" opacity=".18"/>'
    b += '<rect x="80" y="360" width="580" height="12" fill="#4a3a2a"/><rect x="80" y="150" width="580" height="10" fill="#4a3a2a"/>'
    b += '<path d="M100 40 L170 360 M140 40 L196 260 M560 160 L604 360 M590 160 L620 290" stroke="#ffffff" stroke-width="12" opacity=".05"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="1" fill="#e8e4dc" opacity=".3"/>' for x,y in [(120,80),(300,120),(480,70),(620,110),(200,400),(540,420),(380,300),(260,60)])
    # tarjeta del doctor
    b += '<g transform="rotate(-2 370 98)"><rect x="240" y="58" width="260" height="78" fill="#efe6d0"/><text x="370" y="82" text-anchor="middle" font-size="15" fill="#2a1d10" font-family="Georgia" font-style="italic">Cada cosa en su sitio:</text><text x="370" y="102" text-anchor="middle" font-size="15" fill="#2a1d10" font-family="Georgia" font-style="italic">de más a menos,</text><text x="370" y="122" text-anchor="middle" font-size="15" fill="#2a1d10" font-family="Georgia" font-style="italic">empezando por la derecha. R. S.</text></g>'
    # selección
    b += '<ellipse class="frSel" cx="0" cy="356" rx="44" ry="10" fill="#ffd27a" opacity="0"/>'
    for k, (nom, dosis) in enumerate(FRASCOS):
        c = FR_COL[k]
        b += f'<g class="fr" data-k="{k}" style="transform:translate({140+k*92}px,0px)">'
        b += f'<rect x="-30" y="232" width="60" height="124" rx="10" fill="{c}" opacity=".92"/><rect x="-14" y="212" width="28" height="22" fill="{c}"/><rect x="-17" y="200" width="34" height="14" rx="3" fill="#2a2018"/>'
        b += f'<path d="M-22 244v100" stroke="#fff" stroke-width="5" opacity=".2"/>'
        b += f'<rect x="-27" y="262" width="54" height="66" fill="#efe6d0"/><rect x="-27" y="262" width="54" height="66" fill="none" stroke="#8a6a2a" stroke-width="1.2"/>'
        b += f'<text x="0" y="276" text-anchor="middle" font-size="6.2" fill="#2a1d10" font-family="Georgia">{nom}</text>'
        b += f'<text x="0" y="306" text-anchor="middle" font-size="{16 if len(dosis)>5 else 19}" fill="#2a1d10" font-family="Georgia,\'Noto Serif\',serif" font-weight="bold">{dosis}</text>'
        b += f'<text x="0" y="322" text-anchor="middle" font-size="4.2" fill="#2a1d10" font-family="Georgia">Dispensario del Puerto</text></g>'
    # cajón (cerrado / abierto)
    b += '<rect x="80" y="380" width="580" height="80" fill="#3a2c1e"/><rect class="cajonC" x="300" y="396" width="140" height="48" fill="#4a3a2a" stroke="#2a1c10" stroke-width="3"/>'
    b += '<g class="cajonA" opacity="0"><rect x="280" y="400" width="180" height="70" fill="#2a1c10"/><rect x="296" y="404" width="148" height="56" fill="#efe6d0" transform="rotate(-3 370 432)"/><text x="370" y="424" text-anchor="middle" font-size="9" fill="#2a1d10" font-family="Georgia" transform="rotate(-3 370 432)">FICHA CLÍNICA</text><text x="370" y="440" text-anchor="middle" font-size="8" fill="#2a1d10" font-family="Georgia" font-style="italic" transform="rotate(-3 370 432)">Arrieta, Julián</text></g>'
    # receta del doctor (letra pequeña, en el lateral): cuánto vale cada medida en granos
    b += '<g transform="rotate(2 738 200)"><rect x="688" y="112" width="104" height="176" fill="#efe8d6"/><rect x="688" y="112" width="104" height="176" fill="#000" filter="url(#paperT)"/>'
    b += '<text x="694" y="130" font-size="10" fill="#2a1d10" font-family="Georgia" font-style="italic">Rp/</text><text x="714" y="129" font-size="5.6" fill="#2a1d10" font-family="Georgia" font-style="italic">Pesas de botica</text>'
    b += '<path d="M694 136H786" stroke="#8a7a5a" stroke-width=".5"/>'
    for k, (m, n, g) in enumerate([('gr.', 'grano', '1 gr.'), ('℈', 'escrúpulo', '24 gr.'), ('ʒ', 'dracma', '72 gr.'), ('℥', 'onza', '576 gr.')]):
        y = 154 + k*22
        b += f'<text x="702" y="{y}" text-anchor="middle" font-size="8" fill="#2a1d10" font-family="Georgia,\'Noto Serif\',serif">{m}</text><text x="716" y="{y}" font-size="5.8" fill="#2a1d10" font-family="Georgia" font-style="italic">1 {n}</text><text x="786" y="{y}" text-anchor="end" font-size="5.6" fill="#2a1d10" font-family="Georgia">= {g}</text>'
    b += '<path d="M694 236H786" stroke="#8a7a5a" stroke-width=".5"/><text x="740" y="250" text-anchor="middle" font-size="5.4" fill="#2a1d10" font-family="Georgia" font-style="italic">½ = media · 1/10 = una décima</text>'
    b += '<text x="786" y="278" text-anchor="end" font-size="6" fill="#2a1d10" font-family="Georgia" font-style="italic">R. S.</text><circle cx="740" cy="116" r="3" fill="#8a1a1a"/></g>'
    b += '<rect width="800" height="500" fill="url(#vig)" opacity=".6"/>'
    b = conluz(b, .45, [(370,250,390,320,1),(730,140,100,140,.8)], [(250,-30,460,'warm',.32,0)], tono=.05)
    return wrap(b)
SVG['armario'] = armario()

# ======================= DÍA 6 =======================
SVG['periodico6'] = diario('Martes, 6 de diciembre de 1927', 'ALTAMAR DESPIDE A DON JULIÁN; EL TESTAMENTO, EN EL AIRE',
  'Medio barrio subió al alto', G_CRUZ,
  ['Medio Altamar subió ayer al cementerio del alto.','Doña Leonor, del brazo de su hijo, no derramó','una lágrima. El comisario Ibarra asistió «a','título personal». Benigna, el ama de llaves,','lloró por todos.'],
  '¿Dónde está el papel nuevo?', G_NOTARIO,
  ['El notario Etxeberria se niega a hablar. En el','muelle se dice que Don Julián dejó un papel','nuevo, guardado «donde nadie mira». Íñigo','Arrieta celebró anoche el duelo en el Casino.','Hasta el amanecer.'],
  [('CASINO DE ALTAMAR', ['Esta noche, baile de invierno.','Ruleta y orquesta hasta el amanecer.']),
   ('RELOJERÍA ETXEBERRIA', ['Se arreglan relojes de pie y de bolsillo. A domicilio.'])],
  'ECOS DEL BARRIO',
  ['La viuda de Arrieta pasará esta noche en casa de','su hermana, en Hondarribia. El palacete queda en','manos del servicio. Doña Puri pregunta: ¿y quién','vigila al heredero?'],
  'Noche cerrada, sin luna. Pleamar a las 4:50.')

def cocinaN():
    b = '<rect width="800" height="500" fill="#14100c"/>'
    b += '<rect width="800" height="340" fill="#241c14"/>'
    for y in range(0, 340, 26):
        o = 0 if (y//26) % 2 else 30
        for x in range(-30, 800, 60): b += f'<rect x="{x+o}" y="{y}" width="58" height="24" fill="#2a2118" opacity=".55"/>'
    b += '<rect x="30" y="110" width="90" height="230" fill="#120c06" stroke="#0a0604" stroke-width="5"/><rect x="44" y="126" width="62" height="70" fill="#1e2a34" opacity=".8"/>'
    b += '<path d="M260 60H520" stroke="#0e0a06" stroke-width="4"/>'
    for k, x in enumerate((280, 330, 385, 440, 495)):
        r = 18 + (k % 3) * 5
        b += f'<path d="M{x} 60v14" stroke="#0e0a06" stroke-width="2"/><circle cx="{x}" cy="{74+r}" r="{r}" fill="#4a2a18"/>'
    b += '<rect x="250" y="200" width="250" height="140" fill="#0e0e10"/><rect x="282" y="262" width="46" height="26" fill="#ff5a20" opacity=".35"/>'
    b += '<rect x="420" y="360" width="260" height="16" fill="#2a1c10"/><rect x="430" y="376" width="14" height="110" fill="#1e140a"/><rect x="656" y="376" width="14" height="110" fill="#1e140a"/>'
    b += '<rect x="620" y="80" width="150" height="260" fill="#060403" stroke="#120c06" stroke-width="6"/>'
    b += '<rect y="340" width="800" height="160" fill="#181209"/>'
    # Clara con una vela, junto a la puerta de servicio
    b += fig(CLARA, 190, 470, 1.15)
    b += '<rect x="219" y="362" width="5" height="16" fill="#efe6d0"/><path class="a-llama" d="M221 354q4 5 0 8q-4-3 0-8z" fill="#ffd27a"/><g class="a-brillo"><circle cx="221" cy="360" r="150" fill="url(#warm)" opacity=".9"/></g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .6, [(221,360,190,210,1)], [(221,358,150,'warm',.5,0)], tono=.08)
    return wrap(b)
SVG['cocinaN'] = cocinaN()

def cajaF(abierta=False):
    b = '<rect width="800" height="500" fill="#24140e"/>' + ''.join(f'<rect x="{x}" y="0" width="18" height="430" fill="#1a0c08" opacity=".7"/><path d="M{x+34} 30 q8 12 0 24 q-8 12 0 24" stroke="#3a2014" stroke-width="2" fill="none" opacity=".7"/>' for x in range(0,800,50))
    b += '<rect y="430" width="800" height="70" fill="#140a06"/><rect y="426" width="800" height="8" fill="#3a2010"/><rect x="238" y="80" width="340" height="360" rx="8" fill="#000" opacity=".5"/>'
    # el retrato apartado a un lado
    b += '<g transform="rotate(-14 120 250)"><rect x="40" y="110" width="150" height="190" fill="#2a1a0e" stroke="#8a6a2a" stroke-width="8"/><ellipse cx="115" cy="190" rx="40" ry="50" fill="#5a4a3a"/></g>'
    b += '<rect x="230" y="70" width="340" height="360" rx="8" fill="#3a3e44" stroke="#1a1c20" stroke-width="8"/><path d="M234 74h332l-8 8H242z" fill="#6a7078"/><path d="M234 74v352l8-8V82z" fill="#5a6068"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="#22262a"/><circle cx="{x-1}" cy="{y-1}" r="1.3" fill="#8a9098"/>' for x in (240,560) for y in range(84,430,38))
    if not abierta:
        b += '<rect x="250" y="90" width="300" height="320" rx="6" fill="#4a5058"/><text x="400" y="124" text-anchor="middle" font-size="11" fill="#c9a24a" font-family="Georgia" letter-spacing="3">CAJAS FUERTES · BILBAO</text>'
        for i in range(3):
            x = 300 + i*100
            b += f'<path d="M{x-18} 176l18-22 18 22z" fill="#c9a24a"/>'
            b += f'<rect x="{x-34}" y="196" width="68" height="56" rx="4" fill="#14161a" stroke="#c9a24a" stroke-width="2"/><text class="cifra" data-i="{i}" x="{x}" y="236" text-anchor="middle" font-size="32" fill="#efe6d0" font-family="Georgia">0</text>'
            b += f'<path d="M{x-18} 272l18 22 18-22z" fill="#c9a24a"/>'
        b += '<circle cx="400" cy="350" r="28" fill="#2a2c30" stroke="#c9a24a" stroke-width="3"/><path d="M400 350h38" stroke="#c9a24a" stroke-width="8" stroke-linecap="round"/>'
    else:
        b += '<rect x="250" y="90" width="300" height="320" fill="#0e0c0a"/><path d="M250 90l-120 30v320l120-30z" fill="#4a5058" stroke="#1a1c20" stroke-width="4"/>'
        b += '<rect x="270" y="300" width="260" height="8" fill="#2a2a2a"/><rect x="290" y="270" width="70" height="30" fill="#6a8a5a"/><rect x="296" y="264" width="70" height="30" fill="#7a9a6a"/>'
        b += '<g transform="rotate(-4 450 250)"><rect x="380" y="190" width="140" height="100" fill="#efe6d0"/><text x="450" y="226" text-anchor="middle" font-size="13" fill="#2a1d10" font-family="Georgia" font-style="italic">Testamento</text><text x="450" y="246" text-anchor="middle" font-size="8" fill="#2a1d10" font-family="Georgia">Julián Arrieta Goñi</text><circle cx="490" cy="272" r="9" fill="#8a1a1a"/><path d="M487 264l2 4-2 3 3 3-1 3" stroke="#3a0808" stroke-width=".9" fill="none" opacity=".8"/></g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .5, [(400,250,300,290,1)], [(400,-30,440,'warm',.38,0)], tono=.06)
    return wrap(b)
SVG['cajaF'] = cajaF(); SVG['cajaA'] = cajaF(True)

def calle():
    b = '<rect width="800" height="500" fill="#0a0c12"/>'
    # tapia y fachada del palacete
    b += '<rect y="120" width="800" height="300" fill="#1e1c1a"/>'
    for y in range(120, 420, 22):
        o = 0 if (y//22) % 2 else 24
        for x in range(-24, 800, 48): b += f'<rect x="{x+o}" y="{y}" width="46" height="20" fill="#24221f" opacity=".7"/>'
    b += '<path d="M0 120h800" stroke="#121110" stroke-width="8"/>'
    for x in (160, 470): b += f'<rect x="{x}" y="150" width="40" height="60" fill="#14181e"/><rect x="{x+4}" y="154" width="32" height="52" fill="#1e2a36" opacity=".6"/>'
    # puerta de servicio
    b += '<rect x="640" y="250" width="70" height="170" fill="#140c06" stroke="#0a0604" stroke-width="5"/><circle cx="700" cy="340" r="3" fill="#6a5a3a"/><text x="675" y="244" text-anchor="middle" font-size="7" fill="#5a4a3a" font-family="Georgia">SERVICIO</text>'
    # farola de gas
    b += '<rect x="317" y="200" width="6" height="220" fill="#111"/><path d="M308 196h24l-4 22h-16z" fill="#1e1a14"/><rect x="313" y="200" width="14" height="14" fill="#ffd28a"/><g class="a-brillo"><circle cx="320" cy="210" r="120" fill="url(#warm)" opacity=".75"/></g>'
    # calle mojada
    b += '<rect y="420" width="800" height="80" fill="#14161a"/><path d="M0 420h800" stroke="#2a2c30" stroke-width="3"/>'
    b += '<ellipse cx="320" cy="460" rx="70" ry="6" fill="#ffd28a" opacity=".12"/>'
    # el otro sereno, con su farol (lo mueve el guion)
    est_ = ESTIBADOR.replace('COL2', '#2a2e36').replace('COL', '#30343c')
    b += f'<g class="otroS" style="transform:translate(200px,0px)">{fig(est_, 0, 470, 1.4, who="El otro sereno")}<path d="M20 340v14" stroke="#111" stroke-width="2"/><rect x="13" y="354" width="14" height="18" fill="#ffd28a"/><circle cx="20" cy="363" r="80" fill="url(#warm)"/></g>'
    # Aitor esperando en la sombra
    b += '<rect x="0" y="120" width="120" height="380" fill="#000" opacity=".45"/>'
    b += aitor(70, 478, .72)
    b += '<rect width="800" height="500" fill="#05070c" opacity=".35"/><rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(b)
SVG['calle'] = calle()

# ======================= DÍA 7 =======================
OBRERA = """<g>
 <ellipse cx="0" cy="0" rx="28" ry="5" fill="#000" opacity=".4"/>
 <path d="M-24 0q2-96 24-136q22 40 24 136z" fill="COL"/>
 <path d="M-16 -110h32l5 106h-42z" fill="#d8d2c2"/>
 <path d="M-20 -124q-12 26 -2 52M20 -124q12 26 2 52" stroke="COL" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="-22" cy="-70" r="4.5" fill="url(#skin)"/><circle cx="22" cy="-70" r="4.5" fill="url(#skin)"/>
 <rect x="-4" y="-146" width="8" height="10" fill="#c9a084"/>
 <ellipse cx="0" cy="-156" rx="11" ry="13" fill="url(#skin)"/>
 <path d="M-13 -158q0-16 13-16q13 0 13 16l2 8q-15-8-30 0z" fill="PAN"/>
 <circle cx="-4" cy="-156" r="1.4" fill="#2a2018"/><circle cx="4" cy="-156" r="1.4" fill="#2a2018"/><path d="M-4 -148q4 2 8 0" stroke="#7a4f3f" stroke-width="1.2" fill="none"/>
</g>"""
OBRERA = PJ.NF(PJ.obrera)
def obrera(x, y, s, col, pan, flip=False, who=None):
    return fig(OBRERA.replace('COL', col).replace('PAN', pan), x, y, s, flip, who=who)
REMEDIOS = """<g>
 <ellipse cx="0" cy="0" rx="32" ry="6" fill="#000" opacity=".45"/>
 <path d="M-28 0q0-110 28-160q28 50 28 160z" fill="#1a1a1e"/>
 <path d="M-22 -140q22-12 44 0" stroke="#2a2a30" stroke-width="12" fill="none"/>
 <path d="M-24 -134q-10 30 -2 62M24 -134q10 30 2 62" stroke="#1a1a1e" stroke-width="11" fill="none" stroke-linecap="round"/><circle cx="-26" cy="-72" r="5" fill="url(#skin)"/><circle cx="26" cy="-72" r="5" fill="url(#skin)"/>
 <path d="M26 -70v18" stroke="#8a7a5a" stroke-width="2"/><circle cx="26" cy="-50" r="4" fill="none" stroke="#c9a24a" stroke-width="1.6"/>
 <rect x="-5" y="-170" width="10" height="12" fill="#c9a084"/>
 <ellipse cx="0" cy="-182" rx="13" ry="15" fill="url(#skin)"/>
 <path d="M-14 -186q2-16 14-16q12 0 14 16q-6-8-14-8t-14 8z" fill="#3a3a3a"/><circle cx="0" cy="-200" r="6" fill="#3a3a3a"/>
 <circle cx="-5" cy="-183" r="1.6" fill="#2a2018"/><circle cx="5" cy="-183" r="1.6" fill="#2a2018"/><path d="M-6 -173h12" stroke="#6a3f2f" stroke-width="1.4"/>
 <path d="M-9 -189l6 2M9 -189l-6 2" stroke="#2a2a2a" stroke-width="1.6"/>
</g>"""
REMEDIOS = PJ.NF(PJ.remedios)
G_LATAS = f'<g fill="{ink}">' + ''.join(f'<rect x="{60+c*30+r*15}" y="{76-r*18}" width="26" height="15" rx="3"/>' for r in range(4) for c in range(6) if c < 6-r) + '</g>'
SVG['periodico7'] = diario('Miércoles, 7 de diciembre de 1927', 'LA VIUDA REABRE LA CONSERVERA; EL MUELLE SIGUE PARADO',
  'Las mujeres vuelven a las latas', G_FABRICA,
  ['Doña Leonor Arrieta reabrió ayer la conservera','con las mujeres del barrio. Los estibadores','siguen en huelga y no cargan ni una caja.','La máquina del accidente sigue parada','«hasta nueva orden».'],
  'Latas que nadie carga', G_LATAS,
  ['En el almacén se amontonan las cajas sin','embarcar. «Si no salen esta semana, se','pierde la campaña», dice la encargada,','Doña Remedios. Mateo «el Rubio» responde:','«Antes, que arreglen la máquina».'],
  [('CAFÉ ROYAL', ['Calle del Farol. Esta noche, LOLA y sus «artistas».','Reservados discretos. Hasta el amanecer.']),
   ('ULTRAMARINOS ZABALETA', ['Bacalao, aceite y velas. Se fía a las conserveras.'])],
  'ECOS DEL BARRIO',
  ['A la señorita argentina se la vio ayer de noche','cerca del palacete. Doña Puri no da crédito:','«¿A esas horas? ¿Y sola?». No iba sola: iba','con el sereno. Doña Puri, menos todavía.'],
  'Viento sur. Cielo despejado. Pleamar a las 5:30.')

def conservera():
    b = '<rect width="800" height="500" fill="#1e1e1c"/>'
    b += '<rect width="800" height="330" fill="#2e2e2a"/>'
    for x in range(0, 800, 100): b += f'<path d="M{x} 0V330" stroke="#4a4a44" stroke-width="10"/>'
    b += '<path d="M0 40h800" stroke="#3a3a34" stroke-width="12"/>'
    for x in (120, 360, 600): b += f'<rect x="{x}" y="70" width="90" height="120" fill="#8a9a9a" opacity=".6"/><path d="M{x+45} 70v120M{x} 130h90" stroke="#4a4a44" stroke-width="4"/>'
    # vapor de las calderas
    b += '<g class="a-humo"><g filter="url(#b5)" opacity=".5"><ellipse cx="700" cy="220" rx="60" ry="40" fill="#e8e6e0"/><ellipse cx="660" cy="170" rx="40" ry="30" fill="#e8e6e0"/></g></g>'
    b += '<rect x="650" y="230" width="110" height="110" fill="#2a2a2a"/><rect x="664" y="300" width="80" height="26" fill="#ff8a30" opacity=".6"/>'
    b += '<path d="M0 52H800M0 60H800" stroke="#141412" stroke-width="5"/><path d="M600 60V230" stroke="#141412" stroke-width="8"/>'
    b += ''.join(f'<g class="a-lampara" style="transform-origin:{x}px 60px;animation-delay:-{x%3}s"><path d="M{x} 60V134" stroke="#000" stroke-width="2"/><path d="M{x-22} 134H{x+22}L{x+30} 152H{x-30}Z" fill="#1a1c1a"/><ellipse cx="{x}" cy="154" rx="14" ry="5" fill="#ffd98a"/></g>' for x in (270,400))
    # mesa larga de enlatar
    b += '<rect y="330" width="800" height="170" fill="#262622"/>'
    b += '<rect x="120" y="360" width="460" height="16" fill="#7a6a52"/><rect x="130" y="376" width="12" height="100" fill="#5a4a36"/><rect x="560" y="376" width="12" height="100" fill="#5a4a36"/>'
    for k in range(12): b += f'<rect x="{140+k*36}" y="{348-(k%3)*2}" width="18" height="12" rx="3" fill="#b8bcc0"/>'
    b += '<ellipse cx="230" cy="358" rx="22" ry="5" fill="#9aa8b0"/><path d="M215 356l12-4l8 3" stroke="#6a7a82" stroke-width="2"/>'
    # obreras y la encargada
    b += obrera(210, 470, 1.15, '#4a3a44', '#a3271c')
    b += obrera(330, 472, 1.12, '#2e3a46', '#d8c070', flip=True, who='La obrera charlatana')
    b += obrera(470, 470, 1.15, '#3a4436', '#e8e2d4')
    b += fig(REMEDIOS, 640, 482, 1.12, who='Doña Remedios')
    # Aitor en la puerta
    b += aitor(92, 484, .78)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .5, [(705,312,180,180,1),(100,380,110,160,1),(165,130,110,110,.7),(405,130,110,110,.7),(645,130,110,110,.7),(270,300,190,200,1),(400,300,190,200,1),(400,420,340,120,.7)], [(704,312,150,'fire',.45,0),(270,156,170,'warm',.45,24),(400,156,170,'warm',.45,24)], humo=.2, tono=.1)
    return wrap(b)
SVG['conservera'] = conservera()

# las cajas de latas (puzle): tablero 6x5, casillas de 66
CAJAS = [(2, 0, 2, False), (4, 4, 2, False), (5, 1, 2, False), (0, 5, 2, True), (1, 0, 3, False), (1, 3, 2, True), (0, 2, 2, False), (4, 0, 2, True), (4, 2, 2, False), (2, 2, 2, True), (2, 5, 2, True), (3, 0, 2, False)]
def cajas():
    b = '<rect width="800" height="500" fill="#21211e"/>'
    b += ''.join(f'<path d="M0 {y}H800" stroke="#171715" stroke-width="1.5"/>' for y in range(0,500,90))+''.join(f'<path d="M{x} 0V500" stroke="#171715" stroke-width="1.5"/>' for x in range(0,800,120))+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.5}" fill="#0e0e0c" opacity=".7"/>' for x,y,r in [(90,420,40),(720,450,30),(140,90,26),(150,300,18)])
    b += '<path d="M0 0 L150 0 L440 500 L210 500Z" fill="#e8e0c8" opacity=".05"/>'
    # la máquina, al fondo a la derecha
    b += '<rect x="600" y="120" width="190" height="200" fill="#3a3e42"/><circle cx="690" cy="200" r="50" fill="#2a2c30" stroke="#5a5e62" stroke-width="6"/><path d="M640 270h100" stroke="#5a5e62" stroke-width="8"/>'
    b += '<text x="695" y="110" text-anchor="middle" font-size="10" fill="#c9a24a" font-family="Georgia" letter-spacing="2">LA MÁQUINA</text>'
    # suelo del tablero y salida
    b += '<rect x="196" y="48" width="404" height="404" fill="#24241f" stroke="#5a4a36" stroke-width="4"/>'
    for r in range(6):
        for c in range(6): b += f'<rect x="{200+c*66}" y="{52+r*66}" width="64" height="64" fill="#2c2c27"/>'
    b += '<path d="M600 184v66" stroke="#2c2c27" stroke-width="8"/><path d="M604 217h-14l8-8M590 217l8 8" stroke="#c9a24a" stroke-width="2" fill="none"/>'
    for i, (r, c, l, v) in enumerate(CAJAS):
        w, h = (64, l*66-2) if v else (l*66-2, 64)
        if i == 0:
            g = f'<rect width="{w}" height="{h}" rx="6" fill="#8a2a20" stroke="#4a1410" stroke-width="3"/><circle cx="20" cy="{h-6}" r="7" fill="#1a1a1a"/><circle cx="{w-20}" cy="{h-6}" r="7" fill="#1a1a1a"/><text x="{w/2}" y="{h/2+4}" text-anchor="middle" font-size="11" fill="#f0e0c0" font-family="Georgia">CARRETILLA</text>'
        else:
            g = f'<rect x="4" y="5" width="{w}" height="{h}" fill="#000" opacity=".4"/><rect width="{w}" height="{h}" fill="#8a6a3e" stroke="#4a3418" stroke-width="3"/>'
            g += ''.join(f'<path d="M3 {yy}H{w-3}" stroke="#6e522c" stroke-width="1.4"/>' for yy in range(16, int(h), 16)) if not v else ''.join(f'<path d="M{xx} 3V{h-3}" stroke="#6e522c" stroke-width="1.4"/>' for xx in range(16, int(w), 16))
            g += f'<path d="M4 4L{w-4} {h-4}M{w-4} 4L4 {h-4}" stroke="#5a3e1e" stroke-width="3"/>' + ''.join(f'<circle cx="{cx}" cy="{cy}" r="1.6" fill="#2a2218"/>' for cx in (6, w-6) for cy in (6, h-6))
            g += f'<path d="M0 0H{w}V5H0Z" fill="#b89a6a" opacity=".35"/>'
            g += f'<rect x="{w/2-26}" y="{h/2-9}" width="52" height="18" fill="#c9b48e"/><text x="{w/2}" y="{h/2+4}" text-anchor="middle" font-size="7" fill="#2a1c0c" font-family="Georgia">ARRIETA</text>'
        b += f'<g class="caja" data-i="{i}" style="transform:translate({200+c*66}px,{52+r*66}px)">{g}</g>'
    b += '<rect width="800" height="500" fill="url(#vig)" opacity=".7"/>'
    b = conluz(b, .45, [(400,250,330,290,1),(690,200,120,120,.7)], [(330,-30,480,'warm',.32,0)], tono=.05)
    return wrap(b)
SVG['cajas'] = cajas()

def maquina():
    b = '<rect width="800" height="500" fill="#262624"/>'
    b += '<rect x="160" y="60" width="480" height="330" fill="#3a3e42" stroke="#1a1c1e" stroke-width="6"/>'
    b += '<circle cx="330" cy="200" r="100" fill="#2a2c30" stroke="#5a5e62" stroke-width="10"/>'
    for k in range(12):
        import math
        a = k*30
        b += f'<path d="M{330+70*math.cos(math.radians(a)):.0f} {200+70*math.sin(math.radians(a)):.0f}L{330+100*math.cos(math.radians(a)):.0f} {200+100*math.sin(math.radians(a)):.0f}" stroke="#6a6e72" stroke-width="12"/>'
    b += '<circle cx="330" cy="200" r="20" fill="#5a5e62"/>'
    # donde iba la reja: agujeros de los tornillos, limpios
    b += '<rect x="214" y="84" width="232" height="232" fill="none" stroke="#4a4e52" stroke-width="2" stroke-dasharray="6 6"/>'
    for x, y in ((214, 84), (446, 84), (214, 316), (446, 316)): b += f'<circle cx="{x}" cy="{y}" r="6" fill="#141414"/><circle cx="{x}" cy="{y}" r="9" fill="none" stroke="#c9a24a" stroke-width="1.2" opacity=".6"/>'
    b += '<rect x="500" y="110" width="100" height="160" fill="#2e3236"/><circle cx="550" cy="150" r="16" fill="#8a2a20"/><text x="550" y="200" text-anchor="middle" font-size="9" fill="#c9c4b8" font-family="Georgia">PARADA</text>'
    b += '<path d="M90 0 L260 0 L560 500 L330 500Z" fill="#f0e6c8" opacity=".06"/><g><circle class="a-mota" style="animation-delay:-5.6s;animation-duration:10.7s" cx="513" cy="311" r="1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-7.6s;animation-duration:10.9s" cx="307" cy="372" r="1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-8.1s;animation-duration:7.6s" cx="420" cy="166" r="1.2" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-4.9s;animation-duration:9.9s" cx="186" cy="150" r="1.2" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-2.5s;animation-duration:11.6s" cx="379" cy="121" r="1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-1.2s;animation-duration:10.1s" cx="244" cy="107" r="1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-8.8s;animation-duration:7.0s" cx="290" cy="124" r="1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-2.6s;animation-duration:11.8s" cx="456" cy="360" r="1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-1.6s;animation-duration:11.8s" cx="280" cy="236" r="1.2" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-0.2s;animation-duration:9.1s" cx="254" cy="175" r="1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-3.0s;animation-duration:11.1s" cx="480" cy="41" r="1.5" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-6.1s;animation-duration:8.7s" cx="338" cy="221" r="1.2" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-4.3s;animation-duration:8.6s" cx="426" cy="281" r="1.5" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-1.6s;animation-duration:8.3s" cx="191" cy="223" r="1.2" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-0.2s;animation-duration:10.9s" cx="367" cy="232" r="1.5" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-7.6s;animation-duration:9.3s" cx="272" cy="359" r="1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-1.1s;animation-duration:8.2s" cx="416" cy="216" r="1.5" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-3.2s;animation-duration:9.6s" cx="416" cy="95" r="1.5" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-6.7s;animation-duration:11.0s" cx="331" cy="58" r="1.2" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-8.5s;animation-duration:7.5s" cx="354" cy="302" r="1.5" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-3.3s;animation-duration:7.7s" cx="321" cy="319" r="1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-2.8s;animation-duration:8.6s" cx="270" cy="80" r="1.5" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-1.3s;animation-duration:10.4s" cx="427" cy="122" r="1.5" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-0.4s;animation-duration:11.9s" cx="453" cy="247" r="1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-2.1s;animation-duration:10.0s" cx="308" cy="273" r="1.5" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-3.8s;animation-duration:7.3s" cx="506" cy="56" r="1.2" fill="#f0e6c8"/></g>'
    b += '<rect x="160" y="390" width="480" height="110" fill="#121210"/>'
    # la orden, debajo de la máquina (solo con la linterna)
    b += '<g class="ol"><rect x="450" y="430" width="70" height="40" fill="#e8dcc0" transform="rotate(-6 485 450)"/><path d="M458 440h50M458 448h40M458 456h46" stroke="#3a2a1a" stroke-width="1" transform="rotate(-6 485 450)"/></g>'
    b += '<rect x="160" y="390" width="480" height="110" fill="#000" class="ob" opacity=".6"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .45, [(330,200,270,250,1)], tono=.1)
    return wrap(b)
SVG['maquina'] = maquina()

def oficina(gente=False):
    b = '<rect width="800" height="500" fill="#1e160e"/>'
    b += '<rect width="800" height="320" fill="url(#plkC)"/>'
    b += '<rect x="560" y="60" width="180" height="150" fill="#8a9a9a" opacity=".5"/><path d="M650 60v150M560 135h180" stroke="#3a2e22" stroke-width="6"/>'
    # estante con frascos de matarratas
    b += '<rect x="60" y="80" width="200" height="8" fill="#2a1e14"/>'
    for k in range(5): b += f'<rect x="{74+k*36}" y="44" width="22" height="36" rx="3" fill="#3a5a3a"/><rect x="{76+k*36}" y="56" width="18" height="12" fill="#e8dcc0"/><path d="M{80+k*36} 60h10M{80+k*36} 64h8" stroke="#8a1a1a" stroke-width="1"/>'
    b += '<text x="160" y="104" text-anchor="middle" font-size="8" fill="#e8dcc0" font-family="Georgia">VENENO · MATARRATAS</text>'
    b += '<rect y="0" width="800" height="18" fill="#120a05"/><rect x="680" y="230" width="90" height="250" fill="#24180e"/>' + ''.join(f'<rect x="690" y="{y}" width="70" height="48" fill="#2e2012" stroke="#140c06" stroke-width="2"/><rect x="716" y="{y+20}" width="18" height="5" fill="#8a6a3a"/>' for y in (240, 296, 352, 408))
    # el calendario de mareas
    b += '<g transform="rotate(2 345 110)"><rect x="290" y="56" width="110" height="110" fill="#e2d6b4"/><text x="345" y="70" text-anchor="middle" font-family="Georgia" font-size="8" fill="#3a2a14">MAREAS · DICIEMBRE</text>'
    for k in range(1, 22):
        x = 298 + ((k-1) % 7)*14; y = 84 + ((k-1)//7)*16
        b += f'<text x="{x}" y="{y}" font-family="Georgia" font-size="7" fill="#3a2a14">{k}</text>'
    b += '<circle cx="370" cy="81" r="6" fill="none" stroke="#a01a14" stroke-width="1.2"/><text x="300" y="150" font-family="Georgia" font-size="6" fill="#a01a14">○ zarpa la Esperanza</text></g>'
    # el retrato: Leonor joven con un bebé
    b += '<g transform="rotate(-2 480 110)"><rect x="440" y="60" width="80" height="100" fill="#3a2614"/><rect x="448" y="68" width="64" height="76" fill="#b8ac94"/><circle cx="472" cy="92" r="10" fill="#6a5a48"/><path d="M460 104 q12 -6 24 0 v40 h-24z" fill="#4a3c30"/><ellipse cx="488" cy="114" rx="10" ry="7" fill="#e8e0d0"/><circle cx="494" cy="110" r="5" fill="#d8c8b0"/><rect x="448" y="146" width="64" height="10" fill="#2a1a0c"/><text x="480" y="154" text-anchor="middle" font-family="Georgia" font-size="6" fill="#c8b890">30-XI-1907</text></g>'
    # la estantería con las latas de muestra
    b += '<rect x="40" y="130" width="200" height="200" fill="#24180e"/>' + ''.join(f'<rect x="40" y="{y}" width="200" height="6" fill="#4a3018"/>' for y in (190, 256, 322))
    for i in range(12):
        x = 58 + (i % 4)*48; y = 152 + (i//4)*66
        b += f'<g class="lata16" data-i="{i}"><rect x="{x}" y="{y}" width="30" height="38" rx="2" fill="#8a9298"/><rect x="{x}" y="{y+10}" width="30" height="18" fill="#a02a20"/><text x="{x+15}" y="{y+22}" text-anchor="middle" font-family="Georgia" font-size="5" fill="#e8dcc0">BONITO</text><ellipse cx="{x+15}" cy="{y}" rx="15" ry="3" fill="#b8c0c4"/></g>'
    b += '<text x="140" y="346" text-anchor="middle" font-family="Georgia" font-size="8" fill="#c8b890">MUESTRAS · BONITO DEL NORTE</text>'
    # mesa (a la altura de la cintura) con el registro y el libro de envíos
    b += '<rect x="320" y="372" width="300" height="14" fill="#6a4a2a"/><rect x="330" y="386" width="12" height="96" fill="#4a3018"/><rect x="598" y="386" width="12" height="96" fill="#4a3018"/>'
    b += '<g transform="translate(395 368) scale(.55) translate(-395 -368)"><g transform="rotate(-3 400 358)"><rect x="340" y="344" width="110" height="28" fill="#e8dcc0"/><path d="M395 344v28" stroke="#a89a7a"/>'
    for k in range(3): b += f'<path d="M346 {351+k*7}h44M402 {351+k*7}h{42-k*8}" stroke="#4a3a2a" stroke-width=".8"/>'
    b += '<text x="395" y="340" text-anchor="middle" font-size="6" fill="#e8dcc0" font-family="Georgia">REGISTRO</text></g></g>'
    b += '<g transform="translate(520 370) scale(.55) translate(-520 -370)"><g transform="rotate(4 520 356)"><rect x="470" y="340" width="100" height="32" fill="#1e2a3a"/><rect x="473" y="343" width="94" height="26" fill="#e8dcc0"/>'
    for k in range(4): b += f'<text x="477" y="{350+k*6}" font-size="5" fill="#2a1d10" font-family="Georgia,\'Noto Serif\',serif">{["12-XI ✶◆✶ 40","19-XI ◆◆✶ 38","26-XI ✶✶◆ 44","30-XI ◆✶◆ —"][k]}</text>'
    b += '</g></g>'
    b += '<path d="M600 372v-26h4v26M588 346h28l-6-10h-16z" fill="#2a2a2a"/><circle cx="602" cy="346" r="60" fill="url(#warm)" opacity=".6"/>'
    b += '<rect y="482" width="800" height="18" fill="#22180e"/>'
    if gente:
        b += f'<g transform="translate(1400 0) scale(-1 1)">{aitor_quieto(700, 494, .62)}</g>'
        b += fig(CAND_PSM, 270, 488, 1.3/1.6, who='Candela')
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .6, [(602,350,250,210,1),(650,135,110,90,.5),(140,230,190,170,.7),(420,110,180,90,.6)], [(602,344,190,'warm',.45,0)], tono=.12)
    return wrap(b)
SVG['oficina'] = oficina()

# ======================= DÍA 8 =======================
LOLA = """<g>
 <ellipse cx="0" cy="0" rx="30" ry="6" fill="#000" opacity=".45"/>
 <path d="M-8 0l-4-60h10zM8 0l4-60h-10z" fill="url(#skin)"/>
 <path d="M-26 -50q0-60 12-96h28q12 36 12 96q-26 10-52 0z" fill="#6a1424"/>
 <g fill="#e8c060" opacity=".55">""" + ''.join(f'<circle cx="{x}" cy="{y}" r="1.4"/>' for x in range(-20, 22, 7) for y in range(-140, -56, 9)) + """</g>
 <path d="M-14 -146q14 8 28 0l-2 -10h-24z" fill="#5a1020"/>
 <path d="M-30 -150q30 22 60 0q4 10-4 16q-26 14-52 0q-8-6-4-16z" fill="#f0e8e0" opacity=".9"/>
 <path d="M-16 -150q-14 30 -8 60M16 -150q14 30 8 60" stroke="url(#skin)" stroke-width="8" fill="none" stroke-linecap="round"/>
 <rect x="-4" y="-166" width="8" height="12" fill="#e0b494"/>
 <ellipse cx="0" cy="-180" rx="13" ry="15" fill="url(#skin)"/>
 <path d="M-17 -182q-4-22 17-22q21 0 17 22q-2 12-6 16q2-18-11-22q-13 4-11 22q-4-4-6-16z" fill="#1a0e0a"/>
 <circle cx="-14" cy="-170" r="5" fill="#1a0e0a"/><circle cx="14" cy="-170" r="5" fill="#1a0e0a"/>
 <path d="M8 -200q14-12 20 4q-10-2-16 6z" fill="#d84a6a"/>
 <circle cx="-5" cy="-181" r="1.6" fill="#1a1010"/><circle cx="5" cy="-181" r="1.6" fill="#1a1010"/><path d="M-8 -186l5 1M8 -186l-5 1" stroke="#1a1010" stroke-width="1.2"/>
 <path d="M-4 -172q4 3 8 0" stroke="#b02030" stroke-width="2.4" fill="none" stroke-linecap="round"/><circle cx="-8" cy="-176" r="2.5" fill="#e0707a" opacity=".5"/><circle cx="8" cy="-176" r="2.5" fill="#e0707a" opacity=".5"/>
</g>"""
LOLA = PJ.NF(PJ.lola)
PORTERO = """<g>
 <ellipse cx="0" cy="0" rx="38" ry="7" fill="#000" opacity=".45"/>
 <rect x="-22" y="-80" width="18" height="80" fill="#1a1a1a"/><rect x="4" y="-80" width="18" height="80" fill="#1a1a1a"/>
 <path d="M-40 -80q-4-70 40-90q44 20 40 90z" fill="#2a2a30"/>
 <path d="M-40 -150q-14 40 -6 76M40 -150q14 40 6 76" stroke="#2a2a30" stroke-width="18" fill="none" stroke-linecap="round"/><circle cx="-46" cy="-72" r="9" fill="url(#skin)"/><circle cx="46" cy="-72" r="9" fill="url(#skin)"/>
 <rect x="-8" y="-180" width="16" height="12" fill="#c9a084"/>
 <ellipse cx="0" cy="-194" rx="17" ry="18" fill="url(#skin)"/>
 <path d="M-18 -196q0-20 18-20q18 0 18 20q-4-8-18-8t-18 8z" fill="#1a1a1a"/>
 <circle cx="-6" cy="-194" r="1.8" fill="#1a1010"/><circle cx="6" cy="-194" r="1.8" fill="#1a1010"/><path d="M-11 -200l8 2M11 -200l-8 2" stroke="#1a1010" stroke-width="2.2"/>
 <path d="M-8 -182h16" stroke="#6a3f2f" stroke-width="1.8"/><path d="M-14 -186q14 10 28 0" stroke="#2a1a14" stroke-width="3" fill="none"/>
</g>"""
PORTERO = PJ.NF(PJ.portero)
SVG['periodico8'] = diario('Jueves, 8 de diciembre de 1927', 'INMACULADA: PROCESIÓN SIN HUELGUISTAS Y CON MUCHO FRÍO',
  'Altamar sale a la calle', G_CRUZ,
  ['La procesión de la Inmaculada recorrió ayer','el muelle con más paraguas que velas. Los','estibadores no la siguieron: «La Virgen','no carga cajas, pero nosotros tampoco»,','dijo uno, entre risas.'],
  'El puerto, en un puño', G_LATAS,
  ['El capitán del puerto, Don Fermín Olaso, pide','que se cierre «de una vez» el caso Arrieta:','«Aquí se cayó un hombre, y punto. Lo demás','son ganas de hablar». Ni el comisario Ibarra','le lleva la contraria.'],
  [('CAFÉ ROYAL', ['Calle del Farol. Esta noche y todas las noches,','LOLA canta para usted. Entrada discreta.']),
   ('SASTRERÍA LARRAÑAGA', ['Lutos en veinticuatro horas. Se arreglan gabardinas.'])],
  'ECOS DEL BARRIO',
  ['Un comisario de esta ciudad, cuyo nombre no','diremos, frecuenta últimamente la calle del Farol.','Doña Puri asegura que «por razones de servicio».','Nadie se lo cree, ni ella.'],
  'Frío seco. Luna menguante. Pleamar a las 6:10.')

def calleFarol():
    b = '<defs><radialGradient id="rojo"><stop offset="0" stop-color="#ff3a2a" stop-opacity=".42"/><stop offset=".5" stop-color="#ff3a2a" stop-opacity=".12"/><stop offset="1" stop-color="#ff3a2a" stop-opacity="0"/></radialGradient></defs>'
    b += '<rect width="800" height="500" fill="#0c0a10"/>'
    for x, w, h in ((0, 220, 380), (220, 190, 420), (410, 200, 400), (610, 190, 370)):
        b += f'<rect x="{x}" y="{500-h-80}" width="{w}" height="{h}" fill="#1a1418"/>'
        for k in range(2): b += f'<rect x="{x+30+k*90}" y="{500-h-40}" width="44" height="60" fill="#3a1418" opacity=".8"/><rect x="{x+34+k*90}" y="{500-h-36}" width="36" height="52" fill="#a83a2a" opacity=".35"/>'
    # farolas rojas
    for x in (190, 560):
        b += f'<rect x="{x-3}" y="230" width="6" height="190" fill="#111"/><path d="M{x-12} 222h24l-4 20h-16z" fill="#1e0e0e"/><rect x="{x-7}" y="226" width="14" height="14" fill="#ff5a4a"/>'
        b += f'<g class="a-brillo"><circle cx="{x}" cy="236" r="150" fill="url(#rojo)"/></g>'
    # puerta del Café Royal
    b += '<rect x="300" y="250" width="110" height="170" fill="#ffd28a" opacity=".85"/><rect x="306" y="256" width="98" height="164" fill="#e8a85a" opacity=".5"/>'
    b += '<path d="M290 236h130v14h-130z" fill="#2a0e14"/><text x="355" y="247" text-anchor="middle" font-size="10" fill="#ffd28a" font-family="Georgia" letter-spacing="3">CAFÉ ROYAL</text>'
    b += '<path d="M410 420L520 500H300L300 420z" fill="#ffd28a" opacity=".12"/>'
    # señoritas en el portal (siluetas, fumando)
    for x, f in ((470, False), (520, True)):
        b += f'<g transform="translate({x} 420) scale({-1 if f else 1} 1)"><path d="M-12 0q-2-60 12-96q14 36 12 96z" fill="#2a0e1a"/><circle cx="0" cy="-104" r="9" fill="#1a0e10"/><path d="M6 -98l12-4" stroke="#e8e2d4" stroke-width="1.6"/><circle class="a-brasa" cx="18" cy="-102" r="1.4" fill="#ff8a3a"/></g>'
    b += '<rect y="420" width="800" height="80" fill="#0c0a0e"/><rect y="424" width="800" height="76" fill="url(#cob)" opacity=".3"/><rect x="110" y="424" width="20" height="76" fill="#ff3a2a" opacity=".16" filter="url(#b5)"/><rect x="550" y="424" width="20" height="76" fill="#ff3a2a" opacity=".16" filter="url(#b5)"/><ellipse cx="120" cy="450" rx="60" ry="5" fill="#ff3a2a" opacity=".15"/><ellipse cx="560" cy="452" rx="60" ry="5" fill="#ff3a2a" opacity=".15"/>'
    b += fig(PORTERO, 270, 440, 1.0, who='El portero')
    b += aitor(80, 480, .7)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .45, [(190,236,170,230,1),(80,350,90,150,.8),(495,360,90,120,1),(560,236,170,230,1),(355,330,150,170,1)], lluvia=True, tono=.08)
    return wrap(b)
SVG['calleFarol'] = calleFarol()

def camerino():
    b = '<rect width="800" height="500" fill="#2a1418"/>'
    b += '<rect width="800" height="330" fill="#2a1218"/>'
    for x in range(0, 800, 40): b += f'<path d="M{x} 0V330" stroke="#42202a" stroke-width="14"/>'
    # biombo con vestidos
    b += '<path d="M600 90l60-10v300l-60 10zM660 80l60 10v300l-60-10zM720 90l60-10v300l-60 10z" fill="#4a2a2a" stroke="#2a1416" stroke-width="3"/>'
    b += '<path d="M640 100q20 40 0 160h40q-20-120 0-160z" fill="#b8a040" opacity=".8"/><path d="M730 110q-30 60 10 170" stroke="#f0e8e0" stroke-width="14" fill="none" opacity=".7"/>'
    # espejo con bombillas
    b += '<rect x="250" y="40" width="240" height="190" rx="10" fill="#1a1012" stroke="#c9a24a" stroke-width="6"/><rect x="262" y="52" width="216" height="166" fill="#5a4a52" opacity=".6"/><path d="M280 60l60 150" stroke="#fff" stroke-width="10" opacity=".08"/>'
    for k in range(7): b += f'<circle cx="{262+k*36}" cy="34" r="7" fill="#ffe6a8"' + (f' class="a-parpadeo" style="animation-delay:-{k*.7}s"' if k in (1,4,6) else '') + '/>'
    for k in range(5): b += f'<circle cx="244" cy="{62+k*38}" r="7" fill="#ffe6a8"/><circle cx="496" cy="{62+k*38}" r="7" fill="#ffe6a8"/>'
    b += '<g class="a-brillo"><circle cx="370" cy="140" r="200" fill="url(#warm)" opacity=".55"/></g>'
    # la foto metida en el marco del espejo
    b += '<g transform="rotate(8 455 75)"><rect x="432" y="52" width="46" height="56" fill="#e8dcc0"/><rect x="436" y="56" width="38" height="38" fill="#8a7a6a"/><circle cx="450" cy="70" r="6" fill="#4a3a2a"/><path d="M442 94q8-18 16 0z" fill="#3a2a1a"/><circle cx="462" cy="80" r="4" fill="#4a3a2a"/><path d="M457 94q5-10 10 0z" fill="#5a4a3a"/></g>'
    # el dibujo de la niña
    b += '<g transform="rotate(-4 130 110)"><rect x="80" y="60" width="104" height="96" fill="#f4efe2"/><circle cx="104" cy="82" r="10" fill="#e8c040"/><path d="M120 140v-26l20-16 20 16v26z" fill="none" stroke="#c03030" stroke-width="3"/><path d="M96 150v-18M96 136l-6 6M96 136l6 6M168 150v-24M168 132l-7 7M168 132l7 7M132 150v-12" stroke="#3050a0" stroke-width="2.4"/><circle cx="96" cy="128" r="5" fill="none" stroke="#3050a0" stroke-width="2"/><circle cx="168" cy="122" r="5" fill="none" stroke="#3050a0" stroke-width="2"/><circle cx="132" cy="134" r="4" fill="none" stroke="#3050a0" stroke-width="2"/><circle cx="120" cy="64" r="3" fill="#8a1a1a"/></g>'
    # tocador
    b += '<rect x="220" y="260" width="300" height="20" fill="#5a3020"/><rect x="230" y="280" width="16" height="150" fill="#3a1e14"/><rect x="494" y="280" width="16" height="150" fill="#3a1e14"/>'
    for k, c in enumerate(('#c9a24a', '#d84a6a', '#8ab0c0', '#e8dcc0')): b += f'<rect x="{260+k*28}" y="{240+(k%2)*4}" width="14" height="{20-(k%2)*4}" rx="3" fill="{c}"/>'
    b += '<ellipse cx="420" cy="256" rx="24" ry="6" fill="#e8dcc0"/><circle cx="420" cy="250" r="9" fill="#f4e8d8"/>'
    # papelera debajo del tocador
    b += '<path d="M440 400l8 70h48l8-70z" fill="#2a1812"/><ellipse cx="472" cy="400" rx="32" ry="7" fill="#1a0e0a"/>'
    b += '<g class="ol"><path d="M452 396l10-8 6 6-8 6zM470 392l12-4 2 8-10 2zM486 398l8-6 4 6-8 4z" fill="#e8dcc0"/></g>'
    b += '<rect x="420" y="380" width="110" height="100" fill="#000" class="ob" opacity=".55"/>'
    b += '<rect y="430" width="800" height="70" fill="#1e0e10"/>'
    b += fig(LOLA, 190, 480, 1.45, who='Lola')
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .55, [(370,160,270,240,1),(190,330,120,200,1)], [(370,140,200,'warm',.35,0)], tono=.1)
    return wrap(b)
SVG['camerino'] = camerino()
def camerino15():
    # Lola, de espaldas, empolvándose ante el espejo; cuando se vuelve, de cara (la de siempre)
    c = camerino()
    frente = fig(LOLA, 190, 480, 1.45, who='Lola')
    assert frente in c
    perfil = fig(PJ.NF(PJ.lola_espalda), 330, 480, 1.45, who='Lola')
    return c.replace(frente, f'<g class="lolaM" data-m="espejo">{perfil}</g><g class="lolaM" data-m="cara" style="display:none">{frente}</g>')
SVG['camerino15'] = camerino15()

# la carta rota: 8 trozos (4x2) de 90x100; el texto completo va en <defs>
CARTA_TXT = ['Lola:', 'Esta noche se acaba todo. Ya no puedo', 'seguir con esta mentira. Te espero en el', 'faro a la una, para despedirme como Dios', 'manda. Lo de la niña está arreglado: pase', 'lo que pase, no os faltará de nada.', 'J. · 30 de noviembre']
# 15 trozos de la carta (5x3, de 72x66) + 4 trozos de otro papel (la cuenta del café) que no encajan
TROZOS0 = [(10, 10, 1), (600, 10, 2), (240, 290, 3), (90, 22, 0), (700, 120, 1), (520, 335, 2), (10, 104, 3), (430, 296, 1),
           (690, 30, 3), (140, 330, 2), (620, 200, 0), (100, 112, 2), (330, 330, 1), (40, 300, 3), (610, 110, 2),
           (20, 196, 0), (706, 214, 2), (620, 300, 1), (240, 400, 3)]
def carta():
    b = '<rect width="800" height="500" fill="#24141a"/>'
    for x in range(0, 800, 40): b += f'<path d="M{x} 0V500" stroke="#2c1820" stroke-width="10"/>'
    b += '<rect x="196" y="30" width="408" height="238" rx="6" fill="#3a1420"/><rect x="204" y="38" width="392" height="222" fill="none" stroke="#b8963e" stroke-width="1" opacity=".4"/>'
    b += '<g transform="translate(760 470)"><ellipse rx="60" ry="40" fill="#120a0e"/><ellipse rx="50" ry="32" fill="#5a4a52" opacity=".5"/><path d="M-40 -14 q30 -20 70 -8" stroke="#fff" stroke-width="4" opacity=".12" fill="none"/></g>'
    b += '<g transform="translate(40 474)"><rect x="-11" y="-34" width="22" height="34" rx="5" fill="#8ab0c0" opacity=".55"/><rect x="-7" y="-30" width="4" height="26" fill="#fff" opacity=".25"/><rect x="-4" y="-44" width="8" height="10" fill="#c9a24a"/></g><g transform="translate(90 486) rotate(-20)"><rect x="-4" y="-20" width="8" height="20" fill="#c9a24a"/><rect x="-3.5" y="-28" width="7" height="9" rx="3" fill="#a01828"/></g>'
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="6" ry="3.4" fill="#8a2030" opacity=".6" transform="rotate({r} {x} {y})"/>' for x,y,r in [(170,476,20),(190,486,-30),(560,28,40),(590,20,-10),(764,250,60),(150,250,-40)])
    t = '<g id="cartaTxt"><rect width="360" height="198" fill="#efe6d0"/>' + ''.join(f'<path d="M8 {32+k*25}H352" stroke="#c8bca0" stroke-width=".7"/>' for k in range(7)) + '<rect x="6" y="6" width="348" height="186" fill="none" stroke="#a8987a" stroke-width="1"/>'
    for k, l in enumerate(CARTA_TXT):
        fit = '' if k in (0, 6) else ' textLength="334" lengthAdjust="spacingAndGlyphs"'
        t += f'<text x="{14 if k < 6 else 190}" y="{28+k*25}" font-size="{15 if k in (0, 6) else 14}" fill="#1e2a4a" font-family="Georgia" font-style="italic"{fit}>{l}</text>'
    t += '</g>'
    c = '<g id="cuentaTxt"><rect width="288" height="132" fill="#f0e2da"/>'
    for k, l in enumerate(['Café Royal · cuenta n.º 212', '2 copas de anís ........ 1,50', '1 botella de champán .. 12,00', 'Reservado nº 3 · Total 13,50 pts']):
        c += f'<text x="10" y="{26+k*28}" font-size="13" fill="#5a5a5a" font-family="Georgia" textLength="266" lengthAdjust="spacingAndGlyphs">{l}</text>'
    c += '</g>'
    b += f'<defs>{t}{c}<clipPath id="ctz"><rect width="72" height="66"/></clipPath></defs>'
    b += '<rect x="216" y="46" width="368" height="206" fill="none" stroke="#c9a24a" stroke-width="2" stroke-dasharray="8 6" opacity=".6"/>'
    for i, (x, y, r) in enumerate(TROZOS0):
        if i < 15: src, cx, cy, edge = '#cartaTxt', (i % 5)*72, (i//5)*66, '#b8a88a'
        else: src, cx, cy, edge = '#cuentaTxt', ((i-15) % 4)*72, (i % 2)*66, '#c0a8a0'
        b += f'<g class="trozo" data-i="{i}" style="transform:translate({x}px,{y}px) rotate({r*90}deg);transform-origin:36px 33px"><g clip-path="url(#ctz)"><use href="{src}" x="{-cx}" y="{-cy}"/></g><rect width="72" height="66" fill="none" stroke="{edge}" stroke-width="1.5"/></g>'
    b += '<rect width="800" height="500" fill="url(#vig)" opacity=".6"/>'
    b = conluz(b, .3, [(400,250,480,340,1)], [(400,-30,540,'warm',.3,0)], tono=.03)
    return wrap(b)
SVG['carta'] = carta()

# ======================= DÍA 9: EL CASINO =======================
import math as _mt
G_RULETA = f'<ellipse cx="125" cy="62" rx="80" ry="30" fill="{ink}"/><ellipse cx="125" cy="58" rx="64" ry="22" fill="#d3c7a8"/>' + ''.join(f'<path d="M125 58 L{125+60*_mt.cos(_mt.radians(a)):.0f} {58+20*_mt.sin(_mt.radians(a)):.0f}" stroke="{ink}" stroke-width="{3 if i%2 else 1}"/>' for i,a in enumerate(range(0,360,30))) + f'<ellipse cx="125" cy="58" rx="12" ry="5" fill="{ink}"/><path d="M40 100 h170" stroke="{ink}" stroke-width="2"/>'
G_COCHE = f'<path d="M40 80 h150 v-24 l-24 -20 h-70 l-20 20 h-36z" fill="{ink}"/><circle cx="70" cy="84" r="12" fill="{ink}"/><circle cx="168" cy="84" r="12" fill="{ink}"/><circle cx="70" cy="84" r="5" fill="#d3c7a8"/><circle cx="168" cy="84" r="5" fill="#d3c7a8"/><rect x="104" y="42" width="40" height="16" fill="#d3c7a8"/>'
SVG['periodico9'] = diario('Viernes, 9 de diciembre de 1927', 'EL CASINO DE ALTAMAR, LLENO PESE A LA HUELGA Y AL LUTO',
  'Ruleta hasta el amanecer', G_RULETA,
  ['Mientras el muelle sigue parado, el Casino','no cierra ni un día. «Aquí se juega lo que','se tiene y lo que no», bromea un crupier.','El director asegura que el joven Íñigo','Arrieta «es un cliente como otro cualquiera».'],
  'Un coche negro, de madrugada', G_COCHE,
  ['Un vecino de la cuesta del palacete jura','que la noche del 30 oyó un coche bajar','hacia el puerto pasada la una. «Iba sin','faros», dice. En Altamar, pocos coches','hay: el del médico y el de los Arrieta.'],
  [('CASINO DE ALTAMAR', ['Ruleta, bacará y orquesta. Salón reservado.','Se admiten señoras acompañadas.']),
   ('CABALLERIZAS IRIONDO', ['Coches de alquiler y carruajes. Mozo de confianza.'])],
  'ECOS DEL BARRIO',
  ['El sereno y la señorita argentina fueron vistos','anoche saliendo de la calle del Farol. Doña Puri','ha tenido que sentarse. Dice que en sus tiempos','eso no pasaba. En sus tiempos, sí pasaba.'],
  'Lluvia por la tarde. Mar de fondo. Pleamar a las 6:50.')

def casino():
    b = '<radialGradient id="felt" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#2e5a3a"/><stop offset="1" stop-color="#14301e"/></radialGradient>'
    b += '<rect width="800" height="500" fill="#1e0a0c"/>'
    b += ''.join(f'<rect x="{x}" y="0" width="16" height="320" fill="#140608" opacity=".7"/><path d="M{x+30} 30 q6 10 0 20 q-6 10 0 20" stroke="#4a1a1c" stroke-width="1.6" fill="none" opacity=".6"/>' for x in range(0,800,46))
    b += '<rect y="300" width="800" height="40" fill="#1a0e08"/><path d="M0 300H800" stroke="#5a3a1a" stroke-width="3"/><rect y="340" width="800" height="160" fill="#140c0a"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#0c0605" stroke-width="2"/>' for y in range(356,500,22))
    b += '<path d="M60 500 L120 380 L700 380 L760 500Z" fill="#2a0c10" opacity=".7"/>'
    for x, w in ((30, 110), (640, 140)):
        b += f'<rect x="{x}" y="60" width="{w}" height="180" fill="#2a3438"/><rect x="{x}" y="60" width="{w}" height="180" fill="none" stroke="#b8963e" stroke-width="7"/><path d="M{x+10} 70 L{x+50} 230 M{x+30} 70 L{x+64} 190" stroke="#fff" stroke-width="8" opacity=".06"/>'
    # en el espejo de la derecha apenas se adivina el mostrador de la caja con el libro abierto
    b += '<g transform="translate(686 196) scale(-1 1)" opacity=".45"><rect x="-34" y="-6" width="68" height="30" fill="#1a1210"/><path d="M-30 -6 v-12 M30 -6 v-12" stroke="#6a5a2a" stroke-width="1.4"/><rect x="-11" y="-2" width="22" height="14" fill="#cfc4a8" opacity=".55" transform="rotate(-6)"/><g stroke="#3a2a1a" stroke-width=".5" opacity=".7"><path d="M-8 2h16M-8 5h12M-8 8h14" transform="rotate(-6)"/></g></g>'
    # ventanilla de la caja
    b += '<rect x="330" y="100" width="170" height="140" fill="#24140c"/><rect x="348" y="120" width="134" height="80" fill="#3a2414"/>'
    # el cajero, detrás de la rejilla: visera verde y manguitos
    b += '<path d="M386 200 Q388 172 415 168 Q442 172 444 200Z" fill="#1a1a1e"/><path d="M408 172 L415 186 L422 172Z" fill="#d8d4cc"/><rect x="410" y="158" width="10" height="10" fill="#b38d77"/><circle cx="415" cy="150" r="11" fill="#c8a089"/><path d="M415 139 A11 11 0 0 1 415 161Z" fill="#000" opacity=".35"/><circle cx="411" cy="151" r="1.2" fill="#111"/><circle cx="419" cy="151" r="1.2" fill="#111"/><path d="M411 156h8" stroke="#3a2a1a" stroke-width="1.4"/><path d="M402 146 Q415 136 428 146 L430 150 Q415 144 400 150Z" fill="#2a6a3a" opacity=".9"/><path d="M404 140 Q415 134 426 140" stroke="#111" stroke-width="3" fill="none"/>'
    b += ''.join(f'<path d="M{x} 120V200" stroke="#b8963e" stroke-width="2"/>' for x in range(356,482,13)) + '<text x="415" y="114" text-anchor="middle" font-size="10" fill="#b8963e" font-family="Georgia" letter-spacing="3">CAJA</text><rect x="326" y="236" width="178" height="8" fill="#3a2414"/>'
    b += '<path d="M398 236 L415 226 L432 236Z" fill="#1e2a3a"/><path d="M400 235 L415 227 L415 233Z" fill="#d8ccb0"/><path d="M430 235 L415 227 L415 233Z" fill="#cfc4a8"/>'
    # mesa de cartas, con dos jugadores sentados de perfil, uno frente al otro
    b += fig(PJ.sentado('#20222a',True,False,True)(1), 80, 470, .95, who='Un jugador')
    b += fig(PJ.sentado('#2e2018',True,True,True)(-1), 260, 470, .95, True, who='Un jugador')
    b += '<ellipse cx="170" cy="468" rx="40" ry="6" fill="#000" opacity=".6"/><path d="M160 404 V466 M150 466 h20" stroke="#2a160c" stroke-width="8"/>'
    b += '<ellipse cx="170" cy="406" rx="78" ry="15" fill="#3a2010"/><ellipse cx="170" cy="402" rx="76" ry="13" fill="url(#felt)"/>'
    b += '<g fill="#f2ead6"><rect x="150" y="396" width="9" height="6" transform="rotate(-10 154 399)"/><rect x="176" y="398" width="9" height="6" transform="rotate(12 180 401)"/></g>' + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="2" fill="{c}"/><ellipse cx="{x}" cy="{y-2}" rx="5" ry="2" fill="{c}"/>' for x, y, c in [(130,402,'#a3271c'),(204,404,'#e8e4dc'),(212,400,'#a3271c')])
    b += '<rect x="186" y="396" width="8" height="8" rx="2" fill="#c9a24a" opacity=".85"/>'
    # ruleta: un jugador de pie en cada extremo y el crupier de frente, detrás
    b += fig(PJ.depie('#202630',True)(1), 480, 474, .95, who='Un jugador')
    b += fig(PJ.crupier(1), 600, 446, .95, who='El crupier')
    b += '<path d="M510 470 V432 M690 470 V432" stroke="#1e1008" stroke-width="8"/><ellipse cx="600" cy="472" rx="110" ry="8" fill="#000" opacity=".55"/>'
    b += '<path d="M500 410 L700 410 L690 432 L510 432Z" fill="#3a2010"/><path d="M506 396 L694 396 L700 410 L500 410Z" fill="url(#felt)"/><path d="M506 396 L694 396" stroke="#6a4a22" stroke-width="5"/>'
    b += ''.join(f'<rect x="{x}" y="399" width="10" height="7" fill="none" stroke="#c8c0a0" stroke-width=".6" opacity=".55"/>' for x in range(540,640,12))
    b += '<g transform="translate(660 400)"><ellipse rx="26" ry="8" fill="#3a2010"/><g transform="scale(1 .3)"><g class="a-ruleta"><circle r="20" fill="#111"/>' + ''.join(f'<path d="M0 0 L{20*_mt.cos(_mt.radians(a)):.1f} {20*_mt.sin(_mt.radians(a)):.1f}" stroke="{"#8a1d14" if i%2 else "#000"}" stroke-width="3"/>' for i, a in enumerate(range(0,360,24))) + '</g><g class="a-bola"><circle cx="15" r="2.4" fill="#f0f0f0"/></g></g><ellipse rx="5" ry="1.8" fill="#b8963e"/></g>'
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="2" fill="{c}"/><ellipse cx="{x}" cy="{y-2}" rx="5" ry="2" fill="{c}"/>' for x, y, c in [(560,402,'#a3271c'),(586,404,'#2a4a8a'),(612,401,'#e8e4dc')])
    b += fig(PJ.depie('#2a2226',True,True)(-1), 740, 474, .95, True, who='Un jugador')
    # Candela y Aitor, recién llegados, entre las dos mesas
    b += candela(330, 494, 1/1.6)
    b += aitor(405, 500, .5)
    for x, y in ((170, 250), (600, 240)):
        b += f'<path d="M{x} 0V{y}" stroke="#000" stroke-width="2"/><path d="M{x-26} {y}H{x+26}L{x+40} {y+26}H{x-40}Z" fill="#14301e"/><path d="M{x-26} {y}H{x+26}L{x+28} {y+6}H{x-28}Z" fill="#3a6a48"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .66, [(170,380,200,170,1),(600,380,220,170,1),(365,420,110,150,.9),(415,170,120,100,.5),(170,262,60,40,1),(600,252,60,40,1)], [(170,274,230,'warm',.45,24),(600,264,230,'warm',.45,24)], humo=.22, tono=.08)
    return wrap(b)
SVG['casino'] = casino()

def espejo():
    b = '<rect width="800" height="500" fill="#1e0a0c"/>' + ''.join(f'<rect x="{x}" y="0" width="16" height="500" fill="#140608" opacity=".7"/>' for x in range(0,800,46))
    b += '<rect x="158" y="48" width="500" height="420" rx="10" fill="#000" opacity=".5"/><rect x="150" y="40" width="500" height="420" rx="10" fill="#2a3438"/><rect x="150" y="40" width="500" height="420" rx="10" fill="none" stroke="#b8963e" stroke-width="14"/><rect x="164" y="54" width="472" height="392" fill="none" stroke="#7a5a20" stroke-width="2"/>'
    # reflejo del mostrador y del libro abierto: todo al revés
    b += '<g transform="translate(400 250) scale(-1 1)">'
    b += '<rect x="-230" y="90" width="460" height="100" fill="#1a1210" opacity=".8"/>' + ''.join(f'<path d="M{x} -190 V90" stroke="#6a5a2a" stroke-width="3" opacity=".35"/>' for x in range(-220,240,40))
    b += '<g transform="rotate(-3)"><rect x="-190" y="-150" width="380" height="300" fill="#d8ccb0" opacity=".66"/><path d="M0 -150 V150" stroke="#a89a7a" stroke-width="2" opacity=".6"/>'
    lines = ['REGISTRO DE DEUDAS · NOVIEMBRE', 'I. Arrieta ...... 4.000 pts (2-XI)', 'I. Arrieta ...... 2.500 pts (16-XI)', 'I. Arrieta ...... 6.000 pts (29-XI)', 'J. Arrieta: «Paga mi hijo.', 'Es la última vez.»   — el director']
    b += ''.join(f'<text x="-172" y="{-108+k*44}" font-size="{15 if k==0 else 16}" fill="#2a1a0c" font-family="Georgia" font-style="{"normal" if k==0 else "italic"}" opacity=".85">{t}</text>' for k, t in enumerate(lines))
    b += '</g></g>'
    b += '<path d="M190 60 L300 440 M240 60 L330 330 M560 60 L620 260" stroke="#fff" stroke-width="16" opacity=".05"/>'
    b += '<circle class="a-mota" style="animation-delay:-1s;animation-duration:10s" cx="250" cy="120" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-4s;animation-duration:11s" cx="330" cy="260" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-7s;animation-duration:9.5s" cx="470" cy="180" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-2.5s;animation-duration:12s" cx="560" cy="330" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-5.5s;animation-duration:10.5s" cx="380" cy="400" r="1.1" fill="#f0e6c8"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .45, [(400,250,330,280,1)], [(400,-30,460,'warm',.3,0)], tono=.05)
    return wrap(b)
SVG['espejo'] = espejo()

# ======================= DÍA 10: LAS CABALLERIZAS =======================
G_ESQUELA = f'<rect x="60" y="8" width="130" height="90" fill="none" stroke="{ink}" stroke-width="3"/><path d="M125 22v24M113 32h24" stroke="{ink}" stroke-width="3"/><g fill="{ink}">' + ''.join(f'<rect x="78" y="{56+k*9}" width="{94-k*10}" height="3"/>' for k in range(4)) + '</g>'
G_CABALLO = f'<path d="M40 100 L60 60 Q70 30 100 24 Q130 20 160 34 L210 30 Q220 40 210 50 L180 56 Q170 70 180 100 M100 24 l-4 -14 10 10" fill="none" stroke="{ink}" stroke-width="6" stroke-linejoin="round"/>'
SVG['periodico10'] = diario('Sábado, 10 de diciembre de 1927', 'LA CONSERVERA ARRIETA PAGA LA ESQUELA DE SU DUEÑO',
  'Diez días sin Don Julián', G_ESQUELA,
  ['Los obreros de la conservera Arrieta han','pagado de su bolsillo una esquela por su','patrón. «Era duro, pero pagaba», dice una','encargada. La familia no ha querido','hacer declaraciones.'],
  'Se subasta un pura sangre', G_CABALLO,
  ['La familia Arrieta pone a la venta a «Beltza»,','yegua de carreras, en las Caballerizas','Iriondo. Precio de salida: 9.000 pesetas.','En el puerto se comenta que hacen falta','duros en el palacete. Y con urgencia.'],
  [('CABALLERIZAS IRIONDO', ['Subasta del pura sangre «Beltza». Sábado, mediodía.','Se aceptan pagarés de casas solventes.']),
   ('EL MONTE DE PIEDAD', ['Préstamos sobre alhajas. Discreción absoluta.'])],
  'ECOS DEL BARRIO',
  ['Cierto señorito de buena familia paga en duros','las rondas de El Ancla. Doña Puri pregunta, con','toda la inocencia del mundo, de dónde salen','tantos duros con el muelle parado.'],
  'Viento sur. Cielo tapado. Pleamar a las 7:30.')

import math as _m10
def _rueda(cx):
    r=f'<circle cx="{cx}" cy="126" r="22" fill="#080808"/><circle cx="{cx}" cy="126" r="16" fill="none" stroke="#3a3a3a" stroke-width="1"/>'
    r+=''.join(f'<path d="M{cx} 126 l{16*_m10.cos(_m10.radians(a)):.1f} {16*_m10.sin(_m10.radians(a)):.1f}" stroke="#4a4a4a" stroke-width="1"/>' for a in range(0,360,30))
    return r+f'<circle cx="{cx}" cy="126" r="4" fill="#6a6a6a"/>'
COCHE20=('<ellipse cx="112" cy="148" rx="122" ry="9" fill="#000" opacity=".6"/>'
 '<path d="M150 78 h58 q8 0 8 8 v26 h-66z" fill="#101216"/><rect x="206" y="72" width="12" height="44" rx="2" fill="#4a4a48"/><path d="M208 76v36M212 76v36M216 76v36" stroke="#22221f" stroke-width="1"/>'
 '<path d="M36 116 V44 q0 -8 8 -8 h96 q8 0 10 8 l2 72z" fill="#14161a"/><path d="M46 46 h40 v34 h-40z M94 46 h44 v34 h-44z" fill="#2a3a44" opacity=".7"/><path d="M30 38 h126 v-6 h-126z" fill="#0c0d10"/>'
 '<path d="M0 116 h220 v6 h-220z" fill="#2a2a2a"/><path d="M14 118 q30 -42 62 0 M146 118 q30 -42 62 0" fill="#0e1014"/>'
 +_rueda(45)+_rueda(177)+
 '<path d="M222 78 v-10" stroke="#3a3a3a" stroke-width="2"/><circle cx="224" cy="64" r="7" fill="#c8c0a0"/><circle cx="224" cy="64" r="7" fill="none" stroke="#3a3a3a" stroke-width="2"/>'
 '<path d="M30 142 q14 6 30 0 M162 142 q14 6 30 0" stroke="#6a5a3a" stroke-width="4" opacity=".7"/>')
def caballerizas(ibarra=False):
    b = ''.join(f'<rect x="{x}" y="0" width="58" height="330" fill="{"#2a1c10" if (x//58)%2 else "#24180e"}"/><path d="M{x+14} 0 q5 150 -2 330" stroke="#1a1008" stroke-width="1.2" fill="none"/>' for x in range(0,812,58))
    b += '<rect y="0" width="800" height="26" fill="#140c06"/>' + ''.join(f'<rect x="{x}" y="0" width="22" height="70" fill="#120a04"/>' for x in (120,400,680))
    b += '<path d="M60 90 q20 40 0 80 q-20 -40 0 -80z" fill="none" stroke="#4a3018" stroke-width="5"/><circle cx="60" cy="86" r="4" fill="#3a3a3a"/><path d="M90 80 v70 M84 150 h12" stroke="#5a4a32" stroke-width="3"/>'
    b += '<rect y="330" width="800" height="170" fill="#2a1e12"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#1a1208" stroke-width="2"/>' for y in range(348,500,24))
    b += ''.join(f'<path d="M{x} {y} l{dx} -3" stroke="#b89a52" stroke-width="1.4" opacity=".55"/>' for x, y, dx in [(100,470,14),(140,480,-10),(300,460,12),(330,488,16),(520,474,-12),(560,490,14),(700,468,10),(60,440,10),(250,440,-8)])
    for x, col, crin, m, n in ((150,'#4a2e1a','#1a100a',True,'Txiki'),(330,'#2a2420','#0e0c0a',False,'Beltza')):
        b += f'<rect x="{x-80}" y="160" width="160" height="200" fill="#120a04"/><path d="M{x-80} 160 h160" stroke="#3a2614" stroke-width="8"/>'
        b += f'<g class="a-resp" transform="translate({x-6} 270) scale(.85)"><g class="a-cabeza" style="animation-delay:-{0 if m else 8}s">{PJ.caballo(col,crin,m)}</g></g>'
        b += f'<rect x="{x-80}" y="268" width="160" height="92" fill="#3a2614"/><path d="M{x-80} 268 l160 92 M{x+80} 268 l-160 92" stroke="#24160a" stroke-width="6"/><rect x="{x-80}" y="268" width="160" height="92" fill="none" stroke="#24160a" stroke-width="6"/>'
        b += f'<text x="{x}" y="150" text-anchor="middle" font-size="11" fill="#b8963e" font-family="Georgia" font-style="italic">{n}</text>'
    # el mapa de caminos clavado en la pared y la libreta de Tomás colgada de un clavo
    b += '<g transform="rotate(-3 495 210)"><rect x="440" y="160" width="110" height="84" fill="#d8cca8"/>' + ''.join(f'<path d="M{a} {c} L{d} {e}" stroke="#3a2a1a" stroke-width="1"/>' for a,c,d,e in [(452,226,470,180),(470,180,500,206),(452,226,500,206),(500,206,530,176),(470,180,530,176),(500,206,512,234),(512,234,540,234),(540,234,470,180),(530,176,512,234)]) + ''.join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="#3a2a1a"/>' for x,y in [(452,226),(470,180),(500,206),(530,176),(512,234),(540,234),(526,206)]) + '<circle cx="495" cy="164" r="3" fill="#8a1d14"/></g>'
    b += '<circle cx="580" cy="200" r="2.6" fill="#6a6a6a"/><path d="M580 200 l-4 10 h8z" fill="none" stroke="#6a6a6a"/><g transform="rotate(4 580 230)"><rect x="566" y="208" width="30" height="42" fill="#e8e0c8"/><path d="M566 208 v42" stroke="#8a2a20" stroke-width="2.4"/>' + ''.join(f'<path d="M570 {216+k*6}h22" stroke="#6a6a8a" stroke-width=".7"/>' for k in range(5)) + '</g>'
    # balas de paja (debajo, algo escondido) y el coche de los Arrieta
    b += ''.join(f'<rect x="{x}" y="{y}" width="70" height="38" rx="4" fill="#8a7038"/><path d="M{x} {y+12}h70M{x} {y+26}h70" stroke="#6a5226" stroke-width="2"/>' for x, y in ((440,404),(500,404),(468,368)))
    b += '<path d="M430 446 q60 -20 140 0 v8 h-140z" fill="#a8884a" opacity=".8"/>'
    b += f'<g transform="translate(560 300)">{COCHE20}</g>'
    if not ibarra:
        b += fig(PJ.tomas(-1), 520, 470, 1.0, True, who='Tomás')
        b += candela(60, 486, 1/1.6)
        b += aitor(120, 492, .5)
    else:
        # llega el comisario con el guardia civil; Tomás, acorralado contra el coche
        # data-dx: de dónde vienen (para la entrada animada: nosotros nos apartamos a la derecha y entran ellos)
        mv = lambda dx, g: f'<g class="vmov" data-dx="{dx}">{g}</g>'
        b += mv(-150, fig(PJ.tomas(-1), 670, 470, 1.0, True, who='Tomás'))
        b += mv(-420, fig(PJ.ibarra(1), 240, 480, 1.0, who='Comisario Ibarra'))
        b += mv(-420, fig(PJ.guardia(1), 150, 486, .98, who='El guardia civil'))
        b += mv(-410, candela(470, 486, 1/1.6))
        b += mv(-430, aitor(550, 492, .5))
    b += '<path d="M400 0V120" stroke="#000" stroke-width="2"/><path d="M390 120h20l4 30h-28z" fill="#1a140c"/><rect x="393" y="126" width="14" height="18" fill="#ffd88a"/>'
    b += '<path d="M560 0 L640 0 L760 330 L600 330Z" fill="#e8e0c8" opacity=".05"/>'
    b += '<circle class="a-mota" style="animation-delay:-1.2s;animation-duration:9.4s" cx="620" cy="90" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-4.5s;animation-duration:10.8s" cx="650" cy="160" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-7.1s;animation-duration:9.9s" cx="690" cy="230" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-2.8s;animation-duration:11.6s" cx="640" cy="280" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-6.0s;animation-duration:10.2s" cx="700" cy="120" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-8.4s;animation-duration:9.1s" cx="670" cy="300" r="1.1" fill="#f0e6c8"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .62, [(400,300,360,260,1),(80,400,110,160,.8),(680,380,140,120,.7),(500,210,90,70,.6)], [(400,136,300,'warm',.5,20)], tono=.08)
    return wrap(b)
SVG['caballerizas'] = caballerizas(); SVG['caballerizasI'] = caballerizas(True)

def paja():
    import random as _r; _r.seed(10)
    b = '<rect width="800" height="500" fill="#2a1e12"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#1a1208" stroke-width="3"/>' for y in range(20,500,46))
    # debajo de la paja: la camisa de Íñigo, hecha un gurruño, con sangre, iniciales y un gemelo
    b += '<g id="camisa"><path d="M250 180 Q300 140 380 150 Q470 140 540 190 Q580 250 540 320 Q470 370 390 360 Q300 372 250 320 Q220 250 250 180Z" fill="#e8e2d4"/>'
    b += '<path d="M260 200 Q320 230 300 300 M380 160 Q400 260 370 350 M470 170 Q450 250 520 320" stroke="#c8c0b0" stroke-width="4" fill="none"/>'
    b += '<path d="M320 200 q30 -10 50 12 q10 30 -16 44 q-34 6 -44 -20z" fill="#6a1a14" opacity=".85"/><path d="M430 270 q20 -6 30 8 q4 18 -14 22 q-20 2 -22 -14z" fill="#7a2018" opacity=".8"/><circle cx="380" cy="300" r="6" fill="#6a1a14" opacity=".8"/>'
    b += '<text x="478" y="213" font-size="9" fill="#3a4a8a" font-family="Georgia" font-style="italic">I. A.</text>'
    b += '<g transform="translate(520 290)"><rect x="-8" y="-5" width="16" height="10" rx="3" fill="#c8c8c0"/><circle r="3" fill="#8a8a82"/></g></g>'
    # la paja por encima, a puñados (se aparta con el dedo)
    for i in range(34):
        x = 230 + (i % 7) * 54 + _r.randint(-14, 14); y = 150 + (i // 7) * 48 + _r.randint(-10, 10)
        g = f'<g class="brizna" data-i="{i}"><ellipse cx="{x}" cy="{y}" rx="52" ry="30" fill="#8a7038"/>'
        g += ''.join(f'<path d="M{x-40+_r.randint(0,80)} {y-20+_r.randint(0,40)} l{_r.randint(-24,24)} {_r.randint(-8,8)}" stroke="{_r.choice(["#c8a858","#a8883c","#d8b868"])}" stroke-width="2" />' for _ in range(14))
        b += g + '</g>'
    b += '<circle class="a-mota" style="animation-delay:-1s;animation-duration:10s" cx="150" cy="100" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-4s;animation-duration:11s" cx="640" cy="140" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-7s;animation-duration:9.5s" cx="700" cy="380" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-2.5s;animation-duration:12s" cx="110" cy="330" r="1.1" fill="#f0e6c8"/><circle class="a-mota" style="animation-delay:-5.5s;animation-duration:10.5s" cx="400" cy="60" r="1.1" fill="#f0e6c8"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .45, [(400,260,330,250,1)], [(400,-30,460,'warm',.3,0)], tono=.06)
    return wrap(b)
SVG['paja'] = paja()

MAPA_N = {'Cab':(110,330,'Caballerizas'),'Pal':(200,150,'Palacete'),'Cas':(330,280,'Casino'),'Mon':(470,140,'El Monte'),'Pue':(380,420,'Puerto'),'Far':(545,425,'Faro'),'Dis':(520,280,'Dispensario')}
MAPA_E = [('Cab','Pal','1,5'),('Cab','Cas','3'),('Pal','Cas','2,5'),('Cas','Mon','2'),('Mon','Pal','6,5'),('Cas','Pue','1,5'),('Pue','Far','3'),('Far','Pal','4'),('Mon','Pue','2,5'),('Dis','Pue','1'),('Dis','Mon','2'),('Far','Cab','4,5')]
def mapa():
    ink2 = '#2a1e12'
    b = '<rect width="800" height="500" fill="#1c140c"/>' + ''.join(f'<path d="M0 {y}q400 8 800 0" stroke="#140e08" stroke-width="2" fill="none"/>' for y in range(0,500,22))
    b += '<rect x="48" y="48" width="580" height="430" fill="#000" opacity=".4"/><rect x="40" y="40" width="580" height="430" fill="#ddd0ae"/><rect x="40" y="40" width="580" height="430" fill="#000" filter="url(#paperT)" opacity=".5"/>'
    b += f'<text x="330" y="74" text-anchor="middle" font-family="Georgia" font-size="18" fill="{ink2}" letter-spacing="3">ALTAMAR · CAMINOS</text>'
    b += '<path d="M600 470 Q560 400 610 300 Q640 200 600 60 L620 40 L620 470Z" fill="#6a8a90" opacity=".45"/>'
    for a, c, km in MAPA_E:
        x1, y1, _ = MAPA_N[a]; x2, y2, _ = MAPA_N[c]
        b += f'<path class="tramo" data-e="{a}-{c}" d="M{x1} {y1} L{x2} {y2}" stroke="{ink2}" stroke-width="2.4" opacity=".8"/>'
    for a, c, km in MAPA_E:
        x1, y1, _ = MAPA_N[a]; x2, y2, _ = MAPA_N[c]; mx, my = (x1+x2)/2, (y1+y2)/2
        b += f'<rect x="{mx-13}" y="{my-9}" width="26" height="15" rx="3" fill="#ddd0ae"/><text x="{mx}" y="{my+3}" text-anchor="middle" font-size="10.5" fill="#6a1a14" font-family="Georgia" font-style="italic">{km}</text>'
    for k, (x, y, n) in MAPA_N.items():
        b += f'<circle cx="{x}" cy="{y}" r="7" fill="{ink2}"/><circle cx="{x}" cy="{y}" r="3" fill="#ddd0ae"/><text x="{x}" y="{y-13}" text-anchor="middle" font-size="12" fill="{ink2}" font-family="Georgia" font-weight="bold">{n}</text>'
    b += f'<text x="60" y="458" font-size="9" fill="{ink2}" font-family="Georgia" font-style="italic">Distancias en kilómetros. Caballerizas Iriondo.</text>'
    b += '<g transform="rotate(5 700 250)"><rect x="632" y="126" width="160" height="230" fill="#000" opacity=".4"/><rect x="626" y="120" width="160" height="230" fill="#e8e0c8"/><path d="M626 120 v230" stroke="#8a2a20" stroke-width="3"/>'
    b += ''.join(f'<path d="M632 {150+k*14}h148" stroke="#9ab0c0" stroke-width=".6"/>' for k in range(14))
    L = ['Coche Arrieta','30-XI  8 noche','  al guardar: 12.408,5','1-XII  6 mañana','  la señora a misa,','  ida y vuelta: 2 km','1-XII  8 mañana','  12.423,5']
    b += ''.join(f'<text x="640" y="{146+k*21}" font-size="{11 if k==0 else 10}" fill="#2a2a4a" font-family="Special Elite,Courier New" font-weight="{"bold" if k==0 else "normal"}">{t}</text>' for k, t in enumerate(L)) + '</g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .3, [(400,260,440,300,1)], tono=.03)
    return wrap(b)
SVG['mapa'] = mapa()

if __name__ == '__main__':
    for k, v in SVG.items():
        open(__import__('os').path.join('/tmp', f'{k}.svg'), 'w').write(v)
    print({k: len(v) for k, v in SVG.items()})


# ======================= DÍA 11: EL FARO POR DENTRO =======================
# Aitor de perfil (mirando a la derecha), en las mismas coordenadas que aitor.svg (pies en y=462, cabeza en 205,168)
AITOR_PERFIL = '''<g>
 <ellipse cx="208" cy="462" rx="60" ry="8" fill="#000" opacity=".55"/>
 <rect x="194" y="380" width="20" height="78" fill="#15171a"/><rect x="204" y="380" width="22" height="78" fill="#191b1f"/>
 <path d="M190 456h28l6 8h-34zM202 456h32q10 2 10 8h-42z" fill="#0b0b0b"/>
 <path d="M186 208q22-10 40 2q8 70 14 190h-74q-2-110 20-192z" fill="url(#coat)"/>
 <path d="M226 212q8 70 13 188" stroke="#0d0f12" stroke-width="2" fill="none"/>
 <g fill="#c9a24a"><circle cx="229" cy="238" r="3"/><circle cx="232" cy="268" r="3"/><circle cx="234" cy="298" r="3"/><circle cx="236" cy="328" r="3"/></g>
 <path d="M214 214l12 26" stroke="#14161a" stroke-width="5" fill="none"/>
 <rect x="166" y="318" width="76" height="9" fill="#1b130d"/>
 <circle cx="182" cy="336" r="9" fill="none" stroke="#c9a24a" stroke-width="2.5"/>
 <path d="M178 343l-3 14M184 344l2 15M189 340l6 12" stroke="#c9a24a" stroke-width="2.5" stroke-linecap="round"/>
 <path d="M200 222q20 30 58 50" stroke="#22252b" stroke-width="22" fill="none" stroke-linecap="round"/>
 <circle cx="262" cy="276" r="9" fill="url(#skin)"/>
 <path d="M210 220q22 34 56 64" stroke="#2f333a" stroke-width="22" fill="none" stroke-linecap="round"/>
 <circle cx="270" cy="288" r="9" fill="url(#skin)"/>
 <rect x="198" y="188" width="18" height="24" fill="#b98f73"/>
 <ellipse cx="209" cy="170" rx="23" ry="30" fill="url(#skin)"/>
 <path d="M230 164 l7 8 -7 2" fill="#cfa588"/>
 <!-- pelo a tazón: redondeado alrededor de la cabeza, con flequillo y canas -->
 <path d="M184 144q-12 4-12 24q0 18 8 26q8 6 18 2q-4-14 0-24q4-6 10-6q6 0 10-8q8 4 16 0l-4-12z" fill="url(#hair)"/><path d="M176 170q4 14 10 20M180 156q-2 8 0 14" stroke="#8f8a84" stroke-width="1.2" fill="none" stroke-linecap="round"/>
 <path d="M230 147q-2 6-6 8q-4-2-8-1" fill="#33281f"/>
 <path d="M190 158q2 10 2 20M198 160q-2 8 0 14M210 152q-2 4 -4 6" stroke="#8f8a84" stroke-width="1.2" fill="none" stroke-linecap="round"/>
 <path d="M201 168q-6 0-6 8q0 8 6 8q3-8 0-16z" fill="#b98f73" stroke="#9c7660" stroke-width="1.2"/>
 <path d="M214 157q6-4 12-1" stroke="#2a2018" stroke-width="2.6" fill="none" stroke-linecap="round"/>
 <ellipse cx="222" cy="165" rx="2.6" ry="2.6" fill="#3a2a1c"/>
 <!-- barba corta canosa -->
 <path d="M190 178q0 16 8 23q14 10 26 2q8-6 10-20q-4 4-10 3q-4-3-10-2q-8 0-12-4q-6 2-12-2z" fill="#6a625a"/>
 <path d="M200 198q12 7 24 2q-4 6-12 7q-8-1-12-9z" fill="#a49d93"/>
 <path d="M218 181q8-3 15 0" stroke="#4a423b" stroke-width="5" fill="none" stroke-linecap="round"/>
 <path d="M224 189q4 1 8-1" stroke="#7a4f3f" stroke-width="1.6" fill="none" stroke-linecap="round"/>
 <path d="M194 186l2 5M206 200l1 3M216 202v3M226 196l1 3" stroke="#d6d0c6" stroke-width="1.1" stroke-linecap="round"/>
 <!-- gorra de sereno de perfil con la chapa -->
 <path d="M182 146q24-8 48-2v-18q-24-12-48 0z" fill="#1d2026"/>
 <path d="M181 144q24-6 50 0l-1 5q-24-5-48 1z" fill="#0e0f12"/><path d="M228 144q14 0 24 5l-3 4q-10-4-22-4z" fill="#0e0f12"/>
 <rect x="218" y="130" width="10" height="8" rx="1" fill="#c9a24a"/>
</g>'''

AITOR_PT = f'<g filter="url(#desA)">{AITOR_PERFIL.replace("url(#coat)","url(#coatA)").replace("url(#hair)","url(#hairA)")}</g>'
def aitor_perfil(x, y, s=1):  # x,y = pies (centro)
    return f'<g transform="translate({x-205*s} {y-462*s}) scale({s})">{resp(AITOR_PT, "Aitor", x)}</g>'
ANSELMO = PJ.NF(PJ.anselmo); CANDELA_SENT = PJ.NF(PJ.candela_sentada)

ink = '#1f1a14'
G_ESPOSAS = f'<g fill="none" stroke="{ink}" stroke-width="6"><circle cx="90" cy="60" r="26"/><circle cx="170" cy="60" r="26"/><path d="M116 60 h28" stroke-dasharray="6 4"/></g>'
G_FARO = f'<g fill="none" stroke="{ink}" stroke-width="5" stroke-linejoin="round" transform="translate(0 -12)"><path d="M112 100 L121 36 H139 L148 100Z"/><path d="M117 34 h26 v-12 h-26z"/><path d="M130 22 v-8"/><path d="M60 28 L114 28 M146 28 L200 28" stroke-dasharray="4 6"/><path d="M50 100 H210"/></g>'
SVG['periodico11'] = diario('Domingo, 11 de diciembre de 1927', 'DETENIDO EL HIJO DE DON JULIÁN ARRIETA',
  'Ibarra da el caso por cerrado', G_ESPOSAS,
  ['Íñigo Arrieta pasó la noche en el calabozo.','Una camisa ensangrentada, hallada en las','caballerizas, lo señala. «Ha sido por la','herencia», asegura el comisario Ibarra.','La familia guarda silencio.'],
  'El faro, dos noches a oscuras', G_FARO,
  ['La Comandancia de Marina advierte a los','patrones: el faro de Altamar lleva dos','noches apagado por una avería en la lente.','Su farero, el viejo Anselmo, no ha querido','dar explicaciones. Si no hay luz, lo relevan.'],
  [('COMANDANCIA DE MARINA', ['Aviso a navegantes: faro de Altamar apagado.','Precaución al entrar en la bahía.']),
   ('TABACOS EL MUELLE', ['Picadura de pipa, la de siempre.'])],
  'ECOS DEL BARRIO',
  ['Doña Puri asegura que el farero ya no baja','ni a por tabaco. «Ese hombre ha visto algo»,','dice. Con Doña Puri, ya se sabe: lo mismo','acierta que se lo inventa.'],
  'Mar de fondo. Nubes y claros. Pleamar a las 8:40.')

def _faro_fondo():
    import random as r; r.seed(3)
    b = '<rect width="800" height="500" fill="#1c1e22"/>'
    for y in range(0, 410, 30):
        o = (y//30) % 2*35
        for x in range(-35+o, 800, 70):
            b += f'<rect x="{x+2}" y="{y+2}" width="66" height="26" rx="3" fill="{r.choice(["#2a2c30","#26282c","#2e3034","#232528"])}"/>'
    b += '<rect y="405" width="800" height="95" fill="#2a1d12"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#1a120a" stroke-width="2"/>' for y in (428,456,486))
    # puerta entreabierta con la luz gris de fuera
    b += '<rect x="14" y="120" width="120" height="288" fill="#0c0c0e"/><path d="M24 130 h60 v278 h-60z" fill="#8a929a" opacity=".55"/><path d="M84 130 L128 120 V414 L84 408Z" fill="#3a2a1c"/>'
    # ojo de buey con el mar moviéndose
    b += '<defs><clipPath id="ojoB"><circle cx="300" cy="150" r="41"/></clipPath></defs><circle cx="300" cy="150" r="52" fill="#3a3024"/><circle cx="300" cy="150" r="41" fill="#7d8892"/><g clip-path="url(#ojoB)"><path d="M240 162 Q300 152 360 162 V200 H240Z" fill="#3e4c58"/><g class="a-ola"><path d="M200 172 q10 -4 20 0 q10 4 20 0 q10 -4 20 0 q10 4 20 0 q10 -4 20 0 q10 4 20 0 q10 -4 20 0 q10 4 20 0 q10 -4 20 0 q10 4 20 0" stroke="#9aa4ae" stroke-width="1.5" fill="none"/></g></g>'
    # tarjeta de morse clavada en la pared
    b += f'<g transform="translate(160 70) rotate(-2)"><rect width="70" height="92" fill="#d8cfb4"/><text x="35" y="14" font-size="8" text-anchor="middle" font-family="Georgia" fill="#2a1e12">MORSE</text>'
    for i in range(8): b += f'<path d="M8 {26+i*8} h5 M17 {26+i*8} h{6+(i*7)%14}" stroke="#2a1e12" stroke-width="2"/><path d="M42 {26+i*8} h{4+(i*5)%16}" stroke="#2a1e12" stroke-width="2"/>'
    b += '</g><circle cx="196" cy="68" r="2" fill="#888"/><circle cx="430" cy="110" r="16" fill="#8a6a3a"/><circle cx="430" cy="110" r="12" fill="#e8dcc0"/><path d="M430 110 l6 -7" stroke="#222" stroke-width="1.5"/>'
    # escalera de caracol que sube a la linterna
    b += '<path d="M745 0 V405" stroke="#0e0e10" stroke-width="12"/>'
    for i, y in enumerate(range(390, -40, -38)):
        x2 = 800 if i % 2 == 0 else 690
        b += f'<path d="M745 {y} L{x2} {y-16} L{x2} {y-9} L745 {y+7}Z" fill="#141416"/>'
    # estufa de hierro con el fuego vivo
    b += '<path d="M690 0 V300" stroke="#121214" stroke-width="14"/><rect x="654" y="300" width="72" height="112" rx="7" fill="#141416"/><rect class="a-parpadeo" x="668" y="346" width="44" height="26" rx="3" fill="#ff8a30" opacity=".8"/><path d="M660 296 h60" stroke="#0a0a0c" stroke-width="7"/><path d="M668 294 q0 -22 22 -22 q22 0 22 22z" fill="#3a3a3e"/>'
    # mesa: candil, diario abierto y taza
    b += '<rect x="290" y="370" width="150" height="9" fill="#3a2614"/><path d="M302 379 V458 M428 379 V458" stroke="#2a1a0c" stroke-width="7"/>'
    b += '<g transform="translate(368 362)"><path d="M-24 6 L0 -2 L24 6 L24 9 L0 3 L-24 9Z" fill="#e2d8bc"/></g><path d="M410 370 v-11 h11 v11z" fill="#c8c0b0"/>'
    b += '<g transform="translate(322 370)"><path d="M-9 0 h18 l-3 -11 h-12z" fill="#8a6a3a"/><path class="a-parpadeo" d="M0 -15 q-3 -7 0 -14 q3 7 0 14z" fill="#ffd070"/></g>'
    return b
def faro_sala(charla=False):
    b = _faro_fondo()
    b += fig(ANSELMO, 480, 465, .7, True, who='Anselmo')
    if not charla:
        # recién llegados, en la puerta (data-dx: cuánto andan hasta su sitio)
        b += f'<g class="vmov" data-dx="480">{aitor(110, 492, .65)}</g>'
        b += f'<g class="vmov" data-dx="50">{candela(200, 486, 1/1.6*1.3)}</g>'
    else:
        b += '<path d="M640 412 L612 170" stroke="#3b2a1c" stroke-width="5"/><path d="M609 172 l2 -22 6 21z" fill="#8d8a80"/><g transform="translate(628 458)"><rect x="-10" y="0" width="20" height="26" rx="3" fill="#ffe3a0"/><path d="M-10 0h20M-10 26h20M0 0v26" stroke="#111" stroke-width="3"/><path d="M0 0v-8" stroke="#111" stroke-width="2"/></g>'
        b += fig(CANDELA_SENT, 250, 465, .7, who='Candela')
        b += aitor_perfil(590, 492, .65)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .5, [(340,330,230,150,1),(300,150,120,110,.8),(70,300,100,170,.7),(640,360,170,170,1)], [(322,345,90,'warm',.5,0),(680,360,120,'warm',.45,0)], tono=.1)
    return wrap(b)
SVG['faroSala'] = faro_sala(); SVG['faroSalaC'] = faro_sala(True)

def linterna11():
    b = '<rect width="800" height="500" fill="#2a3038"/>'
    b += '<rect x="0" y="40" width="800" height="300" fill="#56606a"/><g class="a-nube"><path d="M-100 110 q60 -30 120 0 q50 -24 100 4 q40 -10 60 10 H-100Z" fill="#6e7882" opacity=".7"/><path d="M380 80 q50 -24 100 0 q40 -20 80 4 H380Z" fill="#6e7882" opacity=".6"/></g>'
    b += '<path d="M0 300 Q200 280 400 300 T800 296 V340 H0Z" fill="#2e3a44"/>' + ''.join(f'<path d="M{x} 40 V340" stroke="#121416" stroke-width="7"/>' for x in range(0, 801, 130)) + '<path d="M0 40H800M0 190H800M0 340H800" stroke="#121416" stroke-width="7"/>'
    b += '<rect y="340" width="800" height="160" fill="#1a1612"/><path d="M0 340 H800" stroke="#8a6a3a" stroke-width="4"/>'
    b += '<text x="40" y="380" font-family="Georgia" font-size="16" fill="#c8a050" letter-spacing="2">← TIERRA</text><text x="760" y="380" text-anchor="end" font-family="Georgia" font-size="16" fill="#c8a050" letter-spacing="2">MAR →</text>'
    # el haz, apagado hasta que se arregla la lente
    b += '<g class="haz11" style="opacity:0;transition:opacity 1.5s"><path d="M400 250 L800 200 L800 300Z" fill="#fff4c8" opacity=".35"/><circle cx="400" cy="250" r="190" fill="url(#hole)" opacity=".5"/></g>'
    b += '<g transform="translate(400 250)"><rect x="-150" y="80" width="300" height="80" fill="#3a2a18"/><rect x="-170" y="150" width="340" height="16" fill="#5a4024"/>'
    for i, r in enumerate((150, 118, 86, 54)):
        b += f'<circle r="{r}" fill="#a8c0c4" opacity=".2" stroke="#c8a050" stroke-width="5"/>'
        b += f'<g class="anillo" data-i="{i}" style="transition:transform .45s ease-out">' + ''.join(f'<path d="M0 {-r+5} V{-r+14}" stroke="#d8e8ea" stroke-width="2" opacity=".6" transform="rotate({k*30})"/>' for k in range(12)) + f'<path d="M0 {-r-2} l-10 18 h20z" fill="#e8c060" stroke="#5a4024" stroke-width="1.5"/></g>'
    b += '<circle r="26" fill="#d8d0b0" opacity=".5"/><circle class="lamp11" r="14" fill="#8a7a50" style="transition:fill 1.2s"/></g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .3, [(400,250,260,220,1)], [(400,250,160,'warm',.35,0)], tono=.08))
SVG['linterna11'] = linterna11()

def diario11():
    b = '<rect width="800" height="500" fill="#1a120a"/>' + ''.join(f'<path d="M0 {y}q400 6 800 0" stroke="#120c06" stroke-width="2" fill="none"/>' for y in range(0, 500, 24))
    b += '<path d="M110 70 Q260 50 400 80 Q540 50 690 70 L700 440 Q540 420 400 450 Q260 420 100 440Z" fill="#000" opacity=".45" transform="translate(8 8)"/>'
    b += '<path d="M110 70 Q260 50 400 80 V450 Q260 420 100 440Z" fill="#e6dcc0"/><path d="M400 80 Q540 50 690 70 L700 440 Q540 420 400 450Z" fill="#e2d6b8"/><path d="M400 80 V450" stroke="#a89a78" stroke-width="3"/>'
    L = ['28-XI. Noroeste flojo.', 'Encendido 17:12. Apagado 7:38.', 'Sin novedad.', '', '29-XI. Viento sur.', 'Encendido 17:10. Apagado 7:40.', 'Sin novedad. Pasa el', 'pesquero de Bermeo a las 4.']
    b += ''.join(f'<text x="140" y="{120+k*34}" font-family="Georgia" font-style="italic" font-size="19" fill="#2a2a4a" transform="rotate(-1 250 250)">{t}</text>' for k, t in enumerate(L))
    b += '<text x="430" y="118" font-family="Georgia" font-style="italic" font-size="19" fill="#2a2a4a">30-XI. Sur duro.</text><text x="430" y="152" font-family="Georgia" font-style="italic" font-size="19" fill="#2a2a4a">Encendido 17:09.</text>'
    # escrito con limón: no se ve hasta que se calienta
    li = ['1:50. Pleamar.', 'Farol verde junto a', 'las rocas. Una barca', 'a remo. No era', 'de pescadores.']
    b += '<g class="limon" style="opacity:0;transition:opacity 2.5s">' + ''.join(f'<text x="440" y="{230+k*36}" font-family="Georgia" font-style="italic" font-size="20" fill="#8a5a1e">{t}</text>' for k, t in enumerate(li)) + '</g>'
    b += '<path d="M430 200 q120 -6 230 4 M436 380 q100 6 210 -2" stroke="#d6c8a4" stroke-width="2" fill="none" opacity=".7"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .4, [(400,250,340,260,1)], [(330,-20,420,'warm',.35,0)], tono=.05))
SVG['diario11'] = diario11()

def noche11():
    # la casa de siempre, de noche; por la ventana entra la luz del faro (el faro no se ve)
    c = noche()
    luz = ('<defs><radialGradient id="faroL"><stop offset="0" stop-color="#fff6d0" stop-opacity="1"/><stop offset=".45" stop-color="#ffe9a8" stop-opacity=".5"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient>'
           '<linearGradient id="faroH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2c0" stop-opacity=".16"/><stop offset="1" stop-color="#fff2c0" stop-opacity="0"/></linearGradient></defs>'
           '<g class="destello" style="opacity:.08"><rect x="556" y="68" width="154" height="154" fill="#ffe9a8" opacity=".22"/>'
           '<clipPath id="ventC"><rect x="556" y="68" width="154" height="154"/></clipPath><ellipse cx="690" cy="110" rx="90" ry="70" fill="url(#faroL)" clip-path="url(#ventC)"/>'
           '<path d="M556 238 L710 238 L760 500 L480 500Z" fill="url(#faroH)" opacity=".7"/>'
           '<path d="M633 68V222M556 145H710" stroke="#0e0907" stroke-width="6"/></g>')
    return c.replace('<rect width="800" height="500" fill="url(#vig)"/></svg>', luz + '<rect width="800" height="500" fill="url(#vig)"/></svg>')
SVG['noche11'] = noche11()

# ======================= DÍA 12: CASO CERRADO =======================
_BRAZOS_ESTUFA = ''' <path d="M200 222q20 30 58 50" stroke="#22252b" stroke-width="22" fill="none" stroke-linecap="round"/>
 <circle cx="262" cy="276" r="9" fill="url(#skin)"/>
 <path d="M210 220q22 34 56 64" stroke="#2f333a" stroke-width="22" fill="none" stroke-linecap="round"/>
 <circle cx="270" cy="288" r="9" fill="url(#skin)"/>'''
assert _BRAZOS_ESTUFA in AITOR_PERFIL
AITOR_QUIETO = AITOR_PERFIL.replace(_BRAZOS_ESTUFA, ' <path d="M204 222q8 50 6 96" stroke="#2f333a" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="210" cy="322" r="9" fill="url(#skin)"/>')
AITOR_QT = f'<g filter="url(#desA)">{AITOR_QUIETO.replace("url(#coat)","url(#coatA)").replace("url(#hair)","url(#hairA)")}</g>'
AITOR_RELOJ = AITOR_PERFIL.replace(_BRAZOS_ESTUFA, ' <path d="M204 222q14 64 34 34" stroke="#2f333a" stroke-width="20" fill="none" stroke-linecap="round"/><circle cx="240" cy="254" r="9" fill="url(#skin)"/>'
  ' <path class="a-cadena" d="M246 256 q-4 22 1 44" stroke="#c9a24a" stroke-width="1.6" fill="none"/><path d="M243 300 h8" stroke="#c9a24a" stroke-width="2.4"/><circle cx="252" cy="246" r="11" fill="#c9a24a"/><circle cx="252" cy="246" r="8.5" fill="#efe6d0"/><path d="M252 246 v-5 M252 246 l4 2" stroke="#222" stroke-width="1.2"/><path d="M252 235 v-4" stroke="#c9a24a" stroke-width="2.5"/>')
AITOR_RT = f'<g filter="url(#desA)">{AITOR_RELOJ.replace("url(#coat)","url(#coatA)").replace("url(#hair)","url(#hairA)")}</g>'
def aitor_reloj(x, y, s=1):
    return f'<g transform="translate({x-205*s} {y-462*s}) scale({s})">{resp(AITOR_RT, "Aitor", x)}</g>'
AITOR_FAROL = AITOR_PERFIL.replace(_BRAZOS_ESTUFA, ' <path d="M204 222q18 34 54 52" stroke="#2f333a" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="262" cy="276" r="9" fill="url(#skin)"/>')
AITOR_FT = f'<g filter="url(#desA)">{AITOR_FAROL.replace("url(#coat)","url(#coatA)").replace("url(#hair)","url(#hairA)")}</g>'
def aitor_farol(x, y, s=1):
    return f'<g transform="translate({x-205*s} {y-462*s}) scale({s})">{resp(AITOR_FT, "Aitor", x)}</g>'
def aitor_quieto(x, y, s=1):
    return f'<g transform="translate({x-205*s} {y-462*s}) scale({s})">{resp(AITOR_QT, "Aitor", x)}</g>'
CAND_P = PJ.NF(PJ.candela_perfil); CAND_PS = PJ.NF(lambda L: PJ.candela_perfil(L, False))
CAND_PSM = PJ.NF(lambda L: PJ.candela_perfil(L, False, False))  # sin maletín (día 14)

G_SELLO = f'<g transform="rotate(-8 130 60)"><rect x="40" y="25" width="180" height="70" fill="none" stroke="{ink}" stroke-width="6"/><text x="130" y="72" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="30" fill="{ink}">CERRADO</text></g>'
G_ESPOSAS_AB = f'<g fill="none" stroke="{ink}" stroke-width="6"><circle cx="80" cy="64" r="26"/><path d="M196 64 a26 26 0 1 1 -10 -20"/><path d="M106 64 h26" stroke-dasharray="6 4"/></g>'
SVG['periodico12'] = diario('Lunes, 12 de diciembre de 1927', 'CASO CERRADO: EL FARERO, CULPABLE',
  'Anselmo confesó en una nota', G_SELLO,
  ['El farero de Altamar apareció ahorcado','al alba. Dejó una nota: «No puedo vivir','con esta culpa». Para el comisario Ibarra,','fue él quien empujó a Don Julián.','«Asunto terminado», declaró.'],
  'Íñigo Arrieta sale del calabozo', G_ESPOSAS_AB,
  ['El hijo del difunto quedó libre anoche.','No quiso hacer declaraciones. Su madre,','Doña Leonor, tampoco: la familia guarda','luto y silencio. El entierro de Anselmo,','mañana, en la parroquia de San Pedro.'],
  [('COMANDANCIA DE MARINA', ['Se busca farero para Altamar.','Razón: Comandancia del puerto.']),
   ('BAJAMAR', ['Hoy, a las 14:50. Rocas al descubierto.'])],
  'ECOS DEL BARRIO',
  ['Doña Puri, que ayer decía que el farero','«había visto algo», hoy dice que «siempre','tuvo cara de culpable». Doña Puri cambia','de opinión con la marea.'],
  'Lluvia fina. Bajamar a las 14:50.')

def faro12():
    b = _faro_fondo()
    # la puertecilla de la leñera
    b += '<rect x="512" y="300" width="70" height="106" fill="#2a1a0c"/><rect x="518" y="306" width="58" height="96" fill="#3e2a16"/><path d="M518 330 h58 M518 372 h58" stroke="#2a1a0c" stroke-width="3"/><circle cx="568" cy="356" r="3" fill="#8a6a3a"/><text x="547" y="296" text-anchor="middle" font-family="Georgia" font-size="11" fill="#b09a70">LEÑA</text>'
    # Anselmo colgado de la escalera, en sombra; solo el resplandor de la estufa lo dibuja
    b += '<g class="a-balanceo"><path d="M742 30 V118" stroke="#9a8460" stroke-width="3"/>'
    b += '<g fill="#141418" stroke="#ff9a40" stroke-opacity=".6" stroke-width="2.4"><circle cx="742" cy="130" r="12"/><path d="M728 146 Q742 138 756 146 L760 232 H724Z"/><path d="M732 232 L730 300 M752 232 L756 298" stroke="#08080a" stroke-width="9" stroke-opacity="1"/><path d="M726 152 L720 222 M758 152 L764 220" stroke="#08080a" stroke-width="8" stroke-opacity="1"/></g>'
    b += '<path d="M726 302 h10 M750 300 h10" stroke="#08080a" stroke-width="6"/></g>'
    b += '<path d="M700 404 l22 -6 l4 10 l-22 6z" fill="#2a1a0c"/>'
    # la nota a máquina, encima de la mesa
    b += '<rect x="424" y="361" width="20" height="9" fill="#ece6d6" transform="rotate(-6 434 365)"/>'
    b += fig(PJ.guardia(1), 70, 488, 1.27, who='El guardia')
    b += fig(PJ.ibarra(1), 190, 482, 1.3, who='Comisario Ibarra')
    # Candela: mira al cadáver; cuando habla con la policía se gira hacia ellos
    b += f'<g class="cMira" data-m="der">{fig(CAND_PS, 340, 490, 1.3/1.6, who="Candela")}</g>'
    b += f'<g class="cMira" data-m="izq" style="display:none">{fig(CAND_PS, 340, 490, 1.3/1.6, True, who="Candela")}</g>'
    b += aitor_quieto(625, 494, .65)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    b = conluz(b, .5, [(330,330,250,160,1),(300,150,120,110,.8),(70,300,100,170,.8),(640,380,150,150,.9),(742,190,80,150,.85),(547,350,60,70,.5)], [(70,300,120,'cold',.3,0),(690,340,130,'warm',.45,0),(742,230,90,'warm',.22,0)], tono=.15)
    return wrap(b)
SVG['faro12'] = faro12()

def diario12():
    b = '<rect width="800" height="500" fill="#1a120a"/>' + ''.join(f'<path d="M0 {y}q400 6 800 0" stroke="#120c06" stroke-width="2" fill="none"/>' for y in range(0, 500, 24))
    b += '<path d="M110 70 Q260 50 400 80 Q540 50 690 70 L700 440 Q540 420 400 450 Q260 420 100 440Z" fill="#000" opacity=".45" transform="translate(8 8)"/>'
    b += '<path d="M110 70 Q260 50 400 80 V450 Q260 420 100 440Z" fill="#e6dcc0"/>'
    b += '<path d="M400 80 Q540 50 690 70 L700 440 Q540 420 400 450Z" fill="#cfc2a2"/>'  # la hoja de debajo, en blanco
    b += '<path d="M400 80 L414 78 L408 120 L418 160 L406 200 L416 240 L404 290 L414 330 L406 380 L414 420 L400 450Z" fill="#e2d6b8"/>'  # el borde rasgado
    b += '<path d="M400 80 V450" stroke="#a89a78" stroke-width="3"/>'
    L = ['28-XI. Noroeste flojo.', 'Encendido 17:12. Apagado 7:38.', 'Sin novedad.', '', '29-XI. Viento sur.', 'Encendido 17:10. Apagado 7:40.', 'Sin novedad. Pasa el', 'pesquero de Bermeo a las 4.']
    b += ''.join(f'<text x="140" y="{120+k*34}" font-family="Georgia" font-style="italic" font-size="19" fill="#2a2a4a" transform="rotate(-1 250 250)">{t}</text>' for k, t in enumerate(L))
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .4, [(400,250,340,260,1)], [(330,-20,420,'warm',.35,0)], tono=.05))
SVG['diario12'] = diario12()

LENA = [(250,250,34),(318,246,32),(384,250,34),(452,246,33),(520,250,34),(282,306,33),(350,306,34),(418,304,33),(486,306,34),(554,304,32),(250,362,34),(318,362,33),(386,364,34),(454,362,33),(522,364,34),(590,360,32)]
def lenera12():
    b = '<rect width="800" height="500" fill="#2a2016"/>' + ''.join(f'<path d="M{x} 0 V500" stroke="#1a130c" stroke-width="3"/>' for x in range(0, 800, 46))
    b += '<rect x="190" y="196" width="460" height="214" fill="#140e08"/><rect y="404" width="800" height="96" fill="#3a2a1a"/>'
    # la lata de tabaco escondida detrás de la leña
    b += '<g><rect x="372" y="290" width="70" height="48" rx="5" fill="#7a2a20"/><rect x="372" y="290" width="70" height="12" rx="4" fill="#5a1c14"/><text x="407" y="326" text-anchor="middle" font-family="Georgia" font-size="11" fill="#e8c060">TABACOS</text></g>'
    for i, (x, y, r) in enumerate(LENA):
        b += f'<g class="tronco" data-i="{i}" style="transition:opacity .35s,transform .35s"><circle cx="{x}" cy="{y}" r="{r}" fill="#6a4a28"/><circle cx="{x}" cy="{y}" r="{r-5}" fill="#a07a4a"/><circle cx="{x}" cy="{y}" r="{r*.55:.0f}" fill="none" stroke="#7a5630" stroke-width="2"/><circle cx="{x}" cy="{y}" r="{r*.25:.0f}" fill="none" stroke="#7a5630" stroke-width="2"/><path d="M{x} {y} l{r*.6:.0f} {-r*.3:.0f}" stroke="#5a3a1a" stroke-width="2"/></g>'
    b += ''.join(f'<circle class="a-mota" style="animation-delay:-{d}s;animation-duration:{t}s" cx="{x}" cy="{y}" r="1.1" fill="#f0e6c8"/>' for x, y, d, t in ((300,120,1,10),(520,150,4,11),(640,300,7,9.5),(160,260,2.5,12)))
    b += '<path d="M520 0 L600 0 L660 400 L480 400Z" fill="#e8e0c8" opacity=".05"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .2, [(420,300,380,260,1)], [(560,0,320,'cold',.3,0),(420,300,260,'warm',.18,0)], tono=.1))
SVG['lenera12'] = lenera12()

def rocas12():
    b = '<rect width="800" height="500" fill="#5a646e"/><path d="M0 0 H800 V200 H0Z" fill="#7a848c"/><g class="a-nube"><path d="M-60 70 q50 -26 100 0 q40 -20 80 4 H-60Z" fill="#8a949c" opacity=".7"/><path d="M420 50 q50 -24 100 0 q40 -20 80 4 H420Z" fill="#8a949c" opacity=".6"/></g>'
    b += '<path d="M560 0 L590 0 L600 260 L550 260Z" fill="#cfcac0"/><path d="M552 120 h44M550 180 h48" stroke="#7a2a20" stroke-width="10"/>'
    b += '<path d="M0 240 Q200 226 400 236 T800 230 V300 H0Z" fill="#3e4c58"/><g class="a-ola"><path d="M-20 250' + ' q20 -6 40 0 q20 6 40 0'*11 + '" stroke="#9aa4ae" stroke-width="2" fill="none"/></g>'
    b += '<path d="M0 300 L80 262 L190 280 L270 250 L380 276 L470 246 L600 268 L700 250 L800 270 V500 H0Z" fill="#2a2a2c"/>'
    # gaviotas
    b += '<g class="a-nube" style="animation-duration:26s"><path d="M200 120 q8 -8 16 0 q8 -8 16 0" stroke="#e8e8e4" stroke-width="2.4" fill="none"/><path d="M300 90 q6 -6 12 0 q6 -6 12 0" stroke="#e8e8e4" stroke-width="2" fill="none"/></g>'
    # al fondo, junto al agua: un saliente de roca con el cabo dado vuelta y el extremo cortado
    b += '<path d="M600 292 Q596 262 616 252 Q634 244 650 256 Q664 270 660 294 Z" fill="#323234"/><path d="M606 262 Q626 250 648 258" stroke="#4a4a4d" stroke-width="3" fill="none"/>'
    b += '<path d="M603 276 Q630 284 659 274" stroke="#8a7650" stroke-width="3.2" fill="none"/><path d="M603 272 Q630 262 659 270" stroke="#a08a5c" stroke-width="3.2" fill="none" opacity=".7"/>'
    b += '<path d="M640 280 q2 6 -2 10" stroke="#8a7650" stroke-width="3" fill="none"/><path d="M659 274 Q676 284 684 300" stroke="#8a7650" stroke-width="3.2" fill="none"/><path d="M684 300 l-3 4 M684 300 l1 5 M684 300 l4 3" stroke="#a08a5c" stroke-width="1.4"/>'
    # la roca rozada, con la raya de pintura blanca y verde
    b += '<path d="M290 404 Q280 350 310 318 Q340 290 390 296 Q430 286 458 312 Q486 340 478 392 Q470 414 420 416 Q340 420 290 404Z" fill="#3a3a3c"/><path d="M310 320 Q350 300 392 304 Q430 298 452 318" stroke="#555558" stroke-width="5" fill="none"/><path d="M300 380 Q340 372 362 392 M410 350 Q430 372 470 366" stroke="#232325" stroke-width="3" fill="none"/>'
    b += '<path d="M296 402 Q380 414 476 396 Q474 410 420 416 Q340 420 296 402Z" fill="#2a3326" opacity=".8"/>'
    b += '<path d="M326 344 Q380 336 446 342" stroke="#e6e2d6" stroke-width="5" opacity=".75" fill="none"/><path d="M330 351 Q384 344 444 349" stroke="#3a7a4a" stroke-width="4" opacity=".75" fill="none"/>'
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.4}" fill="#5a6a74" opacity=".6"/>' for x, y, r in ((120,470,30),(520,450,40),(700,430,26)))
    b += aitor(110, 440, .55)
    b += fig(CAND_PS, 250, 478, 1.3/1.6, who='Candela')
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .25, [(400,300,400,260,1)], [], tono=.12))
SVG['rocas12'] = rocas12()

# ======================= DÍA 13: EL MUELLE CHICO Y EL RESERVADO =======================
G_TOLDO = f'<g fill="none" stroke="{ink}" stroke-width="5"><path d="M40 74 Q130 98 220 74"/><path d="M60 76 L70 48 H190 L200 76"/><path d="M130 48 V20 M130 20 l20 10 -20 10"/></g>'
G_CRUZ = f'<g fill="none" stroke="{ink}" stroke-width="6"><path d="M130 14 V92 M102 38 H158"/></g>'
SVG['periodico13'] = diario('Martes, 13 de diciembre de 1927', 'ALTAMAR ENTIERRA A SU FARERO',
  'Pocos y en silencio', G_CRUZ,
  ['Anselmo Garmendia, farero de Altamar','durante cuarenta años, fue enterrado ayer','en San Pedro. Apenas una docena de','vecinos. Nadie de la Comandancia.','Del comisario Ibarra, ni rastro.'],
  'El club náutico renueva amarres', G_TOLDO,
  ['El Club Náutico de Altamar renovó el','sábado los cabos de amarre de las barcas','de sus socios en el muelle chico. «Una','cuestión de seguridad», explica el capitán','del puerto, Don Ernesto Olaso.'],
  [('CASINO DE ALTAMAR', ['Reservado para socios.','Discreción garantizada.']),
   ('CORDELERÍA BERASATEGUI', ['Cabos alquitranados, con su marca.'])],
  'ECOS DEL BARRIO',
  ['Dicen que el capitán del puerto juega fuerte','y pierde más fuerte todavía. Dicen. En','Altamar se dicen muchas cosas, y casi','todas en voz baja.'],
  'Viento del norte. Frío. Pleamar a las 10:20.')

BARCAS13 = [  # nombre, casco (arriba, abajo), hilo del cabo, cabo nuevo  (como en el día 2: la Gaviota es blanca entera y no tiene farol, solo el gancho; el verde lo lleva bajo el agua y se verá el día 20)
  ('Itsaso', '#e6e2d6', '#3a7a4a', 'rojo', True), ('Mari Carmen', '#e6e2d6', '#3a7a4a', 'azul', False),
  ('Esperanza', '#e6e2d6', '#3a7a4a', 'rojo', True), ('San Telmo', '#9ab0bc', '#3a5a6a', 'azul', False),
  ('Gaviota', '#f0ece0', '#e6e2d6', 'rojo', True), ('Arantzazu', '#8a5a40', '#6a3a2a', 'rojo', False)]
def muelle_chico():
    b = '<rect width="800" height="500" fill="#7a848c"/><g class="a-nube"><path d="M-80 70 q60 -30 120 0 q50 -24 100 4 H-80Z" fill="#8e98a0" opacity=".7"/><path d="M380 40 q50 -24 100 0 q40 -20 80 4 H380Z" fill="#8e98a0" opacity=".6"/></g>'
    b += '<path d="M0 150 L120 140 L200 150 L320 138 L800 150 V170 H0Z" fill="#4a545c"/>'  # la otra orilla
    b += '<rect y="170" width="800" height="200" fill="#3e4c58"/>'
    b += '<g class="a-ola"><path d="M-20 196' + ' q20 -5 40 0 q20 5 40 0'*11 + '" stroke="#7a8a96" stroke-width="1.6" fill="none"/><path d="M-20 250' + ' q20 -5 40 0 q20 5 40 0'*11 + '" stroke="#7a8a96" stroke-width="1.6" fill="none"/></g>'
    # caseta del capitán del puerto, a la izquierda
    b += '<rect x="20" y="210" width="150" height="160" fill="#4a3a2a"/><path d="M10 214 L95 176 L180 214Z" fill="#2a1d14"/><rect x="40" y="250" width="44" height="120" fill="#1a120c"/><rect x="104" y="250" width="46" height="40" fill="#c8c0a8" opacity=".6"/><text x="95" y="236" text-anchor="middle" font-family="Georgia" font-size="12" fill="#e8dcc0">CAPITANÍA</text>'
    # las barcas amarradas, cada una con su farol y su cabo hasta el noray
    for i, (n, c1, c2, hilo, nuevo) in enumerate(BARCAS13):
        x = 232 + i*100; y = 318 + (i % 2)*14
        b += f'<g class="a-bote" style="animation-delay:-{i*1.3:.1f}s"><path d="M{x-66} {y-20} Q{x-62} {y+22} {x-10} {y+26} Q{x+50} {y+24} {x+70} {y-26} Z" fill="{c2}"/><path d="M{x-66} {y-20} L{x+70} {y-26} L{x+68} {y-12} Q{x} {y-4} {x-65} {y-8}Z" fill="{c1}"/>'
        b += f'<path d="M{x-60} {y-22} L{x+66} {y-28}" stroke="#5a4024" stroke-width="3"/><path d="M{x+30} {y-26} v-44" stroke="#2a1d14" stroke-width="3"/>'
        b += (f'<rect x="{x+24}" y="{y-80}" width="13" height="15" rx="2" fill="#e8e2d0" stroke="#2a2622" stroke-width="1.5"/><path d="M{x+30} {y-80} v-5" stroke="#111" stroke-width="2"/>' if n != 'Gaviota'
              else f'<path d="M{x+30} {y-72} h9 v6" stroke="#2a2622" stroke-width="2" fill="none"/>')
        b += f'<text x="{x}" y="{y+8}" text-anchor="middle" font-family="Georgia" font-size="10" fill="{"#8a8780" if n == "Gaviota" else "#e8e4d8"}" opacity=".9">{n.upper()}</text></g>'
        b += f'<path d="M{x-62} {y-18} Q{x-60} {y+30} {x-48} 384" stroke="#8a7650" stroke-width="2.6" fill="none"/>'
    # el muelle de piedra, con sus norays
    b += '<rect y="380" width="800" height="120" fill="#4a4a4c"/><path d="M0 380 H800" stroke="#5e5e60" stroke-width="6"/>' + ''.join(f'<path d="M{x} 0 V500" stroke="#3a3a3c" stroke-width="2" transform="translate(0 0)" opacity="0"/>' for x in range(0))
    b += ''.join(f'<rect x="{232 + i*100 - 54}" y="376" width="12" height="14" rx="3" fill="#1a1a1c"/>' for i in range(6))
    # Olaso mira hacia el mar; cuando hablamos se gira hacia Candela
    b += f'<g class="om13" data-m="izq">{fig(PJ.olaso_pie(-1), 62, 372, 1.3, True, who="Olaso")}</g>'
    b += f'<g class="om13" data-m="der" style="display:none">{fig(PJ.olaso_pie(1), 62, 372, 1.3, who="Olaso")}</g>'
    # Candela: mira las barcas; cuando va a hablar con Olaso se acerca a él
    b += f'<g class="cand13" style="transition:transform 2.2s ease-in-out;transform-origin:470px 480px"><g class="cm13" data-m="der">{fig(CAND_PS, 470, 480, 1.3/1.6, who="Candela")}</g><g class="cm13" data-m="izq" style="display:none">{fig(CAND_PS, 470, 480, 1.3/1.6, True, who="Candela")}</g></g>'
    b += aitor_quieto(250, 470, .6)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .2, [(400,300,420,260,1)], [], tono=.12))
SVG['muelleChico'] = muelle_chico()

def reservado13():
    b = '<rect width="800" height="500" fill="#1e2a22"/>' + ''.join(f'<rect x="{x}" y="230" width="90" height="170" fill="#2a1d12" stroke="#1a120a" stroke-width="4"/>' for x in range(10, 800, 100))
    b += '<rect y="226" width="800" height="8" fill="#3a2614"/><rect y="400" width="800" height="100" fill="#1a120a"/>'
    b += '<rect x="560" y="80" width="90" height="120" fill="#2a1d12"/><rect x="568" y="88" width="74" height="104" fill="#46523e"/><text x="605" y="146" text-anchor="middle" font-family="Georgia" font-size="11" fill="#c8b890" opacity=".7">1898</text>'  # un cuadro
    # aparador con botellas a la derecha
    b += '<rect x="690" y="300" width="110" height="100" fill="#2a1a0c"/><path d="M700 300 v-30 h8 v30 M720 300 v-38 h8 v38 M740 300 v-26 h10 v26" fill="#3a5a3a" stroke="#1a2a1a" stroke-width="1"/>'
    # la mesa de tapete verde bajo la lámpara
    b += '<g class="a-lampara" style="transform-origin:400px 0"><path d="M400 0 V120" stroke="#111" stroke-width="2"/><path d="M360 150 L380 120 H420 L440 150Z" fill="#2a4a2a"/></g>'
    b += '<path d="M400 150 L250 420 H550Z" fill="#fff2c0" opacity=".06"/>'
    b += fig(PJ.crupier(1), 400, 420, 1.15, who='El crupier')
    b += '<ellipse cx="400" cy="372" rx="170" ry="34" fill="#2a1a0c"/><ellipse cx="400" cy="368" rx="160" ry="30" fill="#1e5a32"/><path d="M370 470 V398 M430 470 V398" stroke="#2a1a0c" stroke-width="10"/>'
    b += '<g fill="#efe6d0"><rect x="380" y="360" width="10" height="14" transform="rotate(-10 385 367)"/><rect x="398" y="362" width="10" height="14"/><rect x="414" y="360" width="10" height="14" transform="rotate(8 419 367)"/></g><ellipse cx="452" cy="366" rx="10" ry="3" fill="#b8963e"/><ellipse cx="452" cy="363" rx="10" ry="3" fill="#c8a64e"/>'
    b += fig(PJ.olaso(1), 236, 470, 1.15, who='Olaso')
    b += fig(PJ.sentado('#2e2018', True, True, True)(-1), 560, 470, 1.15, True, who='Un jugador')
    b += fig(PJ.inigo(1), 56, 488, 1.25, who='Íñigo Arrieta')
    b += aitor_quieto(150, 494, .62)
    b += fig(CAND_PS, 670, 490, 1.3/1.6, True, who='Candela')
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .55, [(400,330,280,170,1),(90,360,140,160,.7),(670,370,90,150,.8)], [(400,200,260,'warm',.4,0)], tono=.15))
SVG['reservado13'] = reservado13()

# ======================= DÍA 14: LA CASA DE EMPEÑOS =======================
G_OLAS = f'<g fill="none" stroke="{ink}" stroke-width="5"><path d="M20 62 q30 -24 60 0 t60 0 t60 0 t60 0"/><path d="M20 34 q30 -18 60 0 t60 0 t60 0 t60 0" stroke-width="3"/></g>'
G_RELOJ = f'<g fill="none" stroke="{ink}" stroke-width="5"><circle cx="143" cy="56" r="34"/><path d="M143 56 v-20 M143 56 l14 8"/><path d="M143 22 v-10 M136 12 h14"/></g>'
SVG['periodico14'] = diario('Miércoles, 14 de diciembre de 1927', 'TEMPORAL EN LA COSTA CANTÁBRICA',
  'Olas de seis metros en Altamar', G_OLAS,
  ['El temporal del noroeste azotó anoche','el puerto. Dos barcas se soltaron de sus','amarres y el agua llegó hasta el paseo.','No hubo que lamentar desgracias','personales.'],
  'El club suspende las salidas', G_RELOJ,
  ['El Club Náutico de Altamar suspende','todas las salidas de recreo hasta que','amaine. Los socios han sido avisados por','el capitán del puerto, Don Ernesto','Olaso.'],
  [('CASA ZUBELDIA', ['Préstamos con discreción.','El Monte, junto a la iglesia.']),
   ('RELOJERÍA ALBISU', ['Se reparan relojes de bolsillo.'])],
  'ECOS DEL BARRIO',
  ['El joven Arrieta, recién salido del','calabozo, fue visto ayer en el casino. Hay','quien dice que la libertad le ha sentado','bien al bolsillo… o mal.'],
  'Temporal. Lluvia. Pleamar a las 11:05.')

def tienda14():
    b = '<rect width="800" height="500" fill="#2a2016"/>' + ''.join(f'<path d="M{x} 0 V420" stroke="#221a12" stroke-width="2"/>' for x in range(0, 800, 40))
    b += '<rect y="420" width="800" height="80" fill="#3a2a1a"/>' + ''.join(f'<path d="M0 {y} H800" stroke="#2a1e12" stroke-width="2"/>' for y in (440, 466, 492))
    # estanterías: relojes, un violín, un loro disecado, tarros…
    b += '<rect x="20" y="60" width="300" height="360" fill="#1e150c"/>' + ''.join(f'<rect x="20" y="{y}" width="300" height="8" fill="#4a3420"/>' for y in (140, 220, 300, 380))
    b += ''.join(f'<circle cx="{x}" cy="122" r="13" fill="#d8ccb0" stroke="#8a6a3a" stroke-width="3"/><path d="M{x} 122 v-8 M{x} 122 l6 3" stroke="#222" stroke-width="1.5"/>' for x in (60, 100))
    # un reloj de péndulo pequeño, en marcha
    b += '<rect x="126" y="64" width="34" height="72" rx="3" fill="#5a3a1e"/><circle cx="143" cy="82" r="11" fill="#e8dcc0"/><path d="M143 82 v-7 M143 82 l5 2" stroke="#222" stroke-width="1.4"/><g class="a-pendulo" style="transform-origin:143px 96px"><path d="M143 96 v28" stroke="#c9a24a" stroke-width="1.5"/><circle cx="143" cy="126" r="4" fill="#c9a24a"/></g>'
    b += '<path d="M200 200 q-12 -30 6 -56 q18 26 6 56z" fill="#8a4a1e"/><path d="M206 144 v-30" stroke="#3a2010" stroke-width="3"/>'
    b += '<g transform="translate(270 212)"><ellipse cx="0" cy="-20" rx="10" ry="16" fill="#3a8a4a"/><circle cx="4" cy="-38" r="7" fill="#c84a2a"/><path d="M10 -38 l6 3 -6 2z" fill="#e8c060"/><path d="M-4 -6 l-6 10 M4 -6 l4 10" stroke="#3a3a3a" stroke-width="2"/></g>'
    b += ''.join(f'<rect x="{x}" y="{296-h}" width="22" height="{h}" rx="3" fill="{c}" opacity=".8"/>' for x, h, c in ((40,40,'#5a7a6a'),(70,30,'#8a6a4a'),(100,46,'#4a5a7a'),(240,36,'#7a4a3a'),(280,28,'#6a6a4a')))
    # el reloj de bolsillo (para Aitor) y el espejito de mano
    b += '<rect x="200" y="350" width="60" height="30" fill="#5a3a20"/>'
    b += '<g class="espejoEst"><ellipse cx="96" cy="380" rx="14" ry="2.5" fill="#000" opacity=".45"/><g transform="translate(92 380) rotate(-9)"><rect x="-3" y="-12" width="6" height="12" fill="#8a6a3a"/><ellipse cy="-32" rx="16" ry="20" fill="#a8b8bc" stroke="#8a6a3a" stroke-width="4"/></g></g>'
    # la caja fuerte, entreabierta, con el sobre lacrado
    b += '<rect x="660" y="150" width="120" height="150" rx="6" fill="#2a2e30"/><rect x="672" y="162" width="96" height="126" fill="#121416"/><g class="sobreCaja"><rect x="690" y="236" width="44" height="30" fill="#e2d6b8"/><circle cx="712" cy="251" r="6" fill="#a01a14"/></g>'
    b += '<g class="cajaAb"><path d="M660 152 L620 140 V312 L660 300Z" fill="#3a3e40"/><circle cx="634" cy="226" r="8" fill="#8a8a8a"/></g>'
    # la puerta cerrada (se ve cuando Zubeldia cierra la caja)
    b += '<g class="cajaCe" style="display:none"><rect x="666" y="156" width="108" height="138" rx="4" fill="#3a3e40"/><circle cx="720" cy="225" r="16" fill="#5a5e60"/><circle cx="720" cy="225" r="10" fill="#8a8a8a"/><path d="M720 225 l7 -5" stroke="#2a2a2a" stroke-width="2.5"/><rect x="748" y="210" width="10" height="30" rx="3" fill="#6a6e70"/></g>'
    # Zubeldia, sentado detrás del mostrador
    b += fig(PJ.zubeldia(1), 650, 450, 1.25, True, who='Zubeldia')
    b += '<rect x="400" y="372" width="400" height="60" fill="#4a3018"/><rect x="396" y="364" width="404" height="12" fill="#6a4426"/><path d="M420 384 h360 M420 420 h360" stroke="#3a2412" stroke-width="3"/>'
    b += '<g transform="translate(478 366)"><rect x="-24" y="-6" width="48" height="8" fill="#2a1a0c"/><rect x="-22" y="-9" width="44" height="5" fill="#e6dcc2"/>' + ''.join(f'<path d="M{-18+k*6} -9v5" stroke="#a89a7a" stroke-width=".7"/>' for k in range(7)) + '</g>'  # el talonario, en el mostrador
    b += '<g transform="translate(574 358)"><path d="M-26 6 L0 -2 L26 6 L26 9 L0 3 L-26 9Z" fill="#e2d8bc"/></g><path d="M610 364 v-16 h4 v16" fill="#2a2a2a"/>'
    b += '<g transform="translate(760 364)"><path d="M-8 0 h16 l-3 -11 h-10z" fill="#8a6a3a"/><path class="a-parpadeo" d="M0 -15 q-3 -7 0 -14 q3 7 0 14z" fill="#ffd070"/></g>'
    # (día 21) Aitor detrás de Candela, sin el reloj, leyendo por encima de su hombro
    b += '<g class="aitC21" style="display:none">' + aitor_quieto(372, 482, .64) + '</g>'
    b += fig(CAND_PSM, 450, 488, 1.3/1.6, who='Candela')
    b += f'<g class="aitR14"><g transform="translate({2*230} 0) scale(-1 1)">{aitor_reloj(230, 494, .62)}</g></g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .45, [(520,300,300,200,1),(160,240,200,220,.8),(720,240,100,100,.6)], [(560,200,260,'warm',.35,0),(760,340,80,'warm',.3,0)], tono=.12))
SVG['tienda14'] = tienda14()

LIBRO14 = [('27-XI', '11:30', 'M. Echeverría', 'máquina de coser', '60 pts'),
           ('28-XI', '18:15', 'E. Olaso', 'gemelos de oro', '150 pts'),
           ('29-XI', '9:40', 'Vda. de Lasa', 'alianza', '40 pts'),
           ('29-XI', '21:00', 'DEPÓSITO · D. J. Arrieta', 'sobre lacrado · no entregar sino a quien él diga', '—'),
           ('30-XI', '2:10', 'I. Arrieta', 'collar de perlas y pendientes · resg. nº 417', '4.000 pts'),
           ('2-XII', '17:20', 'B. Goñi', 'mantón de Manila', '25 pts')]
def libro14():
    b = '<rect width="800" height="500" fill="#1a120a"/>' + ''.join(f'<path d="M0 {y}q400 6 800 0" stroke="#120c06" stroke-width="2" fill="none"/>' for y in range(0, 500, 24))
    b += '<path d="M90 60 Q250 44 400 70 Q550 44 710 60 L716 450 Q550 432 400 456 Q250 432 84 450Z" fill="#000" opacity=".45" transform="translate(8 8)"/>'
    b += '<path d="M90 60 Q250 44 400 70 V456 Q250 432 84 450Z" fill="#e6dcc0"/><path d="M400 70 Q550 44 710 60 L716 450 Q550 432 400 456Z" fill="#e2d6b8"/><path d="M400 70 V456" stroke="#a89a78" stroke-width="3"/>'
    b += ''.join(f'<path d="M110 {y} H690" stroke="#c8b890" stroke-width="1"/>' for y in range(120, 440, 52))
    # lo que hay escrito: en letra de espejo (cada renglón acaba a la derecha, en x=680)
    g = '<g transform="translate(800 0) scale(-1 1)">'
    for k, (fe, h, n, o, p) in enumerate(LIBRO14):
        y = 110 + k*52
        g += f'<text x="120" y="{y}" font-family="Georgia" font-style="italic" font-size="8" fill="#2a2a4a">{fe} · {h} · {n}</text>'
        g += f'<text x="130" y="{y+12}" font-family="Georgia" font-style="italic" font-size="7" fill="#3a3a5a">{o} · {p}</text>'
    b += g + '</g>'
    # el espejito, puesto de pie sobre el libro: en él se ve reflejado (dado la vuelta) lo que queda a su izquierda,
    # así que la letra de espejo se lee del derecho. La imagen reflejada es el libro desplazado 2·x-800.
    b += '<defs><clipPath id="espC"><ellipse class="espClip" cx="748" cy="438" rx="30" ry="44"/></clipPath></defs>'
    b += '<g class="reflejo" style="display:none"><g clip-path="url(#espC)"><rect width="800" height="500" fill="#cfd6d8"/><g class="espRef" transform="translate(600 0)">'
    b += ''.join(f'<path d="M110 {y} H690" stroke="#aab4b8" stroke-width="1"/>' for y in range(120, 440, 52))
    for k, (fe, h, n, o, p) in enumerate(LIBRO14):
        y = 110 + k*52
        b += f'<g class="r14" data-k="{k}"><text x="120" y="{y}" font-family="Georgia" font-style="italic" font-size="8" fill="#2a2a4a">{fe} · {h} · {n}</text>'
        b += f'<text x="130" y="{y+12}" font-family="Georgia" font-style="italic" font-size="7" fill="#3a3a5a">{o} · {p}</text></g>'
    b += '</g><rect width="800" height="500" fill="#9ab8c8" opacity=".18"/><path class="espBrillo" d="M770 418 l-24 36" stroke="#fff" stroke-width="5" opacity=".35"/></g>'
    b += '<g class="espMarco" transform="translate(748 438)"><path d="M-7 44 Q-9 72 -6 94 Q0 100 6 94 Q9 72 7 44Z" fill="#9a8a62" stroke="#5a4a2a" stroke-width="1.5"/><circle cx="0" cy="70" r="4.5" fill="#b8a878" stroke="#5a4a2a"/><ellipse cx="0" cy="98" rx="7" ry="5" fill="#b8a878" stroke="#5a4a2a"/><ellipse rx="30" ry="44" fill="none" stroke="#9a8a62" stroke-width="9"/><ellipse rx="30" ry="44" fill="none" stroke="#c8b888" stroke-width="2"/><g fill="#b8a878" stroke="#5a4a2a" stroke-width=".8"><circle cx="35.8" cy="0.0" r="3.2"/><circle cx="33.7" cy="17.3" r="3.2"/><circle cx="27.5" cy="32.5" r="3.2"/><circle cx="17.9" cy="43.8" r="3.2"/><circle cx="6.2" cy="49.8" r="3.2"/><circle cx="-6.2" cy="49.8" r="3.2"/><circle cx="-17.9" cy="43.8" r="3.2"/><circle cx="-27.5" cy="32.5" r="3.2"/><circle cx="-33.7" cy="17.3" r="3.2"/><circle cx="-35.8" cy="0.0" r="3.2"/><circle cx="-33.7" cy="-17.3" r="3.2"/><circle cx="-27.5" cy="-32.5" r="3.2"/><circle cx="-17.9" cy="-43.8" r="3.2"/><circle cx="-6.2" cy="-49.8" r="3.2"/><circle cx="6.2" cy="-49.8" r="3.2"/><circle cx="17.9" cy="-43.8" r="3.2"/><circle cx="27.5" cy="-32.5" r="3.2"/><circle cx="33.7" cy="-17.3" r="3.2"/></g><path d="M-12 -50 Q-7 -64 0 -58 Q7 -64 12 -50 Q5 -54 0 -50 Q-5 -54 -12 -50Z" fill="#b8a878" stroke="#5a4a2a"/><path d="M-38 -6 q-9 -8 -3 -16 M38 -6 q9 -8 3 -16" stroke="#9a8a62" stroke-width="3" fill="none"/></g></g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .35, [(400,250,360,260,1)], [(400,-40,420,'warm',.3,0)], tono=.05))
SVG['libro14'] = libro14()

# ======================= DÍA 15: EL CUCO DE LA CALLE DEL FAROL =======================
G_CUNA = f'<g fill="none" stroke="{ink}" stroke-width="5"><path d="M80 40 Q130 92 180 40"/><path d="M80 40 H180"/><path d="M98 72 L90 86 M162 72 L170 86"/><circle cx="130" cy="28" r="9"/></g>'
SVG['periodico15'] = diario('Jueves, 15 de diciembre de 1927', 'AMAINA EL TEMPORAL',
  'El puerto vuelve a la calma', G_OLAS,
  ['Tras tres días de mar gruesa, las barcas','vuelven a salir. El capitán del puerto,','Don Ernesto Olaso, levanta la prohibición','de navegar a las embarcaciones de','recreo del Club Náutico.'],
  'Un niño en la calle del Farol', G_CUNA,
  ['Nació la noche del 30 de noviembre, la','misma del suceso del faro. Lo trajo al','mundo el doctor Salazar, «que llegó','puntual como un reloj», según la','comadrona, Doña Engracia.'],
  [('DOÑA ENGRACIA', ['Comadrona. Calle del Farol, 7.','A cualquier hora.']),
   ('RELOJERÍA ALBISU', ['Relojes de cuco de la Selva Negra.'])],
  'ECOS DEL BARRIO',
  ['El doctor Salazar no da abasto: partos,','muertos y el dispensario del puerto. Hay','quien dice que no duerme. Hay quien dice','que no le hace falta.'],
  'Nubes y claros. Mar en calma. Pleamar a las 12:30.')

def casa_parto():
    b = '<rect width="800" height="500" fill="#3a2e24"/>' + ''.join(f'<path d="M{x} 0 V410" stroke="#32271e" stroke-width="2"/>' for x in range(0, 800, 34))
    b += '<rect y="410" width="800" height="90" fill="#2a1e14"/>' + ''.join(f'<path d="M0 {y} H800" stroke="#20160e" stroke-width="2"/>' for y in (430, 458, 486))
    # ventana pequeña con cortina
    b += '<rect x="560" y="80" width="110" height="130" fill="#6a7a86"/><path d="M615 80 V210 M560 145 H670" stroke="#2a1e14" stroke-width="6"/><path d="M552 76 q30 40 10 140 h-14z" fill="#8a3a2a" opacity=".85"/><rect x="548" y="70" width="134" height="10" fill="#2a1e14"/>'
    # el reloj de cuco, parado
    b += ('<g transform="translate(330 110)"><path d="M-46 0 L0 -38 L46 0Z" fill="#4a2e18"/><path d="M-52 2 L0 -44 L52 2" stroke="#2a1a0c" stroke-width="6" fill="none"/>'
          '<rect x="-38" y="0" width="76" height="86" fill="#5a3a20"/><rect x="-10" y="-22" width="20" height="16" fill="#2a1a0c"/>'
          '<circle cy="44" r="24" fill="#e8dcc0" stroke="#3a2412" stroke-width="3"/><path d="M0 44 v-16 M0 44 l11 4" stroke="#1a1a1a" stroke-width="2.4"/>'
          '<path d="M-30 86 l-6 20 h72 l-6 -20" fill="#4a2e18"/><path d="M-14 106 V230 M14 106 V200" stroke="#8a7a5a" stroke-width="1.6"/>'
          '<path d="M-20 230 q6 -26 12 0 q-6 16 -12 0z M8 200 q6 -26 12 0 q-6 16 -12 0z" fill="#6a4a24"/><g class="pendCuco15" style="transform-origin:0px 106px"><path d="M0 106 V180" stroke="#8a6a3a" stroke-width="2"/><circle cy="186" r="9" fill="#a8823e"/></g></g>')
    # la cama con la madre y el niño
    b += '<rect x="420" y="330" width="330" height="80" fill="#4a3220"/><rect x="410" y="290" width="14" height="120" fill="#3a2414"/><rect x="740" y="300" width="14" height="110" fill="#3a2414"/>'
    b += '<path d="M430 340 Q520 300 640 318 Q720 322 740 340 V372 H430Z" fill="#d8d0c0"/><path d="M470 330 Q560 304 660 320" stroke="#c0b8a8" stroke-width="3" fill="none"/>'
    b += '<ellipse cx="452" cy="322" rx="30" ry="14" fill="#efe9dc"/><circle cx="466" cy="314" r="12" fill="#e0b494"/><path d="M454 306 q8 -10 20 -2 q-8 2 -12 10z" fill="#3a2418"/><path d="M470 312 l2 2" stroke="#3a2418" stroke-width="1.5"/>'
    b += '<ellipse cx="500" cy="322" rx="16" ry="10" fill="#f2ede2"/><circle cx="492" cy="320" r="6" fill="#e8c0a0"/>'
    # cuna junto a la cama
    b += '<path d="M330 380 Q370 420 410 380 Z" fill="#6a4a2a"/><path d="M336 420 l-6 12 M404 420 l6 12" stroke="#4a2e18" stroke-width="4"/>'
    b += fig(PJ.engracia(-1), 540, 470, 1.25, True, who='Doña Engracia')
    b += fig(CAND_PSM, 150, 488, 1.3/1.6, who='Candela')
    b += aitor_quieto(250, 494, .62)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .35, [(615,145,150,150,1),(470,330,240,140,.9),(330,170,120,140,.8),(200,380,200,160,.7)], [(615,145,180,'cold',.25,0),(470,330,180,'warm',.2,0)], tono=.1))
SVG['casaParto'] = casa_parto()

def _rueda(r, dientes, color='#b8963e'):
    # una rueda con tantos dientes como su número (el número es el de dientes)
    n = dientes; pts = []
    for k in range(n):
        a0 = 2*math.pi*k/n; w = math.pi/n
        for a, rr in ((a0 - w*.55, r-5), (a0 - w*.3, r), (a0 + w*.3, r), (a0 + w*.55, r-5)):
            pts.append((rr*math.cos(a), rr*math.sin(a)))
    d = 'M' + ' L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'
    radios = ''.join(f'<path d="M0 0 L{(r-12)*math.cos(a):.1f} {(r-12)*math.sin(a):.1f}" stroke="#6a4a1a" stroke-width="4"/>' for a in (0, 2.1, 4.2))
    return f'<path d="{d}" fill="{color}" stroke="#5a4018" stroke-width="1.2"/><circle r="{r-11:.1f}" fill="none" stroke="#7a5a24" stroke-width="2.5"/>{radios}<circle r="5" fill="#3a2a14"/><text y="{-r*.42:.0f}" text-anchor="middle" font-family="Georgia" font-size="11" font-weight="bold" fill="#3a2a10">{dientes}</text>'
import math
CUCO_S = 1.7
CUCO_EJES = {'M': (0, 0), 'A': (50, 0), 'B': (95.3, 8.0), 'L': (81.3, -33.7), 'H': (133.4, -9.8)}
CUCO_O = (170, 215)
CUCO_PIEZAS = [16, 20, 22, 26, 28]  # la lata de repuestos
# en la bandeja, cada rueda a su tamaño de verdad, una al lado de otra
CUCO_BANDEJA = []
_x = 18
for _r in CUCO_PIEZAS:
    _x += _r*1.7; CUCO_BANDEJA.append((round(_x, 1), 437)); _x += _r*1.7 + 6
def cuco15():
    S = CUCO_S; ox, oy = CUCO_O
    P = lambda k: (ox + CUCO_EJES[k][0]*S, oy + CUCO_EJES[k][1]*S)
    b = '<rect width="800" height="500" fill="#2a1c10"/>' + ''.join(f'<path d="M{x} 0 V500" stroke="#24180e" stroke-width="3"/>' for x in range(0, 800, 40))
    b += '<rect x="60" y="40" width="640" height="326" rx="8" fill="#3a2614" stroke="#1a1008" stroke-width="6"/>'
    # pesas y cadenas a la izquierda; el péndulo con su regulador a la derecha
    b += '<path d="M90 70 V250 M110 70 V200" stroke="#8a7a5a" stroke-width="2" stroke-dasharray="4 3"/><path d="M80 250 q10 -40 20 0 q-10 26 -20 0z M100 200 q10 -40 20 0 q-10 26 -20 0z" fill="#6a4a24"/>'
    b += '<g class="pendulo15"><path d="M600 80 V320" stroke="#8a6a3a" stroke-width="3"/><circle cx="600" cy="330" r="22" fill="#a8823e"/></g>'
    # la esfera vista por detrás: el eje de las agujas atraviesa la tabla
    hx, hy = P('H')
    b += f'<circle cx="{hx}" cy="{hy}" r="46" fill="#2e1e10" stroke="#1a1008" stroke-width="3"/><g class="aguja15" style="transform-origin:{hx}px {hy}px"><path d="M{hx} {hy} V{hy-52}" stroke="#1a1a1a" stroke-width="5" stroke-linecap="round"/></g>'
    # los ejes (pasadores de latón)
    for k in CUCO_EJES:
        x, y = P(k)
        b += f'<circle class="eje15" data-k="{k}" cx="{x:.1f}" cy="{y:.1f}" r="7" fill="#c8a050" stroke="#5a4018" stroke-width="2"/>'
    # la rueda de la pesa, fija
    mx, my = P('M')
    b += f'<g class="rueda15 fija" data-i="M" transform="translate({mx:.1f} {my:.1f})"><g class="giro15">{_rueda(30*S, 30, "#9a7a3a")}</g></g>'
    # las ruedas que siguen en su sitio (la 18 y la 24 de las agujas)
    for k, r in (('B', 18), ('H', 24)):
        x, y = P(k)
        b += f'<g class="rueda15 fija" data-i="{k}" transform="translate({x:.1f} {y:.1f})"><g class="giro15">{_rueda(r*S, r, "#a8883e")}</g></g>'
    # la etiqueta de Albisu, pegada por dentro de la tapa
    b += '<g transform="translate(470 70) rotate(2)"><rect width="96" height="62" fill="#e2d6b4"/><text x="48" y="14" text-anchor="middle" font-family="Georgia" font-size="9" fill="#3a2a14">ALBISU</text><path d="M14 30 h20 M40 40 h40 M16 50 h30" stroke="#6a5a3a" stroke-width="2"/><ellipse cx="62" cy="34" rx="16" ry="9" fill="#a8946a" opacity=".5"/></g>'
    # la bandeja: la lata de repuestos de Doña Engracia
    b += '<rect x="10" y="378" width="780" height="118" rx="6" fill="#1e140a" stroke="#4a3418" stroke-width="3"/>'
    for i, r in enumerate(CUCO_PIEZAS):
        x, y = CUCO_BANDEJA[i]
        b += f'<g class="rueda15" data-i="{i}" data-r="{r}" transform="translate({x} {y})"><g class="giro15">{_rueda(r*S, r)}</g></g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .2, [(400,250,420,300,1)], [(330,200,320,'warm',.25,0)], tono=.06))
SVG['cuco15'] = cuco15()

# ======================= DÍA 16: LA CONSERVERA Y LA CRIPTA =======================
G_LATA = f'<g fill="none" stroke="{ink}" stroke-width="5"><ellipse cx="130" cy="24" rx="44" ry="10"/><path d="M86 24 V82 M174 24 V82"/><path d="M86 82 Q130 102 174 82"/><path d="M98 50 h64" stroke-width="3"/></g>'
G_CIPRES = f'<g fill="none" stroke="{ink}" stroke-width="5"><path d="M80 96 Q70 50 84 14 Q98 50 88 96Z"/><path d="M150 96 V40 h40 V96"/><path d="M162 56 h16 M170 48 v20"/></g>'
SVG['periodico16'] = diario('Viernes, 16 de diciembre de 1927', 'LA CONSERVERA ARRIETA VUELVE AL TRABAJO',
  'Doña Leonor, al frente', G_LATA,
  ['La viuda de Don Julián Arrieta ha tomado','las riendas de la fábrica. «Las obreras','tienen que comer», declaró, de riguroso','luto. Los envíos a Francia, por ahora,','quedan suspendidos.'],
  'Un sepulturero con memoria', G_CIPRES,
  ['El viejo Juanito, sepulturero de Altamar','desde hace cuarenta años, asegura conocer','«todas las visitas del cementerio, de día','y de noche». El camposanto se asoma a las','rocas del faro.'],
  [('CONSERVAS ARRIETA', ['Bonito del Norte. Calidad superior.']),
   ('MARMOLERÍA GOÑI', ['Lápidas y cruces. Encargos rápidos.'])],
  'ECOS DEL BARRIO',
  ['Doña Leonor no falta un día al cementerio.','Hay quien lo llama devoción. Hay quien','lo llama remordimiento. En Altamar, a todo','se le pone nombre.'],
  'Niebla por la mañana. Pleamar a las 2:10.')

LATAS16 = 12
def oficina16():
    return oficina(True)
SVG['oficina16'] = oficina16()

RUEDA_EXT = ['EN PUERTO', 'DEVUELTO', 'GETARIA', 'BAYONA', 'SAN JUAN', 'BIARRITZ', 'ENTREGA DE M.', 'PASAIA']
RUEDA_INT = ['✶◆✶', '◆◆✶', '✶✶◆', '◆✶◆', '✶✶✶', '◆◆◆', '✶◆◆', '◆✶✶']
def rueda16():
    b = '<rect width="800" height="500" fill="#2a1c10"/>' + ''.join(f'<path d="M0 {y}q400 6 800 0" stroke="#24180e" stroke-width="2" fill="none"/>' for y in range(0, 500, 24))
    cx, cy = 330, 250
    b += f'<circle cx="{cx}" cy="{cy}" r="210" fill="#000" opacity=".4" transform="translate(6 8)"/><circle cx="{cx}" cy="{cy}" r="210" fill="#b8963e" stroke="#5a4018" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="200" fill="#c8a64e"/>'
    for k, n in enumerate(RUEDA_EXT):
        a = k*45 - 90
        b += f'<path d="M{cx} {cy} L{cx+200*math.cos(math.radians(a-22.5)):.1f} {cy+200*math.sin(math.radians(a-22.5)):.1f}" stroke="#7a5a24" stroke-width="2"/>'
        b += f'<text transform="translate({cx+168*math.cos(math.radians(a)):.1f} {cy+168*math.sin(math.radians(a)):.1f}) rotate({a+90})" text-anchor="middle" font-family="Georgia" font-size="13" font-weight="bold" fill="#3a2410">{n}</text>'
    b += f'<g class="disco16" style="transform-origin:{cx}px {cy}px;transition:transform .4s"><circle cx="{cx}" cy="{cy}" r="138" fill="#a8823e" stroke="#5a4018" stroke-width="3"/>'
    for k, s in enumerate(RUEDA_INT):
        a = k*45 - 90
        b += f'<path d="M{cx} {cy} L{cx+138*math.cos(math.radians(a-22.5)):.1f} {cy+138*math.sin(math.radians(a-22.5)):.1f}" stroke="#6a4a1a" stroke-width="1.5"/>'
        b += f'<text transform="translate({cx+108*math.cos(math.radians(a)):.1f} {cy+108*math.sin(math.radians(a)):.1f}) rotate({a+90})" text-anchor="middle" font-family="Georgia" font-size="18" fill="#2a1a0a">{s}</text>'
        b += f'<text transform="translate({cx+74*math.cos(math.radians(a)):.1f} {cy+74*math.sin(math.radians(a)):.1f}) rotate({a+90})" text-anchor="middle" font-family="Georgia" font-size="12" fill="#4a3010">{k+1}</text>'
    b += f'</g><circle cx="{cx}" cy="{cy}" r="46" fill="#8a6a2e" stroke="#5a4018" stroke-width="3"/><text x="{cx}" y="{cy-6}" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="8.5" fill="#efe2b8">el día que</text><text x="{cx}" y="{cy+6}" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="8.5" fill="#efe2b8">zarpa la</text><text x="{cx}" y="{cy+18}" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="8.5" fill="#efe2b8">Esperanza</text>'
    b += f'<path d="M{cx} {cy-214} l-9 -16 h18z" fill="#a01a14"/>'
    # el libro de envíos al lado
    b += '<g transform="rotate(3 650 250)"><rect x="560" y="150" width="190" height="200" fill="#e8dcc0"/><text x="655" y="176" text-anchor="middle" font-family="Georgia" font-size="12" fill="#2a1d10">ENVÍOS</text>'
    for k, t in enumerate(['12-XI  ✶◆✶  40', '19-XI  ◆◆✶  38', '26-XI  ✶✶◆  44', '30-XI  ◆✶◆  —']):
        b += f'<text x="580" y="{214+k*34}" font-family="Georgia" font-size="16" fill="#2a1d10">{t}</text>'
    b += '</g><rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .2, [(400,250,440,300,1)], [(330,200,320,'warm',.25,0)], tono=.06))
SVG['rueda16'] = rueda16()

def cripta16():  # el camposanto junto al acantilado, en siluetas, de noche
    b='<defs><linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070e"/><stop offset=".55" stop-color="#14203a"/><stop offset="1" stop-color="#22304a"/></linearGradient>'
    b+='<linearGradient id="marN" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a2840"/><stop offset="1" stop-color="#080c16"/></linearGradient>'
    b+='<radialGradient id="lunaG"><stop offset="0" stop-color="#f4f0dc" stop-opacity=".9"/><stop offset=".25" stop-color="#c8d0e0" stop-opacity=".35"/><stop offset="1" stop-color="#c8d0e0" stop-opacity="0"/></radialGradient>'
    b+='<radialGradient id="farolG"><stop offset="0" stop-color="#ffd890" stop-opacity=".75"/><stop offset=".35" stop-color="#ffb060" stop-opacity=".28"/><stop offset="1" stop-color="#ff9040" stop-opacity="0"/></radialGradient>'
    b+='<filter id="silu" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 .02  0 0 0 0 .024  0 0 0 0 .035  0 0 0 1 0"/></filter></defs>'
    b+='<rect width="800" height="500" fill="url(#cielo)"/>'
    b+=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dfe4f0" opacity="{o}"/>' for x,y,r,o in ((60,40,1,.7),(140,90,.8,.5),(250,30,1.1,.8),(330,70,.7,.5),(470,24,.9,.6),(560,80,.8,.5),(700,40,1,.7),(760,110,.7,.4),(420,120,.6,.4)))
    # luna
    b+='<circle cx="230" cy="110" r="90" fill="url(#lunaG)"/><circle cx="230" cy="110" r="22" fill="#f2eedc"/><circle cx="224" cy="104" r="4" fill="#d8d4c0"/><circle cx="238" cy="116" r="3" fill="#d8d4c0"/>'
    # mar en calma con el reflejo de la luna
    b+='<rect y="230" width="800" height="120" fill="url(#marN)"/>'
    b+=''.join(f'<path d="M{230-w} {y} h{2*w}" stroke="#e8e4cc" stroke-width="2" opacity="{o}"/>' for w,y,o in ((10,238,.8),(16,246,.7),(8,254,.6),(20,262,.5),(12,272,.45),(26,284,.35),(14,298,.3),(30,314,.22)))
    b+='<g class="a-ola">'+''.join(f'<path d="M{x} {y} q14 -2 28 0" stroke="#4a5a74" stroke-width="1" fill="none" opacity=".6"/>' for x,y in ((420,250),(560,262),(120,270),(660,290),(340,300),(80,320)))+'</g>'
    # el cabo del faro, a la derecha, con el faro
    b+='<path d="M540 252 Q620 236 680 232 L800 226 V300 H520Z" fill="#06080c"/>'
    b+='<path d="M692 232 L698 150 H714 L720 232Z" fill="#0a0c12"/><rect x="694" y="138" width="24" height="14" fill="#0a0c12"/><path d="M692 138 L706 126 L720 138Z" fill="#0a0c12"/><circle cx="706" cy="145" r="4" fill="#fff4c8"/>'
    b+='<defs><linearGradient id="cbL" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fffbcd" stop-opacity=".75"/><stop offset=".6" stop-color="#fffbcd" stop-opacity=".18"/><stop offset="1" stop-color="#fffbcd" stop-opacity="0"/></linearGradient><linearGradient id="cbR" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fffbcd" stop-opacity=".75"/><stop offset=".6" stop-color="#fffbcd" stop-opacity=".18"/><stop offset="1" stop-color="#fffbcd" stop-opacity="0"/></linearGradient></defs><g class="a-giro" style="transform-origin:706px 145px"><path d="M706 145 L120 100 L120 190Z" fill="url(#cbL)" opacity=".7"/><path d="M706 145 L1300 100 L1300 190Z" fill="url(#cbR)" opacity=".7"/></g><circle cx="706" cy="145" r="16" fill="#fffbcd" opacity=".45"/>'
    # el acantilado y el camposanto
    b+='<path d="M0 330 Q160 314 300 326 Q460 338 600 318 Q700 306 800 314 V500 H0Z" fill="#0b0e14"/><path d="M0 330 Q160 314 300 326 Q460 338 600 318 Q700 306 800 314" stroke="#3a4a60" stroke-width="1.5" fill="none" opacity=".6"/>'
    # tapia baja con la verja al fondo
    b+='<path d="M0 352 H800" stroke="#11151c" stroke-width="10"/>'+''.join(f'<path d="M{x} 352 V330 l3 -6 l3 6 V352" fill="#11151c" stroke="#11151c" stroke-width="2"/>' for x in range(10,800,22))
    # lápidas: rectas, rotas, torcidas y cruces
    def lap(x,y,w,h,rot=0,rota=False,cruz=False):
        if cruz: g=f'<path d="M{x} {y} v-{h} M{x-w/2} {y-h*.7} h{w}" stroke="#252c3a" stroke-width="7"/>'
        elif rota: g=f'<path d="M{x-w/2} {y} V{y-h*.55} L{x-w*.1} {y-h*.7} L{x+w*.2} {y-h*.5} L{x+w/2} {y-h*.62} V{y}Z" fill="#252c3a"/>'
        else: g=f'<path d="M{x-w/2} {y} V{y-h+w/2} A{w/2} {w/2} 0 0 1 {x+w/2} {y-h+w/2} V{y}Z" fill="#252c3a"/>'
        return f'<g transform="rotate({rot} {x} {y})">{g}<path d="M{x-w/2+2} {y-h+w/2} A{w/2-2} {w/2-2} 0 0 1 {x+w/2-2} {y-h+w/2}" stroke="#8a96aa" stroke-width="1.5" fill="none" opacity="{0 if (rota or cruz) else .7}"/></g>'
    for a in ((60,410,34,70,-6),(130,392,26,52,0,False,True),(470,404,30,60,9),(530,400,28,48,0,True),(600,430,36,80,-4),(740,440,32,64,7,False,True),(690,412,24,40,0,True)):
        b+=lap(*a)
    # la tumba pequeña, delante, con la inscripción iluminada por los faroles
    b+='<path d="M330 470 V420 Q360 396 390 420 V470Z" fill="#2a2a30"/><path d="M330 420 Q360 396 390 420" stroke="#6a6a72" stroke-width="2" fill="none"/>'
    b+='<text x="360" y="434" text-anchor="middle" font-family="Georgia" font-size="5.6" fill="#d8ccb0">IGNACIO</text><text x="360" y="442" text-anchor="middle" font-family="Georgia" font-size="5" fill="#d8ccb0">ARRIETA ECHEVERRÍA</text><text x="360" y="451" text-anchor="middle" font-family="Georgia" font-size="5" fill="#d8ccb0">30-XI-1907</text><text x="360" y="459" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="4.6" fill="#d8ccb0">Un día de vida</text>'
    b+='<g><path d="M378 470 q2 -8 8 -6 q6 0 6 6z" fill="#e8e0c8"/><path d="M384 464 v-8" stroke="#e8e0c8" stroke-width="4"/></g>'
    b+='<path d="M340 470 q-4 -12 2 -18 M350 470 q2 -14 -4 -18" stroke="#3a2a20" stroke-width="1.6" fill="none"/>'
    # los resplandores de los faroles y de la luna sobre la escena
    b+='<rect width="800" height="500" fill="#000" opacity=".25"/>'
    b+='<circle cx="285" cy="393" r="120" fill="url(#farolG)"/><circle cx="452" cy="398" r="110" fill="url(#farolG)"/>'
    # las siluetas: Aitor con su farol, Candela agachada mirando la lápida, el sepulturero con el suyo
    aitor=f'<g filter="url(#silu)">{aitor_farol(250,490,.62)}</g>'
    b+=aitor+'<path d="M285 376 v8" stroke="#111" stroke-width="2"/><rect x="278" y="384" width="14" height="18" rx="2" fill="#ffd890" stroke="#111" stroke-width="2"/><circle cx="285" cy="393" r="6" fill="#fff4c8"/>'
    b+=f'<g filter="url(#silu)">{fig(CAND_PSM,315,490,1.3/1.6,who="Candela")}</g>'
    b+=f'<g filter="url(#silu)">{fig(PJ.sepulturero(-1),470,490,1.25,True,who="Juanito")}</g>'
    b+='<rect x="416" y="402" width="16" height="20" rx="2" fill="#ffd890" stroke="#111" stroke-width="2"/><circle cx="424" cy="412" r="6" fill="#fff4c8"/>'
    b+='<rect y="488" width="800" height="12" fill="#05070a"/>'
    b+='<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(b)
SVG['cripta16'] = cripta16()

# ======================= DÍA 17: LO QUE NO DIJO EL MUERTO =======================
G_VENTANA = f'<g fill="none" stroke="{ink}" stroke-width="5"><rect x="90" y="16" width="80" height="80"/><path d="M130 16 V96 M90 56 H170"/><path d="M96 24 l20 22 M150 70 l14 18" stroke-width="3"/></g>'
G_AMPOLLA = f'<g fill="none" stroke="{ink}" stroke-width="5"><path d="M118 92 V40 Q118 26 130 26 Q142 26 142 40 V92 Z"/><path d="M124 26 V12 h12 V26"/><path d="M118 62 h24" stroke-width="3"/></g>'
SVG['periodico17'] = diario('Sábado, 17 de diciembre de 1927', 'EL PUERTO, PARADO POR EL MAR DE FONDO',
  'Altamar prepara la Nochebuena', G_VELA,
  ['Las vecinas de la calle del Puerto','ya cuelgan guirnaldas y el Casino','anuncia su gran baile. La huelga del','muelle, sin embargo, deja este año','muchas mesas con poco que poner.'],
  'Mar de fondo en la bocana', G_OLAS,
  ['Las olas rompieron ayer contra el','espigón y ninguna barca salió a faenar.','Los pescadores remiendan redes en el','muelle y miran al cielo. Para el lunes','se espera que amaine.'],
  [('DR. R. SALAZAR', ['Dispensario del puerto.','Consulta de 9 a 13.']),
   ('FUNERARIA ARRUTI', ['Lápidas, nichos y traslados.'])],
  'ECOS DEL BARRIO',
  ['El viejo Juanito, el sepulturero, anda','estos días muy callado. Dicen que le','visitó una señorita argentina. En Altamar','las visitas al cementerio se comentan','más que las bodas.'],
  'Frío seco. Pleamar a las 3:30.')

def nicho17():
    import random as r; r.seed(17)
    b = '<rect width="800" height="500" fill="#1c1c20"/>'
    # de fondo, la noche, los cipreses y la estela de los Arrieta
    b += '<rect width="800" height="300" fill="#0a0d16"/>' + ''.join(f'<circle cx="{(k*157)%800}" cy="{(k*43)%200}" r="1" fill="#cfd6ea" opacity=".4"/>' for k in range(30))
    b += '<path d="M0 230 Q200 214 400 224 Q600 234 800 216 V300 H0Z" fill="#141820"/>'
    b += '<path d="M90 300 q-14 -90 10 -150 q24 60 10 150z M150 300 q-10 -60 6 -100 q16 40 6 100z" fill="#0c0f14"/>'
    b += '<path d="M400 300 V170 H500 V300Z M392 170 L450 132 L508 170Z" fill="#2a2f3a"/><path d="M450 132 V92 M436 106 H464" stroke="#2a2f3a" stroke-width="9"/><path d="M386 172 H514" stroke="#4a5266" stroke-width="3"/>'
    b += '<text x="450" y="214" text-anchor="middle" font-family="Georgia" font-size="8" fill="#6a6a70" letter-spacing="1.5">FAMILIA</text><text x="450" y="228" text-anchor="middle" font-family="Georgia" font-size="9" fill="#6a6a70" letter-spacing="1.5">ARRIETA</text>'
    # la lápida de Julián, quitada y apoyada en el suelo
    b += '<g transform="rotate(-6 660 270)"><rect x="590" y="214" width="140" height="96" fill="#5a5a5e" stroke="#2a2a2e" stroke-width="4"/><text x="660" y="246" text-anchor="middle" font-family="Georgia" font-size="13" fill="#1a1a1e">JULIÁN ARRIETA</text><text x="660" y="264" text-anchor="middle" font-family="Georgia" font-size="11" fill="#1a1a1e">1871 · 1927</text><text x="660" y="286" text-anchor="middle" font-family="Georgia" font-style="italic" font-size="9" fill="#1a1a1e">Tu esposa y tus hijos no te olvidan</text></g>'
    b += '<rect y="300" width="800" height="200" fill="#26262a"/>'
    # el ataúd, grande, en primer plano, sin tapa
    b += '<path d="M40 470 L60 330 L760 320 L780 460Z" fill="#3a2614" stroke="#120a04" stroke-width="4"/><path d="M72 452 L86 344 L736 336 L752 444Z" fill="#e8e2d4"/><path d="M86 344 L736 336" stroke="#c8bfae" stroke-width="3"/>'
    # la almohada
    b += '<path d="M96 380 Q100 356 150 356 L250 360 Q262 380 250 404 L150 410 Q100 410 96 380Z" fill="#f2ede2" stroke="#c8bfae" stroke-width="2"/>'
    # el cuerpo: traje oscuro con solapas, camisa y corbata
    b += '<path d="M232 352 Q300 326 430 328 Q570 332 694 344 L702 410 Q570 422 430 420 Q300 418 232 404Z" fill="#1e2026"/>'
    b += '<path d="M236 362 L300 352 L262 380 L300 404 L236 396Z" fill="#e8e4dc"/><path d="M262 378 L320 374" stroke="#3a1a1a" stroke-width="6"/>'
    b += '<path d="M300 350 L340 366 L300 404" stroke="#2a2c34" stroke-width="5" fill="none"/>'
    b += '<path d="M694 350 L738 342 L746 368 L702 376Z M698 384 L744 382 L746 404 L702 408Z" fill="#0c0c0e"/>'
    # la cabeza, de perfil y boca arriba: la cara mirando al techo
    b += '<path d="M206 366 L240 362 L240 396 L206 400Z" fill="#a8a49a"/>'
    b += '<path d="M120 372 Q122 344 150 340 Q172 336 188 340 L204 326 Q212 330 210 342 Q218 348 220 356 Q230 362 232 374 Q228 394 206 402 Q170 412 140 402 Q118 392 120 372Z" fill="#c4c0b6" stroke="#8a867c" stroke-width="1.5"/>'
    b += '<path d="M120 372 Q118 392 140 402 Q160 410 178 408 Q150 398 140 380 Q132 366 136 352 Q124 356 120 372Z" fill="#7a7672"/>'  # pelo canoso, por detrás
    b += '<path d="M176 346 q8 -3 14 1" stroke="#5a5650" stroke-width="2" fill="none"/>'  # el ojo, cerrado
    b += '<path d="M204 346 q8 2 14 -2" stroke="#7a7a80" stroke-width="5" fill="none" stroke-linecap="round"/>'  # el bigote
    b += '<path d="M216 356 q6 2 10 6" stroke="#5a6a8a" stroke-width="2.6" fill="none"/>'  # los labios, azulados
    b += '<ellipse cx="168" cy="378" rx="9" ry="12" fill="#b4b0a6" stroke="#8a867c" stroke-width="1.5"/><path d="M165 372 q5 4 3 11" stroke="#8a867c" stroke-width="1.3" fill="none"/>'  # la oreja
    b += '<circle cx="152" cy="390" r="2" fill="#7a2a2a"/>'  # el pinchazo, detrás de la oreja
    b += '<path d="M148 344 l14 -4 M150 350 l10 -3" stroke="#8a867c" stroke-width="2"/>'  # herida en la frente, sin sangre
    # las manos cruzadas sobre el pecho, dedos, uñas azuladas y un arañazo sin sangre
    b += '<path d="M380 342 Q400 332 428 340 L440 348 Q432 358 410 360 Q390 360 380 342Z" fill="#c4c0b6" stroke="#8a867c" stroke-width="1.2"/>'
    b += '<path d="M396 358 Q420 350 446 360 L456 370 Q446 378 424 376 Q404 374 396 358Z" fill="#bcb8ae" stroke="#8a867c" stroke-width="1.2"/>'
    b += '<path d="M428 340 l12 2 M430 345 l12 3 M446 360 l11 3 M444 366 l12 3" stroke="#a8a49a" stroke-width="3" stroke-linecap="round"/>'
    b += '<path d="M439 342 l3 1 M441 348 l3 1 M456 363 l3 1 M455 369 l3 1" stroke="#4a5a8a" stroke-width="3"/>'
    b += '<path d="M388 346 l18 -4" stroke="#8a867c" stroke-width="1.6"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .93, [], [], tono=.15))
SVG['nicho17'] = nicho17()

# --- día 17: la tumba de los Arrieta, en el camposanto del día 16, antes de sacar el cuerpo ---
import inspect as _insp
_src16 = _insp.getsource(cripta16)
_ns16 = {}
exec("def _fondo():\n" + _src16[_src16.index("    b='<defs>"):_src16.index("    for a in ((60,410")] + "    return b, lap\n", globals(), _ns16)
def tumba17():
    b,lap=_ns16['_fondo']()
    for a in ((60,410,34,70,-6),(130,392,26,52,0,False,True),(690,412,24,40,0,True),(740,440,32,64,7,False,True)):
        b+=lap(*a)
    # el panteón de los Arrieta: losa grande con zócalo, estela con frontón y cruz, verja baja de hierro
    g='#2e3440'; c='#59627a'
    b+=f'<path d="M300 474 L332 436 H548 L580 474Z" fill="{g}"/><path d="M300 474 H580 V484 H300Z" fill="#1c2028"/><path d="M332 436 H548" stroke="{c}" stroke-width="2"/>'
    b+=f'<path d="M346 466 L368 442 H512 L534 466Z" fill="#363c4a"/><path d="M368 442 H512" stroke="#6a7488" stroke-width="1.5"/>'
    b+=f'<text x="440" y="458" text-anchor="middle" font-family="Georgia" font-size="7" fill="#c8bca0" letter-spacing="2">R. I. P.</text>'
    # la estela
    b+=f'<path d="M392 436 V330 H488 V436Z" fill="{g}"/><path d="M384 330 L440 296 L496 330Z" fill="{g}"/><path d="M380 332 H500" stroke="{c}" stroke-width="3"/><path d="M392 436 H488" stroke="{c}" stroke-width="2"/>'
    b+=f'<path d="M440 296 V256 M426 270 H454" stroke="{g}" stroke-width="9"/>'
    b+='<rect x="404" y="344" width="72" height="80" fill="none" stroke="#4a5266" stroke-width="2"/>'
    b+='<text x="440" y="364" text-anchor="middle" font-family="Georgia" font-size="7" fill="#d8ccb0" letter-spacing="1.5">FAMILIA</text><text x="440" y="376" text-anchor="middle" font-family="Georgia" font-size="8" fill="#d8ccb0" letter-spacing="1.5">ARRIETA</text>'
    b+='<path d="M416 384 H464" stroke="#8a8270" stroke-width=".8"/><text x="440" y="398" text-anchor="middle" font-family="Georgia" font-size="6" fill="#d8ccb0">D. JULIÁN ARRIETA</text><text x="440" y="408" text-anchor="middle" font-family="Georgia" font-size="5.4" fill="#d8ccb0">1871 · 30-XI-1927</text>'
    # coronas de flores, todavía frescas, apoyadas en la estela
    for x,col in ((404,'#7a2a3a'),(476,'#e8e0c8')):
        b+=f'<circle cx="{x}" cy="420" r="15" fill="none" stroke="#2a3a2a" stroke-width="7"/>'+''.join(f'<circle cx="{x+13*__import__("math").cos(k)}" cy="{420+13*__import__("math").sin(k)}" r="3" fill="{col}"/>' for k in range(0,12))
        b+=f'<path d="M{x-4} 434 l-6 16 M{x+4} 434 l6 16" stroke="#4a1a2a" stroke-width="3"/>'
    # verja baja de hierro alrededor
    b+='<path d="M296 474 H584" stroke="#0e1016" stroke-width="3"/>'+''.join(f'<path d="M{x} 474 V456 l2 -5 l2 5 V474" stroke="#0e1016" stroke-width="2.5" fill="#0e1016"/>' for x in range(300,584,14))
    b+='<rect width="800" height="500" fill="#000" opacity=".22"/>'
    b+='<circle cx="205" cy="389" r="120" fill="url(#farolG)"/><circle cx="640" cy="404" r="120" fill="url(#farolG)"/><circle cx="440" cy="390" r="90" fill="url(#farolG)" opacity=".5"/>'
    aitor=f'<g filter="url(#silu)">{aitor_farol(170,490,.62)}</g>'
    b+=aitor+'<path d="M205 372 v8" stroke="#111" stroke-width="2"/><rect x="198" y="380" width="14" height="18" rx="2" fill="#ffd890" stroke="#111" stroke-width="2"/><circle cx="205" cy="389" r="6" fill="#fff4c8"/>'
    b+=f'<g filter="url(#silu)">{fig(CAND_PS,260,492,1.3/1.6,who="Candela")}</g>'
    b+=f'<g filter="url(#silu)">{fig(PJ.sepulturero(-1),660,490,1.25,True,who="Juanito")}</g>'
    b+='<rect x="606" y="402" width="16" height="20" rx="2" fill="#ffd890" stroke="#111" stroke-width="2"/><circle cx="614" cy="412" r="6" fill="#fff4c8"/>'
    b+='<path d="M712 490 L730 380" stroke="#05070a" stroke-width="5"/><path d="M724 384 l14 -10 l4 16z" fill="#05070a"/>'  # la pala de Juanito
    b+='<rect y="488" width="800" height="12" fill="#05070a"/><rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(b)
SVG['tumba17'] = tumba17()



def libro17():
    """El registro de estupefacientes, abierto: se lee hasta el 29; la hoja del 30 está arrancada (queda el borde roto)."""
    b = '<rect width="800" height="500" fill="#2a1a0e"/>'
    for k in range(0, 500, 22): b += f'<path d="M0 {k}q400 {8 if k%44 else -6} 800 0" stroke="#1e1208" stroke-width="2" fill="none"/>'
    b += '<path d="M90 50 L400 60 L710 50 V460 L400 470 L90 460Z" fill="#3a2614"/>'
    b += '<path d="M100 58 L396 66 V462 L100 452Z" fill="#ece4d0"/><path d="M400 58v410" stroke="#8a7a5a" stroke-width="3"/>'
    b += '<text x="248" y="96" text-anchor="middle" font-family="Georgia" font-size="13" fill="#2a1d10">REGISTRO DE ESTUPEFACIENTES</text><text x="248" y="114" text-anchor="middle" font-family="Georgia" font-size="10" font-style="italic" fill="#5a4a3a">Morfina, clorhidrato. Ampollas de 1 c.c.</text>'
    for k in range(11): b += f'<path d="M116 {150+k*28}H380" stroke="#cfc4a8" stroke-width="1"/>'
    filas = ['22-XI · 1 ampolla · Sr. Echániz', '24-XI · 1 ampolla · Vda. Lasa', '26-XI · 2 ampollas · pescador, fractura', '28-XI · 1 ampolla · Vda. Lasa', '29-XI · 1 ampolla · J. A. · dolor']
    b += ''.join(f'<text x="124" y="{176+k*28}" font-size="15" fill="#2a2a4a" font-family="Georgia" font-style="italic">{t}</text>' for k, t in enumerate(filas))
    b += '<path d="M124 186 h0" /><path d="M378 338 q-6 4 -14 0" stroke="#2a2a4a" stroke-width="1.2" fill="none"/>'  # rúbrica
    # la página de la derecha: arrancada, solo queda el borde roto junto al lomo
    b += '<path d="M404 66 L430 64 L424 90 L436 118 L426 150 L438 186 L428 220 L440 260 L430 300 L442 340 L430 380 L440 420 L428 462 L404 462Z" fill="#e6dcc4"/>'
    b += '<path d="M430 64 L424 90 L436 118 L426 150 L438 186 L428 220 L440 260 L430 300 L442 340 L430 380 L440 420 L428 462" stroke="#b8ac90" stroke-width="1.5" fill="none"/>'
    b += '<path d="M450 80 h240 v380 h-240z" fill="#2e1e10" opacity=".55"/>'
    b += '<text x="560" y="270" text-anchor="middle" font-family="Georgia" font-size="12" font-style="italic" fill="#c8b88a" opacity=".7">(la hoja del 30, arrancada)</text>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .35, [(380,260,400,320,1)], [(760,30,400,'warm',.38,0)], tono=.05))
SVG['libro17'] = libro17()

# ======================= DÍA 18: DONDE SIEMPRE =======================
G_HOJA = f'<g transform="rotate(-4 125 52)"><rect x="80" y="8" width="90" height="90" fill="#efe6d0" stroke="{ink}" stroke-width="3"/><text x="125" y="40" text-anchor="middle" font-family="Georgia" font-weight="bold" font-size="22" fill="{ink}">¿?</text><path d="M92 58h66M92 68h66M92 78h50" stroke="{ink}" stroke-width="3"/></g>'
SVG['periodico18'] = diario('Domingo, 18 de diciembre de 1927', 'HOJAS CLANDESTINAS EN LA CONSERVERA',
  '«¿Quién quitó la reja?»', G_HOJA,
  ['Aparecieron ayer, de madrugada, pegadas','en el portón de la conservera Arrieta y','en las tabernas del puerto. Acusan al','difunto Don Julián de la muerte del','chaval de los Goñi. Sin firma.'],
  'Ibarra busca la imprenta', G_ASAMBLEA,
  ['«Esto lo ha impreso alguien de aquí, y','daremos con él», dice el comisario. Los','huelguistas niegan saber nada. En el','puerto nadie ha visto nada, como de','costumbre.'],
  [('IMPRENTA UGALDE', ['Tarjetas, esquelas, facturas.','Calle de la Ribera, 4.']),
   ('SIDRERÍA EL ANCLA', ['Sidra, txakoli y buen pescado.'])],
  'ECOS DEL BARRIO',
  ['A la hija pequeña de los Arrieta se la ve','poco por el palacete y mucho por el puerto.','Dicen que no está bien que una señorita','ande sola de noche. Dicen tantas cosas…'],
  'Nordeste flojo. Bajamar a las 9:12.')

def nota18():
    b = '<rect width="800" height="500" fill="#2a1d14"/>'
    b += '<g transform="rotate(-2 400 250)"><rect x="230" y="120" width="340" height="250" fill="#efe6d0"/><rect x="230" y="120" width="340" height="250" fill="#000" filter="url(#paperT)"/>'
    b += '<path d="M230 245h340M400 120v250" stroke="#d8cdb2" stroke-width="1.5"/>'
    for k, t in enumerate(['Esta noche,', 'donde siempre.']):
        b += f'<text x="400" y="{205+k*48}" text-anchor="middle" font-size="32" fill="#2a3a5a" font-family="Georgia" font-style="italic">{t}</text>'
    b += '<text x="515" y="320" text-anchor="middle" font-size="26" fill="#2a3a5a" font-family="Georgia" font-style="italic">— C.</text>'
    b += '<text x="300" y="358" font-size="6" fill="#8a7a5a" font-family="Georgia">Papelería · Imprenta Ugalde</text>'
    b += '<circle cx="252" cy="140" r="3" fill="#8a8a80"/><circle cx="252" cy="140" r="1.2" fill="#3a3a30"/>'
    b += '</g><rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(b)
SVG['nota18'] = nota18()

# --- la calle de la Ribera: seguir a Mateo sin que nos vea (la calle avanza con nosotros) ---
MUNDO18 = 1900
FAR18 = [560, 930, 1240, 1560]      # farolas (luz hasta ±75)
POR18 = [760, 1270, 1450, 1680]           # portales (escondite: ±34)
PUERTA18 = 1780
def negro18(frag, col='#06070a'):
    """Silueta como las del camposanto: el dibujo del personaje, todo en negro (sin filtros, para que vaya ligero en el iPad)."""
    frag = re.sub(r'<(?:ellipse|rect|path|circle)[^>]*?opacity="(?:0?\.[0-8][0-9]*)"[^>]*/>', '', frag)
    frag = re.sub(r'\s(?:filter|mask|opacity)="[^"]*"', '', frag)
    return re.sub(r'(fill|stroke)="(?!none)[^"]*"', lambda m: f'{m.group(1)}="{col}"', frag)
def andar18(nom, frag, hip, cx):
    """Las piernas por separado (de la cadera para abajo, cada una en su mitad) para poder moverlas al andar."""
    c = f'<clipPath id="w18{nom}T"><rect x="-120" y="-320" width="240" height="{323+hip}"/></clipPath><clipPath id="w18{nom}L"><rect x="-120" y="{hip}" width="{120+cx}" height="{40-hip}"/></clipPath><clipPath id="w18{nom}R"><rect x="{cx}" y="{hip}" width="{120-cx}" height="{40-hip}"/></clipPath>'
    pierna = lambda k, cl: f'<g transform="translate({cx} {hip})"><g class="{cl}"><g transform="translate({-cx} {-hip})"><g clip-path="url(#w18{nom}{k})">{frag}</g></g></g></g>'
    return c + pierna('L', 'pB18') + pierna('R', 'pA18') + f'<g clip-path="url(#w18{nom}T)">{frag}</g>'
def piernas18(nom, frag, hem):
    """Nosotros: el cuerpo hasta el bajo del abrigo/vestido y las piernas dibujadas aparte (las mueve day18.js:
    la del fondo un poco más clara para que se distingan; el pie de apoyo se queda clavado en el suelo)."""
    c = f'<clipPath id="w18{nom}T"><rect x="-120" y="-320" width="240" height="{320+hem}"/></clipPath>'
    return c + f'<path class="lgB18" stroke="#12141a" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path class="lgA18" stroke="#06070a" fill="none" stroke-linecap="round" stroke-linejoin="round"/><g clip-path="url(#w18{nom}T)">{frag}</g>'
MATEO_Q = PJ.NF(PJ.mateo_mira)
def calle18():
    import random
    R = random.Random(18)
    b = '<rect width="800" height="500" fill="#0b1019"/><circle cx="640" cy="52" r="20" fill="#d8dccc" opacity=".85"/>'
    b += ''.join(f'<circle cx="{R.randint(0,800)}" cy="{R.randint(5,150)}" r="{R.choice((.7,1,1.2))}" fill="#c8ccd8" opacity="{R.choice((.3,.5,.7))}"/>' for _ in range(40))
    # tejados lejanos (se mueven más despacio)
    f = 'M0 260'; x = 0
    while x < 1800:
        w = R.randint(60, 140); h = R.randint(95, 150); f += f' L{x} {h} L{x+w*.5:.0f} {h-R.randint(10,30)} L{x+w} {h}'
        if R.random() < .5: f += f' L{x+w-18} {h} V{h-26} h8 V{h}'
        x += w
    b += f'<g class="fondo18"><path d="{f} L1800 260 V320 H0Z" fill="#1a1f29"/></g>'
    # la calle (se mueve con nosotros)
    m = ''
    x = -40
    while x < MUNDO18 + 60:
        w = R.randint(220, 320); top = R.randint(130, 185); col = R.choice(('#2a2f3a', '#2e3340', '#262b35', '#30343f'))
        m += f'<rect x="{x}" y="{top}" width="{w}" height="{430-top}" fill="{col}"/><path d="M{x} {top}h{w}" stroke="#1a1d24" stroke-width="6"/>'
        for wy in range(top + 40, 360, 78):
            for wx in range(x + 30, x + w - 40, 70):
                lit = R.random() < .14
                m += f'<rect x="{wx}" y="{wy}" width="26" height="42" fill="{"#6a5226" if lit else "#161a22"}"/>' + (f'<rect x="{wx}" y="{wy}" width="26" height="42" fill="url(#warm)" opacity=".45"/>' if lit else '') + f'<path d="M{wx-4} {wy+46}h34" stroke="#1e222a" stroke-width="3"/>'
        m += f'<path d="M{x+w-6} {top+6} V430" stroke="#20242c" stroke-width="5"/>'
        x += w
    for px in POR18:
        m += f'<path d="M{px-30} 432 V352 Q{px} 322 {px+30} 352 V432Z" fill="#07080b"/><path d="M{px-30} 432 V352 Q{px} 322 {px+30} 352 V432" stroke="#3a3e48" stroke-width="3" fill="none"/>'
    # la imprenta, al final
    m += f'<rect x="{PUERTA18-40}" y="350" width="80" height="82" fill="#1a120c"/><rect x="{PUERTA18-34}" y="356" width="68" height="76" fill="#0a0706"/><rect x="{PUERTA18-70}" y="300" width="140" height="30" fill="#2a2016"/><text x="{PUERTA18}" y="320" text-anchor="middle" font-family="Georgia" font-size="13" fill="#8a7a5a" letter-spacing="2">IMPRENTA UGALDE</text>'
    # acera y adoquines
    m += f'<rect x="-60" y="430" width="{MUNDO18+160}" height="14" fill="#2a2e36"/><rect x="-60" y="444" width="{MUNDO18+160}" height="60" fill="url(#adoq18)"/>'
    for fx in FAR18:
        m += f'<ellipse cx="{fx}" cy="448" rx="80" ry="16" fill="url(#warm)" opacity=".9"/><ellipse cx="{fx}" cy="448" rx="60" ry="9" fill="#ffd28a" opacity=".22"/>'
        m += f'<rect x="{fx-3}" y="190" width="6" height="250" fill="#08090b"/><path d="M{fx-12} 186h24l-4 22h-16z" fill="#1e1a14"/><rect x="{fx-7}" y="190" width="14" height="14" fill="#ffd28a"/><path d="M{fx-10} 438h20" stroke="#08090b" stroke-width="6"/>'
    # Mateo y nosotros
    cer = '<g class="cerilla18" style="display:none"><path d="M6 -112 L18 -142" stroke="#06070a" stroke-width="9" stroke-linecap="round"/><circle cx="22" cy="-148" r="18" fill="url(#warm)"/><circle cx="22" cy="-148" r="2.8" fill="#ffe7a0"/></g>'
    mat = andar18('M', negro18(fig(MATEO_Q, 0, 0, .66)), -57, 1)
    cand = piernas18('C', negro18(fig(CAND_PSM, 0, 0, .6)), -40)
    ait = piernas18('A', negro18(aitor_perfil(0, 0, .45)), -27)
    m += f'<g class="mS18" style="transform:translate(420px,446px)"><g class="vuelta18">{mat}{cer}</g></g>'
    m += f'<g class="nS18" style="transform:translate(120px,446px)"><g class="pzA18" transform="translate(-40 0)">{ait}</g><g class="pzC18">{cand}</g></g>'
    # la luz de las farolas, por encima
    for fx in FAR18:
        m += f'<circle cx="{fx}" cy="200" r="160" fill="url(#warm)" opacity=".5"/>'
    b += f'<g class="mundo18">{m}</g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    extra = '<pattern id="adoq18" width="34" height="14" patternUnits="userSpaceOnUse"><rect width="34" height="14" fill="#1c2028"/><path d="M1 13 Q8 3 16 13 M18 6 Q25 -3 33 6" stroke="#2c313b" stroke-width="2" fill="none"/></pattern>'
    return wrap(b, extra)
SVG['calle18'] = calle18()

# --- la imprenta clandestina, en el sótano de la Imprenta Ugalde ---
CLARA_PRENSA = PJ.NF(PJ.clara_prensa); MATEO_CAJA = PJ.NF(PJ.mateo_caja)
def underwood(x, y, s=1):  # máquina de escribir pequeña, vista de lado-frente
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 0 L-34 -26 H34 L40 0Z" fill="#141414"/><rect x="-46" y="-40" width="92" height="12" rx="6" fill="#1e1e1e"/>'
            f'<rect x="-30" y="-62" width="60" height="22" fill="#efe6d0"/><path d="M-24 -54h44M-24 -48h40" stroke="#8a8a80" stroke-width="1.4"/>'
            + ''.join(f'<circle cx="{-28+i*8}" cy="{-12+(i%2)*6}" r="2.6" fill="#d8d0bc" stroke="#333" stroke-width=".8"/>' for i in range(8)) + '</g>')
def imprenta18():
    b = '<rect width="800" height="500" fill="#1c1410"/>'
    for y in range(0, 420, 20):  # ladrillo
        o = 0 if (y//20) % 2 else 22
        for x in range(-22, 800, 44): b += f'<rect x="{x+o}" y="{y}" width="42" height="18" fill="#2e2018" opacity=".8"/>'
    b += '<path d="M0 0 Q400 70 800 0" fill="#120c08"/>'
    b += '<rect y="420" width="800" height="80" fill="#17110c"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#100b08" stroke-width="2"/>' for y in (440, 465, 490))
    # la escalera de bajada (izquierda) y el estante con el matarratas
    b += '<path d="M0 120 L70 120 L70 420 L0 420Z" fill="#0e0a07"/>' + ''.join(f'<path d="M0 {140+k*40}h{60-k*6}" stroke="#2a1e14" stroke-width="8"/>' for k in range(7))
    b += '<rect x="80" y="214" width="110" height="7" fill="#4a3420"/><rect x="96" y="184" width="18" height="30" rx="2" fill="#5a6a4a"/><rect x="98" y="194" width="14" height="10" fill="#efe6d0"/><text x="105" y="201.5" text-anchor="middle" font-size="3" fill="#a01a14" font-family="Georgia">VENENO</text><path d="M101 194 l8 8 M109 194 l-8 8" stroke="#a01a14" stroke-width=".7"/>'
    b += '<rect x="130" y="196" width="40" height="18" fill="#d8ccb0"/><path d="M132 200 h30 M132 205 h26" stroke="#9a8a6a"/><path d="M164 196 q4 6 -2 10 q6 2 2 8" fill="#1c1410"/>'  # papel mordido
    b += '<g transform="translate(150 416)"><rect x="-16" y="-6" width="32" height="6" fill="#7a5a3a"/><path d="M-12 -6 q12 -16 24 0" stroke="#9a9a9a" stroke-width="1.5" fill="none"/></g>'  # ratonera
    # cuerdas con hojas secándose
    b += '<path d="M90 60 Q420 92 780 54" stroke="#3a2a1a" stroke-width="2" fill="none"/>'
    for k, x in enumerate(range(140, 760, 62)):
        yy = 62 + 30*((x-90)/690) - 120*((x-90)/690)*((x-90)/690) + 90*((x-90)/690)
        yy = 60 + (92-60)*4*((x-90)/690)*(1-(x-90)/690) - 6*((x-90)/690)
        b += f'<g transform="translate({x} {yy:.0f}) rotate({(k%3-1)*2})"><rect x="-22" y="0" width="44" height="58" fill="#e8dfc8"/><text x="0" y="13" text-anchor="middle" font-size="5.2" font-family="Georgia" font-weight="bold" fill="#1f1a14">¿QUIÉN QUITÓ</text><text x="0" y="20" text-anchor="middle" font-size="5.2" font-family="Georgia" font-weight="bold" fill="#1f1a14">LA REJA?</text><path d="M-16 28h32M-16 34h32M-16 40h26M-16 46h30" stroke="#6a5a48" stroke-width="1.2"/><path d="M-4 -3v6M4 -3v6" stroke="#8a8a80" stroke-width="2"/></g>'
    # la orden de Julián, clavada en la pared
    b += '<g transform="rotate(3 450 190)"><rect x="424" y="160" width="52" height="66" fill="#efe6d0"/><path d="M432 174h36M432 182h36M432 190h30M432 198h34" stroke="#7a6a58" stroke-width="1.2"/><path d="M440 214 q8 -8 14 0 q6 6 12 -4" stroke="#2a3a5a" stroke-width="1.5" fill="none"/><circle cx="450" cy="164" r="2.4" fill="#a01a14"/></g>'
    # la bombilla
    b += '<path d="M400 0 V120" stroke="#111" stroke-width="2"/><path d="M392 120h16v8h-16z" fill="#2a2a2a"/><circle cx="400" cy="136" r="9" fill="#ffe7a8"/>'
    # la prensa (Minerva), con su volante
    b += '<g transform="translate(320 430)"><path d="M-70 0 L-58 -150 H40 L52 0Z" fill="#1a1a1c"/><rect x="-46" y="-140" width="72" height="90" fill="#262628"/><rect x="-40" y="-130" width="60" height="70" fill="#d8ccb0"/><path d="M-34 -120h48M-34 -110h48M-34 -100h40" stroke="#6a5a48" stroke-width="1.4"/>'
    b += '<circle cx="70" cy="-96" r="56" fill="none" stroke="#141416" stroke-width="7"/>' + ''.join(f'<path d="M70 -96 l{56*__import__("math").cos(a):.1f} {56*__import__("math").sin(a):.1f}" stroke="#141416" stroke-width="4"/>' for a in (0, 1.05, 2.1, 3.14, 4.19, 5.24))
    b += '<circle cx="70" cy="-96" r="8" fill="#2a2a2c"/><path d="M-58 -120 L-90 -84" stroke="#1c1c1e" stroke-width="7" stroke-linecap="round"/><circle cx="-92" cy="-82" r="6" fill="#3a2a1a"/>'
    b += '<rect x="-30" y="-160" width="40" height="10" fill="#1e2a6a" opacity=".8"/></g>'  # tinta azul en el tintero de la prensa
    b += fig(CLARA_PRENSA, 196, 444, 1.3/1.6, who='Clara Arrieta')
    # la caja de tipos (derecha), con Mateo
    b += '<g transform="translate(600 430)"><path d="M-56 0 V-90 M56 0 V-90" stroke="#3a2614" stroke-width="7"/><path d="M-66 -86 L66 -86 L58 -150 L-58 -150Z" fill="#5a3a1e"/>'
    b += ''.join(f'<rect x="{-52+i*13}" y="{-146+j*15}" width="11" height="13" fill="#3a2614" stroke="#2a1a0c" stroke-width=".6"/><rect x="{-50+i*13}" y="{-140+j*15}" width="7" height="5" fill="#7a7a72" opacity=".7"/>' for i in range(8) for j in range(4)) + '</g>'
    b += fig(MATEO_CAJA, 692, 446, 1.3/1.6, True, who='Mateo «el Rubio»')
    # la mesita con la máquina de escribir, delante
    b += '<g transform="translate(470 470)"><rect x="-70" y="-74" width="140" height="10" fill="#4a3018"/><path d="M-62 -64 V0 M62 -64 V0" stroke="#3a2412" stroke-width="7"/></g>'
    b += underwood(470, 396, 1.0)
    b += '<g transform="translate(424 393)"><rect x="-12" y="-10" width="24" height="10" fill="#efe6d0"/><rect x="-11" y="-13" width="22" height="3" fill="#e6dcc2"/></g>'
    # Candela y Aitor, al pie de la escalera
    b += fig(CAND_PS, 110, 470, 1.3/1.6, who='Candela')
    b += aitor_quieto(40, 476, .64)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .5, [(400,280,330,260,1),(470,400,140,90,.8)], [(400,136,280,'warm',.5,26)], tono=.1))
SVG['imprenta18'] = imprenta18()

# --- la máquina de escribir de la imprenta, de cerca, con la nota de Anselmo al lado ---
TIPO18 = {'fs': 13, 'adv': 7.8}
import tinta18
def tipo18(txt, x0, y, nota):
    """Letras de máquina entintadas (imágenes de tinta18.py). La «a» de la máquina de la nota lleva
    una motita pegada arriba a la derecha; la «e» de las dos, abajo a la izquierda; la «o» de la imprenta, tinta seca dentro."""
    return tinta18.usa('nota' if nota else 'imp', txt, x0, y)
TECLAS18 = ['QWERTYUIOP', 'ASDFGHJKLÑ', 'ZXCVBNM']
def tecla18_xy(r, i): return (322 + r*20 + i*40, 318 + r*42)
def maquina18():
    b = '<rect width="800" height="500" fill="#2a1c12"/>' + ''.join(f'<path d="M0 {y}q400 8 800 0" stroke="#22160e" stroke-width="2" fill="none"/>' for y in range(0, 500, 22))
    # la nota de Anselmo, en la mesa (izquierda)
    b += '<g transform="rotate(-3 150 320)"><rect x="34" y="236" width="236" height="150" fill="#000" opacity=".4" transform="translate(5 5)"/><rect x="34" y="236" width="236" height="150" fill="#ece3cc"/>'
    b += tipo18('No puedo vivir con esta', 52, 284, True) + tipo18('culpa. Yo empujé a', 52, 310, True) + tipo18('Don Julián.', 52, 336, True)
    b += '<text x="150" y="374" text-anchor="middle" font-size="7" fill="#8a7a5a" font-family="Georgia" font-style="italic">(la nota del faro)</text></g>'
    # el papel en el rodillo
    b += '<rect x="330" y="18" width="320" height="200" fill="#f2ead8"/><rect x="330" y="18" width="320" height="200" fill="#000" opacity=".04"/>'
    b += '<g class="tecleo"></g>'
    # la máquina
    b += '<rect x="296" y="200" width="388" height="30" rx="15" fill="#141414"/><rect x="286" y="208" width="14" height="14" rx="4" fill="#2a2a2a"/><rect x="680" y="208" width="14" height="14" rx="4" fill="#2a2a2a"/>'
    b += '<path d="M290 232 L690 232 L740 490 L240 490Z" fill="#1a1a1a"/><path d="M300 240 L680 240 L686 272 L294 272Z" fill="#0e0e0e"/>'
    b += '<text x="490" y="262" text-anchor="middle" font-family="Georgia" font-size="14" fill="#c9a24a" letter-spacing="3">UNDERWOOD</text>'
    for r, fila in enumerate(TECLAS18):
        for i, ch in enumerate(fila):
            x, y = tecla18_xy(r, i)
            b += f'<g class="tk18" data-k="{ch}"><circle cx="{x}" cy="{y+2}" r="16" fill="#000"/><circle cx="{x}" cy="{y}" r="15" fill="#e8e0cc" stroke="#8a8a80" stroke-width="2"/><text x="{x}" y="{y+5}" text-anchor="middle" font-family="Georgia" font-size="14" fill="#1a1a1a">{ch}</text></g>'
    b += '<rect x="400" y="436" width="220" height="24" rx="12" fill="#e8e0cc" stroke="#8a8a80" stroke-width="2"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .3, [(420,250,420,320,1)], [(480,-20,380,'warm',.3,0)], tono=.05), tinta18.defs())
SVG['maquina18'] = maquina18()

# ======================= DÍA 14: EL TALONARIO DE ZUBELDIA =======================
# 12 matrices con el número borrado por la gotera; solo una encaja con el resguardo de Íñigo en las cuatro cosas:
# la forma de la rotura, el rayado, el medio sello (color y altura) y la mancha de café que cruza el corte.
PERF14 = {'P0': [0, 4, -2, 5, -3, 2, -4, 3, 0], 'P1': [0, 4, -2, 5, 2, 2, -4, 3, 0], 'P2': [0, 4, -2, 5, -3, 2, 0, 3, 0],
          'P3': [0, -3, 3, -2, 4, -4, 2, -1, 0], 'P4': [0, 2, 5, -1, -4, 0, 4, -3, 0], 'P5': [0, -2, -5, 2, 4, -1, -3, 4, 0]}
VIOL14, AZUL14 = '#5a3a8a', '#2a4a8a'
MAT14 = [  # (perfil, desplazamiento del rayado, color del sello, altura del sello, mancha)
    ('P1', 0, VIOL14, 48, True), ('P0', 4, VIOL14, 48, True), ('P0', 0, AZUL14, 48, True), ('P0', 0, VIOL14, 60, True),
    ('P0', 0, VIOL14, 48, False), ('P2', 0, VIOL14, 48, True), ('P3', 4, AZUL14, 48, True), ('P0', 0, VIOL14, 48, True),
    ('P0', -3, VIOL14, 48, False), ('P4', 0, VIOL14, 36, True), ('P1', 0, AZUL14, 48, False), ('P5', 4, VIOL14, 60, True)]
SOL14 = 7
def mat14_xy(i): return (46 + (i % 4)*128, 62 + (i // 4)*134)
def borde14(perf, x0, y0, sentido):  # puntos del borde roto (de arriba abajo)
    return [(x0 + o, y0 + k*12) for k, o in enumerate(PERF14[perf])]
def talonario14():
    b = '<rect width="800" height="500" fill="#2a1c12"/>' + ''.join(f'<path d="M0 {y}q400 8 800 0" stroke="#22160e" stroke-width="2" fill="none"/>' for y in range(0, 500, 22))
    b += '<rect x="24" y="36" width="548" height="436" rx="6" fill="#3a2614"/><rect x="32" y="44" width="532" height="420" fill="#d8ccb0"/><path d="M32 44h532v420H32z" fill="#000" opacity=".06"/>'
    b += '<path d="M32 44v420" stroke="#8a6a3a" stroke-width="4"/>'
    for i, (perf, dl, col, sy, mancha) in enumerate(MAT14):
        x0, y0 = mat14_xy(i)
        pts = borde14(perf, x0 + 100, y0, 1)
        poly = f'M{x0} {y0} L' + ' L'.join(f'{x} {y}' for x, y in pts) + f' L{x0} {y0+96} Z'
        cid = f'mt14c{i}'
        b += f'<clipPath id="{cid}"><path d="{poly}"/></clipPath>'
        g = f'<path d="{poly}" fill="#efe6d0"/>'
        g += ''.join(f'<path d="M{x0} {y0+yy+dl}h112" stroke="#9aa6b8" stroke-width="1"/>' for yy in (26, 44, 62, 80))
        g += f'<circle cx="{x0+100}" cy="{y0+sy}" r="12" fill="none" stroke="{col}" stroke-width="2.4"/><circle cx="{x0+100}" cy="{y0+sy}" r="7" fill="none" stroke="{col}" stroke-width="1.2"/>'
        if mancha: g += f'<ellipse cx="{x0+100}" cy="{y0+86}" rx="9" ry="5.5" fill="#7a4a22" opacity=".55"/>'
        g += f'<text x="{x0+8}" y="{y0+16}" font-family="Georgia" font-size="9" fill="#3a2a1a">Nº</text><rect x="{x0+24}" y="{y0+6}" width="34" height="13" fill="#9aa6b8" opacity=".55"/><ellipse cx="{x0+40}" cy="{y0+12}" rx="22" ry="9" fill="#6a7a8a" opacity=".25"/>'
        g += ''.join(f'<path d="M{x0+8} {y0+yy-4+dl} q10 -4 20 0 t20 0 t20 0" stroke="#4a3a2a" stroke-width="1" fill="none" opacity=".5"/>' for yy in (44, 62))
        b += f'<g clip-path="url(#{cid})">{g}</g>'
        b += '<path d="M' + ' L'.join(f'{x} {y}' for x, y in pts) + '" stroke="#6a5a40" stroke-width="1" fill="none"/>'
        b += f'<path d="M{x0} {y0}h4v96h-4z" fill="#b8ac90"/>' + ''.join(f'<circle cx="{x0+2}" cy="{y0+6+k*10}" r="1.1" fill="#8a7a62"/>' for k in range(10))
    # el resguardo de Íñigo (su borde izquierdo es el roto); se mueve junto a la matriz que se elija
    pts = [(o, k*12) for k, o in enumerate(PERF14['P0'])]
    poly = 'M' + ' L'.join(f'{x} {y}' for x, y in pts) + ' L120 96 L120 0 Z'
    r = f'<clipPath id="rsg14c"><path d="{poly}"/></clipPath><path d="{poly}" fill="#000" opacity=".35" transform="translate(3 3)"/><g clip-path="url(#rsg14c)"><path d="{poly}" fill="#f2ead8"/>'
    r += ''.join(f'<path d="M-10 {yy}h132" stroke="#9aa6b8" stroke-width="1"/>' for yy in (26, 44, 62, 80))
    r += f'<circle cx="0" cy="48" r="12" fill="none" stroke="{VIOL14}" stroke-width="2.4"/><circle cx="0" cy="48" r="7" fill="none" stroke="{VIOL14}" stroke-width="1.2"/><ellipse cx="0" cy="86" rx="9" ry="5.5" fill="#7a4a22" opacity=".55"/>'
    r += '<text x="16" y="16" font-family="Georgia" font-size="8.5" font-weight="bold" fill="#8a2a20">EL MONTE</text><text x="16" y="38" font-family="Georgia" font-size="7.5" fill="#2a1d10">Nº 1187</text>'
    r += '<text x="16" y="57" font-family="Georgia" font-size="7" font-style="italic" fill="#2a1d10">reloj de bolsillo</text><text x="16" y="75" font-family="Georgia" font-size="7" font-style="italic" fill="#2a1d10">de oro, con…</text>'
    r += '<path d="M88 0 L120 0 L120 34 Q104 30 96 18 Q92 8 88 0Z" fill="#2a1c12"/></g>'
    r += '<path d="M' + ' L'.join(f'{x} {y}' for x, y in pts) + '" stroke="#6a5a40" stroke-width="1" fill="none"/>'  # la esquina arrancada (fecha y hora)
    b += f'<g class="resg14" style="transform:translate(640px,200px)">{r}</g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .25, [(300,250,420,330,1),(700,250,160,160,.9)], [(400,-40,420,'warm',.25,0)], tono=.05))
SVG['talonario14'] = talonario14()

# ======================= DÍA 19: LA GAVIOTA =======================
G_BARCA = f'<g><path d="M70 60h110l-16 26h-80z" fill="none" stroke="{ink}" stroke-width="4"/><path d="M125 60v-46" stroke="{ink}" stroke-width="4"/><path d="M125 18l34 36h-34z" fill="none" stroke="{ink}" stroke-width="3"/><path d="M40 96q20 -8 40 0t40 0t40 0t40 0" stroke="{ink}" stroke-width="3" fill="none"/></g>'
SVG['periodico19'] = diario('Lunes, 19 de diciembre de 1927', 'IBARRA DA POR CERRADO EL CASO DEL FARERO',
  'El club prepara sus regatas', G_BARCA,
  ['El Club Náutico de Altamar celebrará','el día de Navidad sus tradicionales','regatas en la bahía. Este año, dicen,','con más barcas que nunca y con el','capitán del puerto como juez de salida.'],
  'Sigue la huelga en el muelle', G_ASAMBLEA,
  ['Los estibadores no vuelven al trabajo.','La conservera Arrieta, sin dueño desde','hace casi tres semanas, tiene la','producción parada y las cajas a medio','cargar en el muelle chico.'],
  [('CLUB NÁUTICO DE ALTAMAR', ['Regatas de Navidad, día 25.','Inscripciones en la caseta.']),
   ('PINTURAS ZURUTUZA', ['Pintura para barcas.','Blanca, verde y roja.'])],
  'ECOS DEL PUERTO',
  ['Al capitán del puerto, Don Ernesto Olaso,','se le ve estos días de muy mal humor.','Dicen que no duerme. Dicen que debe','dinero. Dicen tantas cosas…'],
  'Viento del sur. Bajamar a las 22:40.')

FERMIN_S = PJ.NF(PJ.sentado('#4a4a3a', True))
def club19():
    b = '<rect width="800" height="500" fill="#3a2c1e"/>' + ''.join(f'<path d="M{x} 0V420" stroke="#2e2216" stroke-width="3"/>' for x in range(0, 800, 34))
    b += '<rect y="420" width="800" height="80" fill="#2a1e14"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#20160e" stroke-width="2"/>' for y in (436, 456, 478))
    # la ventana: el puerto y, en la grada, la Gaviota
    b += '<rect x="300" y="80" width="230" height="150" fill="url(#skyD)"/><rect x="300" y="170" width="230" height="60" fill="#5a6a72"/>'
    b += '<g transform="translate(415 196) scale(.45)"><path d="M-60 0h120l-14 24h-92z" fill="#f0ece0"/><path d="M0 0v-56" stroke="#2a2622" stroke-width="3"/></g><rect x="300" y="203" width="230" height="27" fill="#5a6a72" opacity=".85"/>'
    b += '<rect x="300" y="80" width="230" height="150" fill="none" stroke="#5a4028" stroke-width="10"/><path d="M415 80v150M300 155h230" stroke="#5a4028" stroke-width="6"/>'
    # el tablero de llaves
    b += '<rect x="70" y="110" width="170" height="130" fill="#5a3e24" stroke="#3a2614" stroke-width="5"/><text x="155" y="130" text-anchor="middle" font-family="Georgia" font-size="11" fill="#e8dcc0" letter-spacing="1">LLAVES</text>'
    for k, n in enumerate(['SAN TELMO', 'ARANTZAZU', 'GAVIOTA', 'ITSASO', 'ESPERANZA', 'MIRENTXU']):
        x, y = 92 + (k % 3)*54, 150 + (k // 3)*44
        b += f'<circle cx="{x+10}" cy="{y}" r="2.5" fill="#c9a24a"/><rect x="{x-6}" y="{y+18}" width="34" height="9" fill="#efe6d0"/><text x="{x+11}" y="{y+25}" text-anchor="middle" font-family="Georgia" font-size="5" fill="#2a1d10">{n}</text>'
        if n != 'GAVIOTA': b += f'<path d="M{x+10} {y+2}v8" stroke="#8a8a80" stroke-width="2"/><circle cx="{x+10}" cy="{y+12}" r="3" fill="none" stroke="#8a8a80" stroke-width="1.6"/>'
    b += '<rect x="136" y="186" width="44" height="9" fill="#efe6d0" transform="rotate(-6 158 190)"/><text x="158" y="193" text-anchor="middle" font-family="Georgia" font-size="4.2" fill="#8a2a20" transform="rotate(-6 158 190)">EN CAPITANÍA</text>'
    # trofeos y una foto de regata
    b += '<rect x="580" y="96" width="160" height="8" fill="#5a3e24"/>' + ''.join(f'<path d="M{x} 96 l-8 -26 h22 l-8 26z" fill="#c9a24a"/><rect x="{x-6}" y="94" width="10" height="4" fill="#8a6a2a"/>' for x in (610, 660, 710))
    b += '<rect x="590" y="128" width="110" height="74" fill="#d8ccb0" stroke="#3a2614" stroke-width="5"/><path d="M600 180q40 -12 90 0" stroke="#6a7a82" stroke-width="2" fill="none"/><path d="M620 176l10 -30 10 30zM660 178l10 -26 10 26z" fill="#6a5a48"/>'
    # el atril con el registro de socios
    b += '<path d="M460 430 V330" stroke="#3a2614" stroke-width="8"/><path d="M420 330 L500 330 L508 300 L412 300Z" fill="#5a3e24"/><rect x="418" y="292" width="84" height="12" rx="2" fill="#e6dcc2" transform="rotate(-4 460 298)"/><path d="M460 292v12" stroke="#a89a7a" transform="rotate(-4 460 298)"/>'
    # Fermín, el conserje, en su mesa
    b += '<rect x="560" y="352" width="190" height="12" fill="#5a3e24"/><path d="M576 364V440M734 364V440" stroke="#3a2614" stroke-width="7"/>'
    b += fig(FERMIN_S, 690, 446, 1.3/1.6, True, who='Fermín, el conserje')
    b += '<rect x="586" y="342" width="30" height="12" fill="#efe6d0" transform="rotate(-8 600 348)"/>'
    # el periódico: abierto delante de la cara (leyendo) o ya bajado y doblado en la mesa
    lin = ''.join(f'<path d="M{632+k%2*0} {300+k*7}h14" stroke="#9a948a" stroke-width="1.6"/>' for k in range(6))
    b += ('<g class="diarioA19"><path d="M680 262 L622 270 L618 360 L676 362Z" fill="#e8e2d2"/><path d="M650 266 L648 361" stroke="#c8c0ae" stroke-width="1.5"/>'
          '<rect x="626" y="276" width="20" height="14" fill="#8a847a" transform="skewY(-8)"/>' + lin + ''.join(f'<path d="M655 {290+k*7}h16" stroke="#9a948a" stroke-width="1.6"/>' for k in range(8)) +
          '<circle cx="621" cy="318" r="4.5" fill="#c8a089"/><circle cx="678" cy="320" r="4.5" fill="#b38d77"/></g>')
    b += '<g class="diarioB19" style="display:none"><path d="M612 352 L668 350 L676 342 L620 344Z" fill="#e8e2d2"/><path d="M622 347 L670 345" stroke="#9a948a" stroke-width="1.4"/></g>'
    # Candela y Aitor
    b += fig(CAND_PS, 340, 470, 1.3/1.6, who='Candela')
    b += aitor_quieto(262, 476, .64)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .25, [(415,155,260,200,1),(460,330,300,200,.8)], [(415,155,300,'warm',.25,0)], tono=.05))
SVG['club19'] = club19()

def registro19():
    b = '<rect width="800" height="500" fill="#2a1c12"/><path d="M60 40 L400 56 L740 40 V470 L400 486 L60 470Z" fill="#3a2614"/>'
    b += '<path d="M70 48 L396 62 V476 L70 462Z" fill="#efe6d0"/><path d="M404 62 L730 48 V462 L404 476Z" fill="#ece3cc"/><path d="M400 58v422" stroke="#8a7a5a" stroke-width="3"/>'
    b += '<text x="232" y="96" text-anchor="middle" font-family="Georgia" font-size="17" font-weight="bold" fill="#2a1d10">SOCIOS · Cuotas de 1927</text>'
    socios = ['Cap. Ernesto Olaso', 'D. Julián Arrieta †', 'D. Íñigo Arrieta', 'Dr. Salazar', 'D. Tomás Iriondo', 'D. Ramón Ugalde', 'D. Andrés Zurutuza', 'D. Luis Echániz, notario', 'D. Patxi Goñi', 'D. Benito Amézaga']
    for k, n in enumerate(socios):
        y = 130 + k*30
        b += f'<text x="96" y="{y}" font-family="Georgia" font-size="15" font-style="italic" fill="#2a2a4a">{n}</text><text x="370" y="{y}" text-anchor="end" font-family="Georgia" font-size="13" fill="#2a2a4a">{"25 pts" if k != 8 else "—"}</text><path d="M90 {y+6}h284" stroke="#c8bca0" stroke-width="1"/>'
    b += '<text x="568" y="96" text-anchor="middle" font-family="Georgia" font-size="17" font-weight="bold" fill="#2a1d10">GASTOS DEL CLUB</text>'
    gastos = [('14-IV', 'Cabos alquitranados, hilo rojo', '(para la Gaviota)'), ('2-VI', 'Barniz y estopa', ''), ('11-IX', 'Vela nueva, San Telmo', ''), ('1-XII', 'Pintura blanca, Gaviota', '(una mano entera:'), ('', '', 'orden del Cap. Olaso)')]
    y = 134
    for f, t, n in gastos:
        if f: b += f'<text x="428" y="{y}" font-family="Georgia" font-size="13" fill="#2a2a4a">{f}</text>'
        b += f'<text x="488" y="{y}" font-family="Georgia" font-size="14" font-style="italic" fill="#2a2a4a">{t}</text>'
        if n: b += f'<text x="488" y="{y+18}" font-family="Georgia" font-size="12" font-style="italic" fill="#5a4a3a">{n}</text>'
        b += f'<path d="M424 {y+24}h292" stroke="#c8bca0" stroke-width="1"/>'
        y += 40
    b += '<text x="568" y="372" text-anchor="middle" font-family="Georgia" font-size="13" fill="#5a4a3a">La Gaviota: barca del club,</text><text x="568" y="392" text-anchor="middle" font-family="Georgia" font-size="13" fill="#5a4a3a">para uso de los socios.</text><text x="568" y="412" text-anchor="middle" font-family="Georgia" font-size="13" fill="#5a4a3a">Llave: en Capitanía.</text>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(b)
SVG['registro19'] = registro19()

AITOR_QT_SINMANO = AITOR_QT.replace('<circle cx="210" cy="322" r="9" fill="url(#skin)"/>', '')
def aitor_agachado(x, y, s=1, brazo=''):
    """Aitor de rodillas (una rodilla en el suelo), inclinado hacia delante; 'brazo' va encima (coordenadas de la figura, pies en 205,462)."""
    g = f'<g transform="translate({x-205*s} {y-462*s}) scale({s})">'
    g += '<clipPath id="agA19"><rect x="0" y="0" width="400" height="462"/></clipPath>'
    g += '<path d="M190 452 L128 458" stroke="#16181c" stroke-width="22" stroke-linecap="round"/><path d="M122 446 v14" stroke="#0c0d10" stroke-width="12" stroke-linecap="round"/>'  # la pierna de atrás, con la rodilla en el suelo
    g += '<path d="M205 428 L262 424 L266 452" stroke="#1c1f24" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M258 456 h32" stroke="#0c0d10" stroke-width="12" stroke-linecap="round"/>'  # la de delante
    g += f'<g clip-path="url(#agA19)"><g transform="rotate(20 200 410) translate(0 70)">{AITOR_QT_SINMANO}</g></g>'
    return g + brazo + '</g>'
# el brazo que rasca (coordenadas de la figura): del hombro a la mano, con la navaja
BRAZO19 = ('<g class="brazo19" style="transform-origin:247px 315px"><path d="M247 315 L288 390" stroke="#2f333a" stroke-width="20" stroke-linecap="round"/>'
           '<circle cx="291" cy="396" r="9" fill="#c8a089"/><path d="M296 399 l14 7" stroke="#d8dce0" stroke-width="3.4" stroke-linecap="round"/></g>')
def muelle19():
    b = '<rect width="800" height="500" fill="#0b1019"/><circle cx="660" cy="70" r="22" fill="#d8dccc" opacity=".8"/>'
    b += '<path d="M0 230 L120 200 L260 214 L380 190 L520 206 L660 196 L800 210 V260 H0Z" fill="#141a22"/>'  # el otro lado del puerto
    b += '<rect y="250" width="800" height="250" fill="#18242c"/>' + ''.join(f'<path d="M{-40+(k%2)*40} {270+k*22}q40 -5 80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0" stroke="#2a3a44" stroke-width="1.4" fill="none"/>' for k in range(10))
    # la Gaviota, recién pintada de blanco, abarloada al pantalán (la proa toca el final de las tablas)
    casco = '<path d="M-170 -60 L170 -60 Q190 -58 196 -46 L170 10 L-150 10 L-184 -46 Q-180 -60 -170 -60Z" fill="#f4f0e4"/>'
    casco += '<path d="M-184 -46 L196 -46" stroke="#cfc8b8" stroke-width="3"/><text x="40" y="-28" text-anchor="middle" font-family="Georgia" font-size="14" letter-spacing="2" fill="#8a8780">GAVIOTA</text>'
    g = '<g transform="translate(515 410)">' + casco
    g += '<path d="M0 -60 V-210" stroke="#2a2622" stroke-width="5"/><path d="M0 -196 h10 v6" stroke="#2a2622" stroke-width="2" fill="none"/>'
    rasp = '<g class="rasp19" style="display:none"><path d="M-156 -38 l34 -2 l3 12 l-36 2z" fill="#3a7a4a"/><path d="M-154 -35 l30 -2 M-153 -31 l31 -2 M-152 -27 l31 -1" stroke="#2a5a3a" stroke-width="1"/><path d="M-159 -40 l42 -3 l4 17 l-44 3z" fill="none" stroke="#f4f0e4" stroke-width="2" stroke-dasharray="2 3"/></g>'
    g += rasp
    g += '</g>'
    b += g
    b += '<rect y="404" width="800" height="96" fill="#18242c" opacity=".9"/>' + ''.join(f'<path d="M{(k%3)*30} {414+k*16}q40 -5 80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0" stroke="#2a3a44" stroke-width="1.4" fill="none"/>' for k in range(5))
    b += '<path d="M338 366 q-50 30 -100 28" stroke="#3a2a1a" stroke-width="3" fill="none"/><path d="M338 364 q-50 30 -100 28" stroke="#a01a14" stroke-width="1" stroke-dasharray="3 6" fill="none"/>'  # el cabo nuevo, con su hilo rojo
    # el pantalán
    b += '<path d="M0 400 L372 400 L372 418 L0 418Z" fill="#4a3a28"/>' + ''.join(f'<path d="M{x} 400v18" stroke="#2a1e14" stroke-width="2"/>' for x in range(0, 372, 22))
    b += '<path d="M0 418 L372 418 L362 500 L0 500Z" fill="#2a2018"/>' + ''.join(f'<rect x="{x}" y="418" width="10" height="82" fill="#1e1610"/>' for x in (40, 160, 290, 350))
    b += '<rect x="226" y="386" width="14" height="16" rx="4" fill="#2a2622"/>'
    b += '<g class="cand19">' + fig(CAND_PS, 150, 404, 1.3/1.6*.9, who='Candela') + '</g>'
    b += '<g class="ait19">' + aitor_quieto(80, 406, .64*.9) + '</g>'
    b += '<g class="aitK19" style="display:none">' + aitor_agachado(AIT19X, 406, .64*.9, BRAZO19) + '</g>'
    # el costado de la barca otra vez, por delante: cuando subimos, nos tapa de la borda para abajo
    b += '<g class="cascoF19" style="display:none"><g transform="translate(515 410)">' + casco + rasp + '</g><rect y="404" width="800" height="96" fill="#18242c" opacity=".9"/></g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .35, [(515,360,340,180,.9),(150,330,200,180,.8)], [(660,70,200,'warm',.12,0)], tono=.1))
AIT19X = 318
SVG['muelle19'] = muelle19()

# --- la trinca del banco de popa: un cabo liado entre cabillas que se pueden sacar y volver a clavar (puzle) ---
def cabo19():
    b = '<rect width="800" height="500" fill="#3a4a52"/>' + ''.join(f'<path d="M0 {y}q40 -6 80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0" stroke="#4a5a62" stroke-width="2" fill="none"/>' for y in range(20, 500, 34))
    b += '<rect x="150" y="50" width="500" height="400" rx="12" fill="#6a4a2a" stroke="#3a2614" stroke-width="12"/>' + ''.join(f'<path d="M156 {y}h488" stroke="#5a3e22" stroke-width="3"/>' for y in range(96, 450, 46))
    b += ''.join(f'<circle cx="{x}" cy="{y}" r="4" fill="#3a2614"/>' for x in range(190, 620, 40) for y in range(80, 430, 40))  # los agujeros del cabillero
    b += '<path d="M640 230 h40 v40 h-40" fill="none" stroke="#c9a24a" stroke-width="4"/><circle cx="672" cy="250" r="9" fill="none" stroke="#c9a24a" stroke-width="3"/>'  # el cierre de la tapa
    b += '<g class="cabo19"></g>'
    b += '<rect width="800" height="500" fill="url(#vig)" opacity=".6"/>'
    return wrap(b)
SVG['cabo19'] = cabo19()

def escondite19():
    b = '<rect width="800" height="500" fill="#1e150e"/><rect x="80" y="60" width="640" height="380" fill="#120c08" stroke="#5a3e24" stroke-width="14"/>'
    b += ''.join(f'<rect x="{110+k*58}" y="{320-(k%2)*8}" width="50" height="34" fill="#c9b48a" stroke="#6a5a3a" stroke-width="2"/><text x="{135+k*58}" y="{341-(k%2)*8}" text-anchor="middle" font-family="Georgia" font-size="7" fill="#5a2a1a">TABACO</text>' for k in range(4))  # paquetes de tabaco
    b += '<g transform="rotate(-6 210 180)"><rect x="140" y="120" width="140" height="100" fill="#efe6d0"/><text x="152" y="146" font-family="Georgia" font-size="11" font-style="italic" fill="#2a2a4a">12-XI · Bayona</text><text x="152" y="166" font-family="Georgia" font-size="11" font-style="italic" fill="#2a2a4a">26-XI · Biarritz</text><text x="152" y="190" font-family="Georgia" font-size="11" font-style="italic" font-weight="bold" fill="#2a2a4a">30-XI · entrega de M.</text></g>'
    b += '<g transform="translate(400 210)"><rect x="-26" y="-50" width="52" height="70" rx="4" fill="#2a2a2a"/><rect x="-18" y="-40" width="36" height="50" fill="#3a8a4a" opacity=".85"/><path d="M-10 -50 q10 -20 20 0" stroke="#2a2a2a" stroke-width="4" fill="none"/><path d="M-26 20 h52" stroke="#2a2a2a" stroke-width="6"/></g>'  # el farol de cristal verde
    b += '<path d="M440 170 L500 150 L540 160 L575 180 L610 160 L650 150 L708 172 L722 300 L690 306 L680 220 L676 340 L478 346 L470 224 L460 306 L428 300Z" fill="#1c2436"/><path d="M540 160 L575 230 L610 160" fill="#141a28"/><path d="M575 230 V344" stroke="#141a28" stroke-width="3"/>' + ''.join(f'<circle cx="{560}" cy="{180+k*40}" r="5" fill="#c9a24a"/><path d="M557 {180+k*40} l3 -3 3 3 M560 {177+k*40} v6" stroke="#5a4a1a" stroke-width="1"/>' for k in range(4))  # el chaquetón, con botones de ancla
    b += '<g transform="translate(610 380)"><ellipse rx="54" ry="16" fill="#1c2436"/><path d="M-40 -4 Q0 -40 40 -4Z" fill="#1c2436"/><path d="M-30 4 q30 16 60 0" stroke="#0e121c" stroke-width="8" fill="none"/><circle cy="-14" r="6" fill="#c9a24a"/></g>'  # la gorra de marino
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .3, [(400,250,380,260,1)], tono=.05))
SVG['escondite19'] = escondite19()

# ======================= DÍA 20: fuego en casa de los Goñi =======================
JOSEFA = PJ.NF(PJ.josefa); AMONA = PJ.NF(PJ.amona); MIREN = PJ.NF(PJ.miren); AMONA_M = PJ.NF(PJ.amona_manta)
PATXI = PJ.NF(PJ.patxi); PATXI_M = PJ.NF(PJ.patxi_manta); NINO = PJ.NF(PJ.nino); PERRO = PJ.NF(PJ.perro)
def aitor_vuelto(x, y, s=1):  # Aitor de pie mirando a la izquierda
    return f'<g transform="translate({2*x} 0) scale(-1 1)">{aitor_quieto(x, y, s)}</g>'
def llamas20(x, y, w, h, n=5):
    """Lengüetas de fuego que salen de un hueco (x,y = borde de abajo a la izquierda)."""
    s = ''
    for k in range(n):
        cx = x + w*(k+.5)/n; hh = h*(.6 + .4*((k*37) % 10)/10)
        s += f'<path class="a-llama" style="animation-delay:-{k*230}ms" d="M{cx-w/n*.6:.0f} {y} Q{cx-w/n*.5:.0f} {y-hh*.5:.0f} {cx:.0f} {y-hh:.0f} Q{cx+w/n*.5:.0f} {y-hh*.5:.0f} {cx+w/n*.6:.0f} {y}Z" fill="{("#ff8a20","#ffb040","#ff6a10")[k%3]}"/>'
        s += f'<path class="a-llama" style="animation-delay:-{k*170+90}ms" d="M{cx-w/n*.3:.0f} {y} Q{cx-w/n*.2:.0f} {y-hh*.3:.0f} {cx:.0f} {y-hh*.55:.0f} Q{cx+w/n*.2:.0f} {y-hh*.3:.0f} {cx+w/n*.3:.0f} {y}Z" fill="#ffe08a"/>'
    return s
def humo20(pts, op=.6):
    return '<g class="a-humo"><g filter="url(#b5)" opacity="%s">' % op + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.3:.0f}" fill="#4a4440"/>' for x, y, r in pts) + '</g></g>'

def casa20():  # la casa de siempre, de madrugada: por la ventana, el resplandor de un fuego junto al muelle
    c = noche()
    # un resplandor de fuego que tiembla en los cristales (el fuego no se ve) y un poco de luz que entra
    fuego = ('<defs><linearGradient id="fueV20" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff7a1a" stop-opacity=".75"/><stop offset=".6" stop-color="#ff9a3a" stop-opacity=".3"/><stop offset="1" stop-color="#ffb060" stop-opacity=".08"/></linearGradient></defs>'
             '<g class="a-fuego"><rect x="556" y="68" width="154" height="154" fill="url(#fueV20)"/></g>'
             '<g class="a-fuego2"><rect x="556" y="120" width="154" height="102" fill="#ff8a2a" opacity=".28"/></g>'
             '<g class="a-fuego"><circle cx="633" cy="230" r="230" fill="url(#warm)" opacity=".32"/></g>')
    return c.replace('<rect width="800" height="500" fill="url(#vig)"/></svg>', fuego + '<rect width="800" height="500" fill="url(#vig)"/></svg>')
SVG['casa20'] = casa20()

def goni20(arde=True):
    """La casa de los Goñi (estrecha, de pescadores) en la calle del muelle. arde=False: al amanecer, ya apagada."""
    b = ''
    piedra = '#3a2c24' if arde else '#2e2622'
    b += f'<path d="M170 440 V92 L300 36 L430 92 V440Z" fill="{piedra}"/>' + ''.join(f'<path d="M172 {y}H428" stroke="#2a2018" stroke-width="2"/>' for y in range(120, 440, 26))
    b += '<path d="M160 96 L300 30 L440 96" stroke="#241a14" stroke-width="12" fill="none"/>'
    # el desván con su puerta de carga y la viga de la polea
    b += '<rect x="276" y="70" width="48" height="50" fill="#1e140e"/><rect x="300" y="88" width="200" height="11" fill="#4a3424"/>'
    # ventana de arriba
    if arde:
        b += '<rect x="300" y="170" width="84" height="92" fill="#e08a40"/>' + humo20([(320, 190, 16), (360, 182, 14)], .5)
    else:
        b += '<rect x="300" y="170" width="84" height="92" fill="#120e0c"/>'
    b += '<rect x="300" y="170" width="84" height="92" fill="none" stroke="#1e140e" stroke-width="6"/><path d="M342 170v92" stroke="#1e140e" stroke-width="3"/><rect x="294" y="260" width="96" height="8" fill="#2a2018"/>'
    # planta baja: puerta y ventana
    b += '<rect x="212" y="338" width="58" height="102" fill="#2a1a10"/>' + ''.join(f'<path d="M{x} 338v102" stroke="#1a100a" stroke-width="2"/>' for x in (226, 241, 256))
    b += '<circle cx="208" cy="394" r="5" fill="none" stroke="#6a6a64" stroke-width="2.4"/><circle cx="276" cy="392" r="5" fill="none" stroke="#6a6a64" stroke-width="2.4"/>'
    if arde:
        b += '<rect x="318" y="350" width="80" height="62" fill="#ff7a20"/>' + llamas20(318, 412, 80, 60, 5) + llamas20(322, 352, 72, 70, 4)
        b += '<path d="M318 350 Q330 300 350 250 L380 250 Q392 300 398 350Z" fill="#1a1210" opacity=".5"/>'
        b += humo20([(360, 300, 34), (390, 230, 40), (350, 150, 46), (400, 80, 54), (330, 30, 60)], .75)
    else:
        b += '<rect x="318" y="350" width="80" height="62" fill="#0e0a08"/><path d="M318 350 Q330 290 352 230 L382 230 Q394 290 398 350Z" fill="#0c0a0a" opacity=".85"/>'
        b += '<path d="M212 338 Q230 300 250 280 L262 280 Q268 316 270 338Z" fill="#0c0a0a" opacity=".7"/>' + humo20([(370, 300, 18), (380, 250, 22)], .35)
    return b

def calle20(arde=True, zoom=1):
    b = f'<rect width="800" height="500" fill="{"#0a0d16" if arde else "#3a4250"}"/>'
    if not arde: b += '<rect y="0" width="800" height="260" fill="url(#skyD)" opacity=".55"/>'
    # el muelle y el agua, a la derecha
    b += f'<rect x="560" y="300" width="240" height="140" fill="{"#0e1822" if arde else "#3a4a52"}"/>' + ''.join(f'<path d="M560 {y}q30 -4 60 0t60 0t60 0t60 0" stroke="#2a3a44" stroke-width="1.4" fill="none"/>' for y in range(316, 440, 18))
    b += '<path d="M640 300 V170 M720 300 V196" stroke="#16181c" stroke-width="3"/><path d="M610 306 h70 l-10 12 h-50z M700 308 h50 l-8 10 h-36z" fill="#16181c"/>'
    # la casa vecina (izquierda) y la de los Goñi
    casas = '<rect x="0" y="130" width="170" height="310" fill="#1e1a18"/>' + ''.join(f'<rect x="{x}" y="{y}" width="34" height="46" fill="#0e0c0c"/>' for x in (30, 100) for y in (180, 280))
    casas += '<rect x="430" y="170" width="130" height="270" fill="#221c1a"/><rect x="470" y="220" width="40" height="50" fill="#0e0c0c"/>' if zoom == 1 else ''
    casas += goni20(arde)
    b += casas if zoom == 1 else f'<g transform="translate({300-300*zoom} {440-440*zoom}) scale({zoom})">{casas}</g>'
    # la calle
    b += f'<rect y="440" width="800" height="60" fill="{"#1e1a16" if arde else "#3a3630"}"/>' + ''.join(f'<path d="M{x} 446 q14 -6 28 0" stroke="#14100c" stroke-width="2" fill="none"/>' for x in range(0, 800, 34))
    return b

def fuego20():
    b = calle20(True)
    b += '<g class="a-brillo"><circle cx="350" cy="360" r="320" fill="url(#warm)" opacity=".6"/></g>'
    # la familia, asomada a la ventana de arriba
    b += '<clipPath id="ven20"><rect x="303" y="173" width="78" height="86"/></clipPath><g clip-path="url(#ven20)">'
    b += fig(PATXI, 320, 304, .4, who='Patxi Goñi') + fig(JOSEFA, 346, 300, .42, who='Josefa Goñi') + fig(NINO, 368, 284, .5, who='El crío')
    b += '</g>'
    # la polea con sus dos cestas (una a la altura de la ventana, otra en la calle)
    b += '<path d="M456 95 H500" stroke="#a8946a" stroke-width="2"/><path d="M456 104 V211 M500 104 V371" stroke="#a8946a" stroke-width="2"/>'
    b += ''.join(f'<circle cx="{x}" cy="104" r="9" fill="#2a2018" stroke="#6a5a44" stroke-width="3"/>' for x in (456, 500))
    for cx, y in ((456, 244), (500, 404)):
        b += f'<circle cx="{cx}" cy="{y-30}" r="3" fill="none" stroke="#a8946a" stroke-width="1.6"/><path d="M{cx-17} {y} L{cx} {y-28} L{cx+17} {y}" stroke="#a8946a" stroke-width="1.6" fill="none"/><path d="M{cx-19} {y-2} h38 l3 5 h-38z" fill="#9a7a4a"/><rect x="{cx-16}" y="{y+3}" width="38" height="4" fill="#5a4426"/>'
    # la puerta, abierta y ardiendo (al quitar el remo)
    b += ('<g class="puertaA20" style="display:none"><rect x="212" y="338" width="58" height="102" fill="#ff7a20"/>' + llamas20(212, 440, 58, 80, 4) + llamas20(214, 340, 54, 46, 3) +
          '<path d="M212 338 L196 332 L196 446 L212 440Z" fill="#2a1a10"/><path d="M204 335v108" stroke="#1a100a" stroke-width="2"/>' +
          humo20([(240, 320, 22), (250, 270, 28)], .6) + '<g class="a-brillo"><circle cx="241" cy="400" r="120" fill="url(#warm)" opacity=".6"/></g></g>')
    # el remo que atranca la puerta (y, quitado, en el suelo)
    b += '<g class="remo20"><path d="M196 396 L292 391" stroke="#8a6a3a" stroke-width="7" stroke-linecap="round"/><path d="M288 384 l28 -2 l2 16 l-28 2z" fill="#8a6a3a"/></g>'
    b += '<g class="remoS20" style="display:none"><path d="M120 458 L214 452" stroke="#8a6a3a" stroke-width="7" stroke-linecap="round"/><path d="M210 444 l28 -2 l2 16 l-28 2z" fill="#8a6a3a"/></g>'
    # los vecinos, en cadena con cubos desde el muelle
    for x, f in ((640, True), (700, True)):
        b += fig(PJ.depie('#2a2a30')(-1), x, 446, .66, True, who='Un vecino') + f'<path d="M{x-24} 398 l-9 0 l2 13 h10z" fill="#5a5a5a"/>'
    # Candela y Aitor, mirando a la casa
    b += fig(CAND_PS, 596, 448, .37, True, who='Candela') + aitor_vuelto(552, 450, .29)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .3, [(350, 330, 320, 260, 1), (640, 400, 160, 120, .5)], [(358, 380, 220, 'warm', .5, 0)], tono=.1))
SVG['fuego20'] = fuego20()

# --- el puzle de la polea: la fachada de cerca, la ventana arriba y la calle abajo; las cestas y la gente las mueve day20.js ---
P20 = {'padre': (PATXI, .57), 'madre': (JOSEFA, .57), 'nino': (NINO, .57), 'perro': (PERRO, .62)}
def polea20():
    b = '<rect width="800" height="500" fill="#0a0d16"/>'
    b += '<rect x="0" y="0" width="380" height="460" fill="#3a2c24"/>' + ''.join(f'<path d="M0 {y}H380" stroke="#2a2018" stroke-width="2"/>' for y in range(24, 460, 26))
    # la ventana de arriba, con el fuego ya dentro
    # la ventana de arriba (a escala de la gente), con el fuego dentro, y el balcón de madera donde esperan
    b += '<rect x="150" y="82" width="100" height="118" fill="#c86a2a"/>' + humo20([(180, 110, 18), (225, 100, 20)], .6) + llamas20(156, 200, 60, 40, 3)
    b += '<rect x="150" y="82" width="100" height="118" fill="none" stroke="#1e140e" stroke-width="6"/><path d="M200 82v118M150 140h100" stroke="#1e140e" stroke-width="3"/>'
    b += '<rect x="20" y="206" width="350" height="10" fill="#5a4026"/><rect x="20" y="216" width="350" height="6" fill="#3a2818"/>' + ''.join(f'<path d="M{x} 222 l-10 26" stroke="#3a2818" stroke-width="5"/>' for x in (60, 200, 340))
    # la planta baja ardiendo y la calle
    b += '<rect x="140" y="330" width="110" height="90" fill="#ff7a20"/>' + llamas20(140, 420, 110, 70, 5) + llamas20(146, 332, 98, 60, 4)
    b += '<rect x="140" y="330" width="110" height="90" fill="none" stroke="#1e140e" stroke-width="5"/>' + humo20([(195, 300, 30), (220, 260, 26)], .55)
    b += '<rect y="455" width="800" height="45" fill="#1e1a16"/>' + ''.join(f'<path d="M{x} 462 q14 -6 28 0" stroke="#14100c" stroke-width="2" fill="none"/>' for x in range(0, 800, 34))
    b += '<g class="a-brillo"><circle cx="190" cy="360" r="300" fill="url(#warm)" opacity=".55"/></g>'
    # la viga y la polea
    b += '<rect x="330" y="4" width="290" height="14" fill="#4a3424"/><path d="M403 18 H543" stroke="#a8946a" stroke-width="2.4"/>'
    b += ''.join(f'<path d="M{x} 18 v8" stroke="#3a2a1a" stroke-width="5"/><circle cx="{x}" cy="32" r="12" fill="#2a2018" stroke="#8a7454" stroke-width="4"/><circle cx="{x}" cy="32" r="3.5" fill="#8a7454"/>' for x in (403, 543))
    # lo que se mueve: cestas, cuerdas, gente y cosas (lo pinta day20.js)
    b += '<g class="polea20"></g>'
    # Aitor, abajo, sujetando la cuerda
    b += aitor_vuelto(700, 470, .6)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    extra = ''.join(f'<g id="p20{k}">{fig(g, 0, 0, s)}</g>' for k, (g, s) in P20.items())
    # tirados en el suelo, con equis en los ojos: las personas de lado; el perro, patas arriba
    X = lambda x, y: f'<path d="M{x-3.4:.1f} {y-3.4:.1f} l6.8 6.8 M{x+3.4:.1f} {y-3.4:.1f} l-6.8 6.8" stroke="#111" stroke-width="1.8"/>'
    for k, ex, ey in (('padre', 11, -135), ('madre', 10, -131), ('nino', 7, -70)):
        f = 1.6*P20[k][1]
        extra += f'<g id="p20X{k}"><g transform="translate(0 -13) rotate(-90)"><use href="#p20{k}"/>{X(ex*f, ey*f)}</g></g>'
    f = 1.6*P20['perro'][1]
    extra += f'<g id="p20Xperro"><g transform="translate(0 -36) rotate(180)"><use href="#p20perro"/>{X(19*f, -30*f)}</g></g>'
    return wrap(conluz(b, .2, [(190, 250, 320, 300, 1), (560, 250, 260, 300, .7)], [(190, 330, 260, 'warm', .4, 0)], tono=.08), extra)
SVG['polea20'] = polea20()

def despues20():  # la misma calle al amanecer, ya apagado el fuego (más de cerca)
    b = calle20(False, 1.7)
    b += '<rect x="151" y="266" width="98" height="174" fill="#0a0808"/>'  # la puerta, abierta y negra
    b += '<g><path d="M-60 476 L100 466" stroke="#8a6a3a" stroke-width="9" stroke-linecap="round"/><path d="M94 456 l40 -3 l3 22 l-40 3z" fill="#8a6a3a"/><text x="116" y="470" text-anchor="middle" font-family="Georgia" font-size="6" fill="#3a2410" transform="rotate(-4 116 468)">C.N.A.</text></g>'
    b += '<rect x="40" y="404" width="26" height="34" rx="3" fill="#7a6a4a"/><rect x="46" y="398" width="12" height="7" fill="#5a4a2a"/><path d="M44 414h18" stroke="#5a4a2a" stroke-width="2"/>'  # la lata de petróleo
    b += '<circle cx="266" cy="444" r="3.4" fill="#c9a24a"/><circle cx="266" cy="444" r="1.3" fill="#8a6a2a"/>'  # el botón, en el barro del umbral
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="4" fill="#2a3036" opacity=".8"/>' for x, y, r in ((300, 470, 40), (520, 480, 60), (160, 486, 30)))
    # la familia: la abuela en una caja de pescado, envuelta en una manta; Josefa de pie con la niña
    b += fig(PATXI_M, 318, 464, .7, who='Patxi Goñi') + fig(JOSEFA, 470, 468, .68, who='Josefa Goñi') + fig(NINO, 506, 470, .82, who='El crío') + fig(PERRO, 540, 472, .6, who='El perro')
    # el doctor, arrodillado junto a la abuela (aparece luego)
    b += '<g class="doc20" style="display:none">' + fig(PJ.NF(PJ.salazar_k), 376, 468, .62, who='Dr. Salazar') + '</g>'
    b += '<g class="docW20" style="display:none">' + fig(PJ.NF(PJ.salazar), 376, 468, .6, who='Dr. Salazar') + '</g>'  # el doctor llegando, de pie
    b += fig(CAND_PS, 676, 472, .66, True, who='Candela') + aitor_vuelto(604, 474, .51)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .12, [(400, 300, 400, 300, 1)], tono=.05))
SVG['despues20'] = despues20()

# ======================= DÍA 21: el sobre de Don Julián =======================
SVG['periodico21'] = diario('Miércoles, 21 de diciembre de 1927', 'ARDE LA CASA DE LOS GOÑI EN LA CALLE DEL PUERTO',
  'La familia, salvada por la polea', G_VENTANA,
  ['De madrugada ardió la casa de los Goñi,','la familia del muchacho que murió en','octubre en la máquina de la conservera.','Los vecinos los bajaron con la polea de','las redes. La puerta estaba atrancada.'],
  'La conservera, sin dueño', G_FABRICA,
  ['La conservera Arrieta sigue parada y','sus vagones, quietos en la vía muerta','desde la muerte de Don Julián. Nadie','sabe aún quién se hará cargo de ella','ni cuándo volverá a moverse la carga.'],
  [('CASINO DE ALTAMAR', ['Gran baile de Nochebuena.','Orquesta y cotillón.']),
   ('FERRETERÍA OLAZÁBAL', ['Cubos, cuerdas y poleas.','Precios de fábrica.'])],
  'ECOS DEL PUERTO',
  ['El capitán del puerto, Don Ernesto Olaso,','no ha pisado Capitanía en todo el día.','En el muelle se oye que la Guardia','Civil anda preguntando por barcas.'],
  'Mar rizada. Pleamar a las 3:20.')

# --- la vía muerta de la conservera, vista desde lo alto de la grúa: los vagones y la locomotora los pinta day21.js ---
def via21():
    b = '<rect width="800" height="500" fill="#4e463c"/>' + ''.join(f'<circle cx="{(k*137)%800}" cy="{(k*71)%500}" r="{1+k%3}" fill="#5e564a"/>' for k in range(160))
    def via(path):
        return (f'<path d="{path}" stroke="#3a3026" stroke-width="30" fill="none" stroke-dasharray="6 9"/>'
                f'<path d="{path}" stroke="#8a8a84" stroke-width="2.5" fill="none" transform="translate(0 -9)"/><path d="{path}" stroke="#8a8a84" stroke-width="2.5" fill="none" transform="translate(0 9)"/>')
    b += via('M10 250 H340')
    b += via('M330 250 C360 250 360 130 400 130 H770') + via('M330 250 H590') + via('M330 250 C360 250 360 370 400 370 H680')
    # topes al final de cada vía
    for x, y in ((768, 130), (588, 250), (678, 370)):
        b += f'<rect x="{x-6}" y="{y-20}" width="12" height="40" fill="#6a2a20"/><rect x="{x-12}" y="{y-22}" width="6" height="44" fill="#3a2a20"/>'
    # la aguja
    b += '<rect x="318" y="270" width="26" height="12" fill="#2a2420"/><path d="M331 276 l-10 -22" stroke="#c9a24a" stroke-width="4" stroke-linecap="round"/>'
    # el muelle de carga con su grúa, al fondo de la vía 3
    b += '<rect x="540" y="398" width="200" height="80" fill="#6a5a46"/><rect x="560" y="410" width="60" height="68" fill="#3a2e22"/><text x="660" y="450" text-anchor="middle" font-family="Georgia" font-size="13" fill="#e8dcc0" letter-spacing="2">ALMACÉN</text>'
    b += '<rect x="606" y="330" width="18" height="18" fill="#2a2420"/><path d="M615 339 L615 300 L700 300" stroke="#2a2420" stroke-width="8" fill="none"/><circle cx="615" cy="339" r="5" fill="#c9a24a"/>'
    b += '<text x="615" y="292" text-anchor="middle" font-family="Georgia" font-size="11" fill="#e8dcc0">GRÚA</text>'
    # rótulos de las vías
    for t, x, y in (('VÍA 1', 470, 100), ('VÍA 2', 470, 222), ('VÍA 3', 470, 405), ('VÍA DE MANIOBRAS', 150, 222)):
        b += f'<text x="{x}" y="{y}" font-family="Georgia" font-size="12" fill="#d8ccb0" letter-spacing="2">{t}</text>'
    # la pizarra del guardagujas
    b += '<g transform="rotate(-2 160 400)"><rect x="24" y="320" width="270" height="160" fill="#5a3e24"/><rect x="32" y="328" width="254" height="144" fill="#1e2a24"/>'
    for k, l in enumerate(['Estado de la vía · 30-XI', 'Vía 1: vacío · carbón · latas · sal', 'Vía 2: —', 'Vía 3: madera · cajas']):
        b += f'<text x="44" y="{356+k*30}" font-family="Georgia" font-style="italic" font-size="{14 if k else 13}" fill="#e8e4d8" opacity=".9">{l}</text>'
    b += '</g>'
    b += '<g class="via21"></g>'
    b += '<rect width="800" height="500" fill="url(#vig)" opacity=".6"/>'
    return wrap(b)
SVG['via21'] = via21()

# --- día 21: la báscula del muelle de la conservera, de noche. Sacos y balanza los pinta day21.js ---
def bascula21():
    b = '<rect width="800" height="500" fill="#0c0f18"/>'
    # pared del almacén y el muelle de carga (tablones)
    b += '<rect x="0" y="0" width="800" height="330" fill="#2c2620"/>' + ''.join(f'<path d="M{x} 0V330" stroke="#221d18" stroke-width="3"/>' for x in range(0, 800, 46))
    b += '<rect x="0" y="330" width="800" height="170" fill="#4a3a2a"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#3a2c1e" stroke-width="2"/>' for y in range(346, 500, 22))
    b += ''.join(f'<path d="M{(k*97)%800} {346+(k%7)*22}v22" stroke="#3a2c1e" stroke-width="2"/>' for k in range(30))
    b += '<rect x="0" y="326" width="800" height="8" fill="#5e4a34"/>'
    # el vagón de la sal, con la portezuela corrida
    b += '<rect x="520" y="40" width="282" height="270" fill="#4a2a1e"/>' + ''.join(f'<path d="M{x} 40V310" stroke="#3a2016" stroke-width="2"/>' for x in range(530, 800, 18))
    b += '<rect x="520" y="34" width="282" height="10" fill="#2a1a12"/><rect x="520" y="306" width="282" height="12" fill="#1e140e"/>'
    b += '<rect x="600" y="80" width="130" height="226" fill="#120c08"/>'
    b += ''.join(f'<path d="M600 {y}H730" stroke="#1e140e" stroke-width="2"/>' for y in range(110, 306, 28)) + '<path d="M600 80 L620 96 V306" stroke="#1a100a" stroke-width="3" fill="none"/>'
    b += '<rect x="732" y="76" width="70" height="234" fill="#5a3424" stroke="#2a1a12" stroke-width="3"/><path d="M732 72H802" stroke="#1a1a1a" stroke-width="5"/>'
    b += '<rect x="742" y="150" width="50" height="26" fill="#e8dcc0"/><text x="767" y="168" text-anchor="middle" font-family="Georgia" font-size="13" font-weight="bold" fill="#2a1d10">SAL</text>'
    b += '<text x="560" y="64" font-family="Georgia" font-size="11" fill="#c8b48a" letter-spacing="2">CONSERVAS ARRIETA</text>'
    # el farol colgado
    b += '<path d="M470 0V40" stroke="#1a1a1a" stroke-width="2"/><path d="M470 40 l-14 10 h28z" fill="#1e1a16"/><rect x="458" y="50" width="24" height="30" fill="#ffcf6a" opacity=".9"/><path d="M466 58 q4 -8 8 0 q0 10 -4 12 q-4 -2 -4 -12z" fill="#fff4c8"/><path d="M458 50v30M482 50v30M470 50v30" stroke="#1e1a16" stroke-width="2.5"/><rect x="454" y="80" width="32" height="6" rx="2" fill="#1e1a16"/><circle cx="470" cy="40" r="4" fill="none" stroke="#1e1a16" stroke-width="2"/>'
    # el pie de la báscula (la cruz y los platos los pinta day21.js)
    b += '<rect x="292" y="120" width="16" height="205" fill="#8a6a2a"/><rect x="296" y="120" width="4" height="205" fill="#c9a24a" opacity=".6"/>'
    b += '<path d="M240 340 Q300 312 360 340Z" fill="#6a4e1e"/><rect x="236" y="336" width="128" height="10" rx="3" fill="#5a4018"/>'
    b += '<path d="M300 92 l-9 20 h18z" fill="#c9a24a"/>'
    b += '<g class="basc21"></g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .25, [(470, 90, 420, 330, 1), (300, 250, 300, 260, .7)], [(470, 60, 240, 'warm', .5, 0)], tono=.08))
SVG['bascula21'] = bascula21()

# --- día 21: la tapia de atrás de la conservera, por donde entra la vía; el guarda, lejos, con su farol ---
def tapia21():
    b = '<rect width="800" height="500" fill="#0a0d18"/>' + ''.join(f'<circle cx="{(k*173)%800}" cy="{(k*59)%170}" r="{.6+k%2*.6}" fill="#cfd6ea" opacity=".5"/>' for k in range(40))
    b += '<circle cx="660" cy="70" r="22" fill="#e8e4d0" opacity=".85"/>'
    # los almacenes, al fondo, con la chimenea
    b += '<path d="M0 250 V170 h160 l40 -30 l40 30 h120 V250Z" fill="#161a24"/><rect x="420" y="110" width="22" height="140" fill="#161a24"/><path d="M380 250 V160 h300 V250Z" fill="#1a1e28"/>'
    b += '<text x="530" y="200" text-anchor="middle" font-family="Georgia" font-size="16" fill="#3a4050" letter-spacing="4">CONSERVAS ARRIETA</text>'
    # el guarda, lejos, con el farol, de espaldas, yéndose hacia los almacenes
    b += '<g class="guarda21" style="transition:transform 5s linear,opacity 1.2s ease 3.8s"><g transform="translate(600 262)"><ellipse cy="2" rx="10" ry="2" fill="#000" opacity=".5"/><path d="M-6 0 l2 -20 h8 l2 20z" fill="#2a2e3a"/><rect x="-7" y="-40" width="14" height="22" rx="3" fill="#323646"/><circle cy="-45" r="5" fill="#323646"/><path d="M-8 -48 h16 v-3 h-16z" fill="#2a2e3a"/>'
    b += '<path d="M7 -28 l4 8" stroke="#0c0e14" stroke-width="2"/><rect x="8" y="-22" width="6" height="8" fill="#ffcf6a"/></g>'
    b += '<g class="a-brillo"><circle cx="611" cy="244" r="70" fill="url(#warm)" opacity=".7"/></g></g>'
    # el suelo y la vía que entra por el portón
    b += '<rect y="250" width="800" height="250" fill="#1c1a18"/>'
    # la tapia, de ladrillo, con el portón de la vía cerrado con cadena
    b += '<rect x="0" y="290" width="800" height="120" fill="#3a2a22"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#2a1e18" stroke-width="2"/>' for y in range(302, 410, 14))
    b += ''.join(f'<path d="M{x+(0 if (y//14)%2 else 20)} {y}v14" stroke="#2a1e18" stroke-width="2"/>' for y in range(290, 410, 14) for x in range(0, 800, 40))
    b += '<rect x="0" y="284" width="800" height="8" fill="#4a3a30"/>'
    b += '<rect x="330" y="292" width="140" height="118" fill="#1a1612"/>' + ''.join(f'<path d="M{x} 292V410" stroke="#3a3a3a" stroke-width="5"/>' for x in range(340, 470, 16)) + '<path d="M330 330H470M330 380H470" stroke="#3a3a3a" stroke-width="5"/>'
    b += '<path d="M392 350 q8 12 16 0" stroke="#8a8a84" stroke-width="3" fill="none"/><rect x="394" y="356" width="12" height="12" rx="2" fill="#6a6a64"/>'
    # unas cajas viejas arrimadas a la tapia: por ahí se sube
    b += '<rect x="560" y="370" width="80" height="60" fill="#4a3624" stroke="#2a1e14" stroke-width="3"/><rect x="580" y="330" width="56" height="42" fill="#5a4230" stroke="#2a1e14" stroke-width="3"/><path d="M560 400h80M580 350h56" stroke="#2a1e14" stroke-width="2"/>'
    b += '<rect y="410" width="800" height="90" fill="#2a2620"/>' + ''.join(f'<ellipse cx="{(k*131)%800}" cy="{430+(k*17)%60}" rx="{8+k%5*3}" ry="2" fill="#3a342c"/>' for k in range(24))
    b += ''.join(f'<rect x="{400-(60+(y-410)*.9)}" y="{y}" width="{2*(60+(y-410)*.9)}" height="{6+(y-410)/12:.1f}" fill="#4a3a2a"/>' for y in (418, 440, 466))
    b += '<path d="M352 410 L300 500 M448 410 L500 500" stroke="#9a9a92" stroke-width="5"/>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .15, [(660, 70, 300, 200, .4)], [], tono=.1))
SVG['tapia21'] = tapia21()



def detencion21():  # de noche, a la puerta de Capitanía: se llevan a Olaso y a Mateo
    b = '<rect width="800" height="500" fill="#0a0d16"/>' + ''.join(f'<circle cx="{(k*97)%800}" cy="{(k*53)%160}" r="1" fill="#c8ccd8" opacity=".5"/>' for k in range(30))
    b += '<rect x="80" y="110" width="420" height="330" fill="#2a2a30"/><rect x="250" y="300" width="80" height="140" fill="#ffd28a"/><rect x="250" y="300" width="80" height="140" fill="url(#warm)" opacity=".5"/>'
    b += '<rect x="200" y="160" width="180" height="34" fill="#1a1a1e"/><text x="290" y="184" text-anchor="middle" font-family="Georgia" font-size="16" fill="#c9a24a" letter-spacing="3">CAPITANÍA</text>'
    b += ''.join(f'<rect x="{x}" y="230" width="44" height="54" fill="#141418"/>' for x in (120, 420))
    b += '<rect x="520" y="300" width="280" height="140" fill="#101a24"/><clipPath id="agua21"><rect x="520" y="300" width="280" height="140"/></clipPath><g clip-path="url(#agua21)"><g class="a-agua">' + ''.join(f'<path d="M{440-(k%2)*40} {y}q35 -4 70 0t70 0t70 0t70 0t70 0t70 0" stroke="#2a3a44" stroke-width="1.4" fill="none"/><path d="M{560+(k*53)%200} {y+4}h14" stroke="#ffd28a" stroke-width="1.2" opacity=".35"/>' for k, y in enumerate(range(316, 440, 18))) + '</g></g>'
    b += '<rect y="440" width="800" height="60" fill="#1e1a16"/>'
    b += '<rect x="600" y="200" width="6" height="240" fill="#08090b"/><rect x="594" y="190" width="18" height="16" fill="#ffd28a"/><g class="a-fuego2" style="animation-duration:2.6s"><circle cx="603" cy="200" r="90" fill="url(#warm)" opacity=".6"/></g>'
    # los guardias con Olaso, Ibarra mirando, Mateo esposado
    b += '<g class="grupoO21">' + fig(GUARDIA, 220, 452, .6, who='El guardia civil') + '<g class="olasoT21">' + fig(PJ.NF(PJ.olaso_pie), 300, 452, .64, who='Olaso') + '</g></g>'
    b += '<g class="mateoG21">' + fig(PJ.NF(lambda L: PJ.mateo_perfil(L)), 380, 452, .64, who='Mateo «el Rubio»') + '</g>'
    b += '<g class="ibarraG21">' + fig(IBARRA, 520, 456, .66, True, who='Comisario Ibarra') + '</g>'
    b += fig(CAND_PS, 640, 466, .66, True, who='Candela') + aitor_vuelto(716, 470, .5)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .3, [(290, 360, 260, 200, 1), (603, 330, 160, 160, .8)], [(290, 370, 200, 'warm', .4, 0)], tono=.1))
SVG['detencion21'] = detencion21()

# ======================= DÍA 22: intentan matar a Lola =======================
SVG['periodico22'] = diario('Jueves, 22 de diciembre de 1927', 'DETENIDOS EL CAPITÁN DEL PUERTO Y EL CAPATAZ DEL MUELLE',
  'Contrabando de tabaco', G_ESPOSAS,
  ['La Guardia Civil detuvo anoche al','capitán Olaso y a Mateo «el Rubio»','por contrabando. El comisario Ibarra','da por resuelta la muerte de Don','Julián: «Se pelearon por el dinero».'],
  'Regatas suspendidas', G_BARCA,
  ['Sin capitán del puerto que dé la','salida, el Club Náutico suspende sus','regatas de Navidad. La Gaviota, la','barca del club, queda amarrada','hasta nueva orden.'],
  [('CAFÉ ROYAL', ['Esta noche no canta Lola.','Se ruega disculpen.']),
   ('DR. R. SALAZAR', ['Dispensario del puerto.','Urgencias a cualquier hora.'])],
  'ECOS DEL PUERTO',
  ['En Capitanía, Ibarra ha mandado','registrar hasta los cajones. Dicen','que en el muelle hay quien respira','tranquilo… y quien no tanto.'],
  'Niebla al amanecer. Pleamar a las 4:10.')

LOLA_T = PJ.NF(PJ.lola_tumbada); LOLA_S = PJ.NF(PJ.lola_sentada)
def camerino22():
    c = camerino()
    frente = fig(LOLA, 190, 480, 1.45, who='Lola')
    assert frente in c
    b = ''
    # el diván, con Lola sin sentido (y, luego, sentada)
    b += '<path d="M20 330 Q14 300 40 300 Q60 300 60 330 L60 370 H20Z" fill="#5a2030"/>'  # el respaldo del diván, a la cabecera
    b += '<path d="M20 370 L330 370 Q346 372 344 392 L340 412 H20Z" fill="#5a2030"/><rect x="20" y="408" width="324" height="26" rx="6" fill="#4a1a26"/><path d="M34 434 v22 M330 434 v22" stroke="#2a1014" stroke-width="8"/>'
    b += '<ellipse cx="56" cy="360" rx="28" ry="12" fill="#c8a0a8"/>'  # el cojín
    b += '<g class="lolaT22">' + fig(LOLA_T, 190, 378, 1.0, who='Lola') + '</g>'
    b += '<g class="lolaS22" style="display:none">' + fig(LOLA_S, 110, 444, 1.1, who='Lola') + '</g>'
    # el pañuelo en el suelo
    b += '<path d="M300 458 q14 -10 30 -2 q8 8 -4 12 q-14 6 -26 -2z" fill="#f2ece0"/><path d="M306 456 q10 -4 18 0" stroke="#d8cfc0" stroke-width="1.4" fill="none"/><text x="322" y="467" font-size="9" font-family="serif" fill="#6a2a30">A</text>'
    # el doctor (llega luego), arrodillado junto al diván
    b += '<g class="doc22" style="display:none">' + fig(SALAZAR, 390, 472, 1.0, who='Dr. Salazar') + '</g>'
    c = c.replace(frente, b)
    # el ventanuco del callejón, abierto, con barro en el alféizar y una pisada debajo
    v = ('<rect x="512" y="64" width="78" height="150" fill="#16202a"/><path d="M512 64 h78 v150 h-78z" fill="none" stroke="#3a2420" stroke-width="6"/>'
         '<path d="M590 64 L626 76 V204 L590 214Z" fill="#4a2a24" stroke="#2a1416" stroke-width="2"/>'
         '<path class="a-olas" d="M520 70 q-10 60 6 140" stroke="#e8dcd0" stroke-width="10" fill="none" opacity=".35"/>'
         '<rect x="506" y="212" width="90" height="10" fill="#3a2420"/><path d="M520 212 q8 -6 16 0 q6 -4 12 0" fill="#4a3a26"/><path d="M552 214 q6 -4 12 0" fill="#4a3a26"/>'
         '<path d="M548 446 q-12 -2 -12 8 q0 10 14 8 q10 -1 8 -9 q-1 -6 -10 -7z" fill="#3a2e20" opacity=".8"/>' + ''.join(f'<circle cx="{540+(k%3)*6}" cy="{450+(k//3)*5}" r="1.4" fill="#1a140c"/>' for k in range(6)))
    c = c.replace('<rect y="430" width="800" height="70" fill="#1e0e10"/>', '<rect y="430" width="800" height="70" fill="#1e0e10"/>' + v, 1) if '<rect y="430" width="800" height="70" fill="#1e0e10"/>' in c else c
    # la trampilla del escenario y, junto a ella, el botón que se le cae al escapar (se ve después del apagón)
    tr = ('<rect x="705" y="436" width="80" height="30" fill="#140a08" stroke="#5a4028" stroke-width="3"/><path d="M712 451 h66" stroke="#2a1a10" stroke-width="2"/><circle cx="772" cy="451" r="2.4" fill="#8a6a40"/>'
          '<g class="boton22" style="display:none"><circle cx="688" cy="470" r="4.6" fill="#c9a24a" stroke="#6a5010" stroke-width="1.4"/><path d="M688 467 v6 M686 468.5 h4 M685.5 471.5 q2.5 2.5 5 0" stroke="#6a5010" stroke-width=".9" fill="none"/></g>')
    c = c[:c.rindex('</svg>')] + tr + '</svg>' if False else c.replace('<rect y="430" width="800" height="70" fill="#1e0e10"/>', '<rect y="430" width="800" height="70" fill="#1e0e10"/>' + tr, 1)
    return c
SVG['camerino22'] = camerino22()

def capitania22():
    # la mesa de Olaso en primer plano (cerca de la cámara); Ibarra, al fondo, junto al archivador, a su escala
    b = '<rect width="800" height="500" fill="#2a2a2e"/><rect width="800" height="360" fill="#34343a"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#2c2c32" stroke-width="2"/>' for y in range(40, 360, 40))
    b += '<rect y="356" width="800" height="144" fill="#262224"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#1e1a1c" stroke-width="2"/>' for y in range(372, 500, 20))
    # la ventana al puerto y un mapa de la bahía
    b += '<rect x="580" y="60" width="150" height="120" fill="#8aa0b0"/><rect x="580" y="132" width="150" height="48" fill="#5a7488"/><path d="M610 132 v-30 M690 132 v-46" stroke="#2a2a2e" stroke-width="3"/><path d="M580 60h150v120h-150z M655 60v120 M580 120h150" stroke="#1e1e22" stroke-width="5" fill="none"/>'
    b += '<rect x="280" y="70" width="150" height="104" fill="#d8ccb0"/><path d="M295 150 q30 -44 66 -30 q30 10 52 -8" stroke="#5a7488" stroke-width="3" fill="none"/><text x="355" y="90" text-anchor="middle" font-family="Georgia" font-size="10" fill="#3a2a1a" letter-spacing="2">BAHÍA DE ALTAMAR</text>'
    # el archivador del registro, contra la pared, con un cajón abierto
    b += '<rect x="40" y="236" width="104" height="124" fill="#4a3424"/>' + ''.join(f'<rect x="46" y="{244+k*29}" width="92" height="23" fill="#3a2818"/><circle cx="92" cy="{255+k*29}" r="2.4" fill="#c9a24a"/>' for k in range(4)) + '<rect x="40" y="270" width="112" height="20" fill="#5a4030"/><path d="M48 270 h84" stroke="#e8dcc0" stroke-width="4"/>'
    # Ibarra, al fondo, registrando, a escala con el archivador
    b += fig(IBARRA, 205, 382, .8, True, who='Comisario Ibarra')
    # la mesa de Olaso, en primer plano, con la Underwood
    b += '<path d="M236 330 H740 L760 374 H216Z" fill="#6a4628"/><path d="M216 374 H760 V500 H216Z" fill="#4a2e18"/><path d="M216 374 H760" stroke="#2a1a0e" stroke-width="4"/><path d="M236 420 H740 M236 466 H740" stroke="#3a2412" stroke-width="3"/><circle cx="488" cy="398" r="5" fill="#c9a24a"/><circle cx="488" cy="444" r="5" fill="#c9a24a"/>'
    b += ('<g transform="translate(430 366)"><path d="M-70 0 L-62 -38 H62 L70 0Z" fill="#1c1c1e"/><rect x="-80" y="-56" width="160" height="20" rx="8" fill="#141416"/>'
          '<rect x="-66" y="-152" width="132" height="100" fill="#f2ecdc"/><g class="papel22"></g>'
          + ''.join(f'<circle cx="{-54+c*12+r*4}" cy="{-24+r*9}" r="4.4" fill="#2a2a2c" stroke="#5a5a5e"/>' for r in range(3) for c in range(9)) + '</g>')
    # la nota de Anselmo, del expediente, encima de la mesa
    b += '<g transform="rotate(4 615 320)"><rect x="545" y="276" width="140" height="78" fill="#ece4d2"/>' + tinta18.usa('nota', 'No puedo vivir', 552, 300) + tinta18.usa('nota', 'con esta culpa.', 552, 318) + tinta18.usa('nota', 'Yo empujé a', 552, 336) + '</g>'
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .2, [(430, 290, 280, 200, 1), (655, 120, 140, 100, .8), (205, 300, 120, 140, .6)], [(430, 270, 220, 'warm', .3, 0)], tono=.08), tinta18.defs(('nota', 'olaso')))
SVG['capitania22'] = capitania22()

def ficha20():  # primer plano: la mano de Candela, abierta, con la ficha del Casino en la palma, al trasluz del quinqué
    import math
    b = '<rect width="800" height="500" fill="#0a0806"/>'
    # el quinqué
    b += '<g class="a-brillo"><circle cx="640" cy="230" r="260" fill="url(#warm)" opacity=".7"/></g>'
    b += '<path d="M600 420 h80 l-10 -30 h-60z" fill="#6a5030"/><path d="M618 390 q-14 -40 22 -60 q36 20 22 60z" fill="#e8d8b0" opacity=".25" stroke="#c8b890" stroke-width="2"/>'
    b += '<path class="a-parpadeo" d="M640 372 q-9 -16 0 -34 q9 18 0 34z" fill="#ffd070"/><path d="M640 370 q-4 -8 0 -16 q4 8 0 16z" fill="#fff4c8"/>'
    # la mano IZQUIERDA abierta, palma arriba (la derecha sujeta la lupa): se dibuja y se refleja
    b += '<g transform="translate(800 0) scale(-1 1)">'
    piel, borde = '#dcb498', '#8a6a5a'
    b += f'<path d="M352 500 Q348 456 336 424 Q326 384 338 336 Q356 306 400 304 Q444 306 458 338 Q468 384 456 424 Q446 456 444 500Z" fill="{piel}" stroke="{borde}" stroke-width="1.6"/>'
    for x, top, w, ang in ((350, 222, 18, -13), (376, 190, 20, -5), (403, 180, 21, 2), (430, 200, 19, 10)):
        b += f'<g transform="rotate({ang} {x} 330)"><path d="M{x-w/2} 330 L{x-w/2+1} {top+12} Q{x} {top-6} {x+w/2-1} {top+12} L{x+w/2} 330Z" fill="{piel}" stroke="{borde}" stroke-width="1.6"/>'
        b += f'<path d="M{x-w/2+4} {top+(318-top)*.38:.0f} q{w/2-4} 4 {w-8} 0 M{x-w/2+4} {top+(318-top)*.7:.0f} q{w/2-4} 4 {w-8} 0" stroke="#b8907a" stroke-width="1.3" fill="none"/></g>'
    b += f'<path d="M452 402 Q480 382 500 350 Q508 338 518 342 Q526 350 516 364 Q496 400 462 428Z" fill="{piel}" stroke="{borde}" stroke-width="1.6"/><path d="M484 374 q9 -4 14 -13" stroke="#b8907a" stroke-width="1.3" fill="none"/>'  # el pulgar
    b += '<path d="M348 404 Q390 420 440 396 M362 366 Q402 380 446 352" stroke="#b8907a" stroke-width="1.4" fill="none"/>'  # las líneas de la palma
    b += '</g>'
    # la ficha, tumbada en la palma: la cara con la «C» y, delante, el canto con la muesca y lo rayado (muy pequeño: hace falta la lupa)
    cx, cy, rx, ry = 400, 356, 62, 34
    b += f'<ellipse cx="{cx}" cy="{cy+12}" rx="{rx}" ry="{ry}" fill="#000" opacity=".25"/>'
    b += f'<path d="M{cx-rx} {cy} A{rx} {ry} 0 0 0 {cx+rx} {cy} V{cy+12} A{rx} {ry} 0 0 1 {cx-rx} {cy+12}Z" fill="#6a0c14"/>'  # el canto
    b += ''.join(f'<path d="M{cx+rx*math.cos(a):.1f} {cy+ry*math.sin(a):.1f} v12" stroke="#e8dcd0" stroke-width="5"/>' for a in [math.pi*(k+.5)/6 for k in range(6)])
    b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#a01a20"/>'
    b += ''.join(f'<path d="M{cx+rx*math.cos(a):.1f} {cy+ry*math.sin(a):.1f} L{cx+rx*.72*math.cos(a):.1f} {cy+ry*.72*math.sin(a):.1f}" stroke="#f2ece0" stroke-width="6"/>' for a in [k*math.pi/4 for k in range(8)])
    b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx*.6}" ry="{ry*.6}" fill="none" stroke="#f2ece0" stroke-width="2"/><text x="{cx}" y="{cy+9}" text-anchor="middle" font-family="Georgia" font-size="28" font-weight="bold" fill="#f2ece0" transform="scale(1 1)">C</text>'
    # la muesca, en el canto de delante a la derecha, y «Z. 29» rayado al lado
    tn = .62; nx, ny = cx+rx*math.cos(tn), cy+ry*math.sin(tn)
    b += f'<path d="M{nx-3:.1f} {ny-1:.1f} L{nx+3:.1f} {ny-2.5:.1f} L{nx+3:.1f} {ny+9:.1f} L{nx-3:.1f} {ny+10.5:.1f}Z" fill="#1e0408"/>'  # la muesca, en el canto
    tz = 1.05; zx, zy = cx+rx*math.cos(tz), cy+ry*math.sin(tz)
    b += f'<text x="{zx:.1f}" y="{zy+8.5:.1f}" text-anchor="middle" font-family="Georgia" font-size="6" fill="#ecd0c0" opacity=".85" letter-spacing=".4" transform="rotate(-12 {zx:.1f} {zy+8:.1f})">Z. 29</text>'  # rayado en el canto
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(b)
SVG['ficha20'] = ficha20()

# ======================= DÍA 23: caen las coartadas =======================
SVG['periodico23'] = diario('Viernes, 23 de diciembre de 1927', 'LOLA, LA DEL CAFÉ ROYAL, FUERA DE PELIGRO',
  'Un susto en la calle del Farol', G_VELA,
  ['Lola, la artista del Café Royal, fue','atacada de madrugada en su camerino.','El comisario Ibarra habla de «un','cliente celoso» y asegura que el caso','del farero sigue cerrado.'],
  'Bajamares de Navidad', G_OLAS,
  ['Estos días la mar baja como pocas','veces en el año. A la Punta se llega','andando por las rocas, dicen los','viejos, si uno sabe dónde pisar y','no se entretiene con la marea.'],
  [('COFRADÍA DE PESCADORES', ['Misa por los ahogados del año.','Sábado, a las ocho.']),
   ('EL ANCLA', ['Sidra, txakoli y sardinas.','Abierto hasta el cierre.'])],
  'ECOS DEL PUERTO',
  ['En El Ancla, Koldo, el de la guardia','de amarras, bebe más de la cuenta','desde que se llevaron a Olaso. Dicen','que duerme mal. Dicen…'],
  'Bajamar a las 13:40.')

KOLDO = PJ.NF(lambda L: PJ.estibador(L).replace('COL2', '#3a3024').replace('COL', '#4a3e30'))
def ancla23():
    t = SVG['taberna']
    k = fig(KOLDO, 600, 470, .95, True, who='Koldo')
    return t.replace('<rect width="800" height="500" fill="url(#vig)"', k + '<rect width="800" height="500" fill="url(#vig)"', 1) if '<rect width="800" height="500" fill="url(#vig)"' in t else t.replace('</svg>', k + '</svg>')
SVG['ancla23'] = ancla23()

# --- la Punta con la bajamar: rocas de distintas alturas; la marea sube y baja con cada paso (lo pinta day23.js) ---
PUNTA23 = {'cols': 7, 'rows': 4, 'x0': 130, 'y0': 170, 'dx': 88, 'dy': 82}
def punta23():
    b = '<rect width="800" height="500" fill="#9aa8a8"/><rect width="800" height="120" fill="#c8ccc4"/>'
    b += '<path d="M0 90 Q200 70 380 84 T800 76 V120 H0Z" fill="#7a8a8a"/>'  # el otro lado de la bahía
    # el acantilado de la Punta, a la derecha, con la boca de la cueva
    b += '<path d="M690 60 Q740 40 800 50 V500 H760 Q740 420 750 360 Q730 320 740 290 Q712 200 690 60Z" fill="#4a4640"/><path d="M730 240 Q760 214 790 244 L790 310 Q760 300 734 312Z" fill="#141210"/>'
    b += '<text x="760" y="232" text-anchor="middle" font-family="Georgia" font-size="11" fill="#e8e2d0" letter-spacing="2">CUEVA</text>'
    # la orilla de la izquierda (de donde salimos)
    b += '<path d="M0 120 H90 Q120 240 96 330 Q80 420 110 500 H0Z" fill="#8a7a5a"/>' + ''.join(f'<circle cx="{(k*37)%90}" cy="{140+(k*53)%340}" r="{2+k%3}" fill="#6a5a3a"/>' for k in range(30))
    # el agua (sube y baja: day23.js mueve su opacidad y la espuma)
    b += '<g class="agua23"></g>'
    b += '<g class="rocas23"></g>'
    b += '<g>' + aitor_quieto(50, 330, .26) + '</g>'
    b += '<rect width="800" height="500" fill="url(#vig)" opacity=".5"/>'
    return wrap(b, '<g id="cand23">' + fig(CAND_PS, 0, 0, .3, who='Candela') + '</g>')
SVG['punta23'] = punta23()


def faro_lejos(x, y, k=1, id='f'):
    """Un faro pequeño, lejos, de noche, con el haz girando (se estrecha y se ensancha) y el destello cuando apunta hacia aquí."""
    st = (f'<style>@keyframes hz{id}{{0%{{transform:scaleX(1)}}25%{{transform:scaleX(.04)}}50%{{transform:scaleX(-1)}}75%{{transform:scaleX(.04)}}100%{{transform:scaleX(1)}}}}'
          f'@keyframes fl{id}{{0%,18%,32%,68%,82%,100%{{opacity:.15}}25%,75%{{opacity:1}}}}'
          f'.hz{id}{{transform-box:view-box;transform-origin:{x}px {y-34*k}px;animation:hz{id} 8s linear infinite}}.fl{id}{{animation:fl{id} 8s linear infinite}}</style>')
    t = (f'<path d="M{x-6*k} {y} L{x-4*k} {y-30*k} H{x+4*k} L{x+6*k} {y}Z" fill="#d8d2c4"/><path d="M{x-4.6*k} {y-12*k} h{9.2*k} v{4*k} h{-9.2*k}z M{x-5.4*k} {y-4*k} h{10.8*k} v{3*k} h{-10.8*k}z" fill="#8a2a2a"/>'
         f'<rect x="{x-4*k}" y="{y-38*k}" width="{8*k}" height="{8*k}" fill="#fff4c8"/><path d="M{x-5*k} {y-38*k} L{x} {y-44*k} L{x+5*k} {y-38*k}Z" fill="#2a2a2e"/>')
    haz = f'<g class="hz{id}"><path d="M{x} {y-34*k} L{x+260*k} {y-58*k} L{x+260*k} {y-10*k}Z" fill="#fff4c8" opacity=".28"/><path d="M{x} {y-34*k} L{x+180*k} {y-44*k} L{x+180*k} {y-24*k}Z" fill="#fff8e0" opacity=".25"/></g>'
    fl = f'<circle class="fl{id}" cx="{x}" cy="{y-34*k}" r="{16*k}" fill="url(#warm)"/><circle class="fl{id}" cx="{x}" cy="{y-34*k}" r="{4*k}" fill="#fffbe8"/>'
    return st + haz + t + fl

def cueva23():
    b = '<rect width="800" height="500" fill="#0e0c0a"/><path d="M0 0 H800 V60 Q600 20 400 40 Q200 20 0 70Z" fill="#1e1a16"/><path d="M0 500 V430 Q200 410 400 420 Q600 410 800 440 V500Z" fill="#2a2420"/>'
    b += '<path d="M640 60 Q760 120 780 260 Q790 380 700 430 L800 430 V0 H620Z" fill="#26221e"/>'
    # la boca de la cueva, a la izquierda: el mar de noche y, al otro lado de la bahía, el faro
    b += '<defs><clipPath id="boca23"><path d="M0 432 L6 396 L-4 352 L14 318 L6 284 L28 246 L22 214 L44 186 L52 150 L78 138 L92 112 L118 120 L136 98 L158 118 L184 116 L190 148 L214 170 L206 204 L228 236 L218 268 L236 300 L224 336 L240 372 L222 404 L230 432Z"/></clipPath></defs>'
    b += ('<g clip-path="url(#boca23)"><rect x="0" y="100" width="240" height="340" fill="#16203a"/>'
          + ''.join(f'<circle cx="{20+(k*37)%200}" cy="{120+(k*23)%120}" r="1" fill="#e8eef8" opacity=".7"/>' for k in range(16))
          + '<rect x="0" y="300" width="240" height="140" fill="#0e1828"/>' + ''.join(f'<path d="M{10+(k*41)%210} {312+(k*13)%110} h{14+k%3*6}" stroke="#4a6080" stroke-width="1.5" opacity=".6"/>' for k in range(14))
          + '<path d="M30 300 Q60 270 90 282 Q110 272 130 300Z" fill="#0a0e16"/>' + faro_lejos(78, 284, .9, 'c23') + '</g>')
    b += '<path d="M0 432 L6 396 L-4 352 L14 318 L6 284 L28 246 L22 214 L44 186 L52 150 L78 138 L92 112 L118 120 L136 98 L158 118 L184 116 L190 148 L214 170 L206 204 L228 236 L218 268 L236 300 L224 336 L240 372 L222 404 L230 432" fill="none" stroke="#0e0c0a" stroke-width="14"/>'
    b += '<path d="M60 128 l8 30 l6 -24 l10 18 l4 -26z M150 108 l6 22 l8 -18 l6 26 l6 -28z M196 160 l-6 20 l14 -6z" fill="#0e0c0a"/>'
    b += '<path d="M-4 432 Q30 400 70 418 Q96 400 120 424 L120 440 H-4Z M170 440 Q190 410 222 416 Q236 420 244 440Z" fill="#1a1612"/><path d="M8 428 Q34 408 64 420" stroke="#2a2420" stroke-width="3" fill="none"/>'
    # cajas vacías y redes: lo que queda del alijo
    for x, y, t in ((420, 380, 'ENVASES VACÍOS'), (500, 392, 'CONSERVAS ARRIETA'), (460, 330, '')):
        b += f'<rect x="{x}" y="{y}" width="90" height="46" fill="#6a5030" stroke="#3a2a1a" stroke-width="2"/><path d="M{x} {y+16}h90M{x} {y+32}h90" stroke="#4a3820" stroke-width="2"/>'
        if t: b += f'<text x="{x+45}" y="{y+28}" text-anchor="middle" font-family="Georgia" font-size="7.5" fill="#e8dcc0">{t}</text>'
    b += '<path d="M600 300 q60 40 100 120" stroke="#5a5040" stroke-width="3" fill="none" stroke-dasharray="6 4"/>'
    # el farol del carabinero y su caseta de tablas
    b += '<rect x="230" y="250" width="140" height="180" fill="#3a3024"/><rect x="250" y="290" width="50" height="40" fill="#ffd28a" opacity=".85"/>'
    b += '<g class="a-brillo"><circle cx="290" cy="380" r="200" fill="url(#warm)" opacity=".55"/></g>'
    b += fig(GUARDIA, 330, 440, .66, True, who='El carabinero')
    b += fig(CAND_PS, 560, 452, .62, True, who='Candela') + aitor_vuelto(640, 456, .48)
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .25, [(290, 360, 260, 220, 1), (120, 280, 140, 190, .85)], [(290, 380, 200, 'warm', .4, 0)], tono=.1))
SVG['cueva23'] = cueva23()

def cofradia23():
    # la sala de la cofradía: tablones, redes con corchos, remos, barriles; al fondo, el portón abierto al puerto y el faro girando
    b = '<rect width="800" height="500" fill="#241c16"/><rect width="800" height="360" fill="#3a2c20"/>' + ''.join(f'<path d="M{x} 0V360" stroke="#2e2218" stroke-width="3"/>' for x in range(0, 800, 38))
    b += '<rect y="356" width="800" height="144" fill="#2a2018"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#201810" stroke-width="2"/>' for y in range(372, 500, 20))
    # el portón grande, abierto: la noche, el puerto, las barcas amarradas y el faro
    b += '<defs><clipPath id="porton23"><rect x="520" y="104" width="92" height="258"/></clipPath></defs><g clip-path="url(#porton23)">'
    b += '<rect x="470" y="100" width="190" height="262" fill="#141c30"/>' + ''.join(f'<circle cx="{478+(k*29)%176}" cy="{110+(k*17)%110}" r="1" fill="#e8eef8" opacity=".7"/>' for k in range(18))
    b += '<rect x="470" y="262" width="190" height="100" fill="#0c1424"/>' + ''.join(f'<path d="M{476+(k*37)%170} {272+(k*11)%80} h{12+k%3*6}" stroke="#4a6080" stroke-width="1.4" opacity=".6"/>' for k in range(12))
    b += '<path d="M540 262 Q566 240 600 250 V262Z" fill="#080c14"/>' + faro_lejos(568, 252, .9, 'k23')
    b += '<path d="M490 300 q22 10 44 0 l-4 10 h-36z M548 318 q18 8 36 0 l-3 8 h-30z" fill="#06080e"/><path d="M512 300 V270 M566 318 V292" stroke="#06080e" stroke-width="2"/></g>'
    b += '<rect x="458" y="88" width="214" height="16" fill="#4a3424"/><rect x="458" y="100" width="14" height="262" fill="#4a3424"/><rect x="658" y="100" width="14" height="262" fill="#4a3424"/>'
    b += '<path d="M472 104 L520 116 V350 L472 362Z" fill="#3a2818" stroke="#2a1c10" stroke-width="2"/><path d="M658 104 L612 116 V350 L658 362Z" fill="#3a2818" stroke="#2a1c10" stroke-width="2"/>'
    b += '<rect x="470" y="56" width="190" height="26" fill="#d8ccb0"/><text x="565" y="74" text-anchor="middle" font-family="Georgia" font-size="10" fill="#3a2a1a" letter-spacing="2">COFRADÍA · ALTAMAR</text>'
    # las redes colgadas con sus corchos, a la izquierda
    red = ''.join(f'<path d="M{x} 60 Q{x+10} 180 {x-6} 300" stroke="#8a7a5a" stroke-width="1.2" fill="none" opacity=".8"/>' for x in range(40, 260, 14))
    red += ''.join(f'<path d="M30 {y} Q150 {y+18} 270 {y}" stroke="#8a7a5a" stroke-width="1.2" fill="none" opacity=".8"/>' for y in range(70, 300, 16))
    b += '<path d="M24 56 H276" stroke="#4a3424" stroke-width="6"/>' + red + ''.join(f'<ellipse cx="{36+k*30}" cy="{60+(k%2)*6}" rx="7" ry="5" fill="#c8a060"/>' for k in range(9))
    # remos cruzados y un salvavidas, a la derecha
    b += '<path d="M700 70 L780 300 M780 70 L700 300" stroke="#8a6a3a" stroke-width="7"/><path d="M692 50 l16 30 l-10 4z M788 50 l-16 30 l10 4z" fill="#8a6a3a"/>'
    b += '<circle cx="740" cy="200" r="26" fill="none" stroke="#e8e0d0" stroke-width="12"/><path d="M740 174 v10 M740 216 v10 M714 200 h10 M756 200 h10" stroke="#a83030" stroke-width="12"/>'
    # barriles y un rollo de cabo
    for x, y in ((70, 470), (140, 476), (104, 404)):
        b += f'<ellipse cx="{x}" cy="{y}" rx="34" ry="8" fill="#000" opacity=".35"/><path d="M{x-30} {y} Q{x-36} {y-36} {x-30} {y-72} H{x+30} Q{x+36} {y-36} {x+30} {y}Z" fill="#6a4426" stroke="#3a2412" stroke-width="2"/><path d="M{x-33} {y-18} H{x+33} M{x-33} {y-54} H{x+33}" stroke="#2a2a2a" stroke-width="4"/><ellipse cx="{x}" cy="{y-72}" rx="30" ry="6" fill="#7a5030"/>'
    b += ''.join(f'<ellipse cx="720" cy="{470-k*5}" rx="{40-k*3}" ry="{9-k*.6:.1f}" fill="none" stroke="#a89060" stroke-width="4"/>' for k in range(5))
    # la mesa del secretario, con el libro de la cofradía abierto (pequeño) y un quinqué
    b += '<rect x="230" y="356" width="200" height="12" fill="#5a3a20"/><rect x="240" y="368" width="10" height="100" fill="#3a2414"/><rect x="410" y="368" width="10" height="100" fill="#3a2414"/>'
    b += '<path d="M276 354 L320 357 L364 354 L362 330 L320 333 L278 330Z" fill="#ece4d0" stroke="#a89a7a"/><path d="M320 333 V357" stroke="#a89a7a"/>' + ''.join(f'<path d="M{284+(k%2)*42} {338+(k//2)*5} h{28-(k%3)*4}" stroke="#6a5a44" stroke-width="1"/>' for k in range(8))
    b += '<g transform="translate(400 356)"><path d="M-8 0 h16 l-3 -12 h-10z" fill="#6a5030"/><path class="a-parpadeo" d="M0 -15 q-3 -7 0 -14 q3 7 0 14z" fill="#ffd070"/></g>'
    b += fig(PJ.NF(PJ.depie('#2a2e36', True)), 450, 466, .7, True, who='El secretario de la cofradía')
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .22, [(330, 340, 220, 160, 1), (565, 230, 150, 180, .9), (150, 200, 180, 200, .5), (740, 200, 100, 140, .5)], [(400, 330, 170, 'warm', .3, 0)], tono=.08))
SVG['cofradia23'] = cofradia23()

def dispensario23():  # el dispensario sin el doctor; en el mostrador, su Underwood
    d = dispensario(False)
    tm = ('<g transform="translate(430 440)"><path d="M-56 0 L-50 -30 H50 L56 0Z" fill="#1c1c1e"/><rect x="-64" y="-44" width="128" height="16" rx="7" fill="#141416"/>'
          '<rect x="-66" y="-120" width="132" height="80" fill="#f2ecdc"/><g class="papel23"></g><defs>' + tinta18.defs(('nota',)) + '</defs></g>')
    return d.replace('<rect width="800" height="500" fill="url(#vig)" opacity=".7"/>', tm + '<rect width="800" height="500" fill="url(#vig)" opacity=".7"/>', 1)
SVG['dispensario23'] = dispensario23()

# ================= Día 24: Nochebuena =================
SVG['periodico24'] = diario('Sábado, 24 de diciembre de 1927', 'NOCHEBUENA EN EL PALACETE ARRIETA',
  'Doña Leonor mantiene la cena', G_VELA,
  ['Como cada año hacía Don Julián, la','viuda reúne esta noche a la mesa a las','personalidades de Altamar: el doctor','Salazar, el comisario Ibarra y la','familia. «Él lo habría querido así.»'],
  'Ibarra: «Mañana, novedades»', G_ESPOSAS,
  ['El comisario Ibarra no suelta prenda:','«Mañana habrá novedades. Esta noche,','Nochebuena». Olaso y Mateo pasarán','las fiestas en el calabozo, a la','espera de su traslado.'],
  [('CONFITERÍA ECHEVERRÍA', ['Turrón, mazapán y','castañas de Nochebuena.']),
   ('PESCADERÍA LA BAHÍA', ['Besugo fresco del día.','Se reserva por encargo.'])],
  'ECOS DEL PUERTO',
  ['Esta noche no saldrá ni una barca. La','cofradía cierra a las cinco y en la','iglesia del puerto habrá misa del gallo','a las doce. Dicen que nevará.'],
  'Misa del gallo a las doce.')

def _sentado_pj(col, cabeza):
    return lambda L: PJ.sentado(col, False)(L) + cabeza
_IB_CAB = '<path d="M-9 -128 Q-8 -141 4 -140 Q15 -140 17 -131 Q8 -135 -2 -131Z" fill="#2a2a2a"/><path d="M8 -118 q6 -3 12 1 q-6 3 -12 -1z" fill="#3a3a3a"/>'
IBARRA_S = _sentado_pj('#4a3a28', _IB_CAB)
_LEO_CAB = ('<path d="M-10 -126 Q-10 -142 4 -142 Q16 -142 17 -130 Q8 -136 -2 -132 Q-6 -126 -6 -118 Q-12 -116 -10 -126Z" fill="#2a2222"/>'
            '<circle cx="-8" cy="-128" r="6" fill="#2a2222"/><path d="M-14 -138 Q2 -150 18 -134 Q22 -110 14 -96 L-14 -96 Q-18 -116 -14 -138Z" fill="#000" opacity=".28"/>')
LEONOR_S = _sentado_pj('#141113', _LEO_CAB)

def salon24():
    b = '<rect width="800" height="500" fill="#3a2a22"/>'
    # pared con papel pintado y zócalo de madera
    b += '<rect width="800" height="330" fill="#4a3428"/>' + ''.join(f'<path d="M{x} 0V330" stroke="#3e2c22" stroke-width="10" opacity=".5"/>' for x in range(20, 800, 48))
    b += ''.join(f'<circle cx="{x+24}" cy="{y}" r="3" fill="#6a4a34" opacity=".6"/>' for x in range(0, 800, 48) for y in range(40, 300, 52))
    b += '<rect y="250" width="800" height="90" fill="#3a2418"/><path d="M0 250H800" stroke="#24160e" stroke-width="5"/>' + ''.join(f'<rect x="{x}" y="262" width="86" height="66" fill="none" stroke="#2a1a10" stroke-width="3"/>' for x in range(12, 800, 100))
    b += '<rect y="330" width="800" height="170" fill="#2a1a12"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#20140c" stroke-width="2"/>' for y in range(350, 500, 22))
    # chimenea encendida, con la guirnalda
    b += '<rect x="20" y="160" width="140" height="170" fill="#6a5a4a"/><rect x="10" y="150" width="160" height="16" fill="#7a6a58"/><rect x="44" y="200" width="92" height="130" fill="#120a06"/>'
    b += '<g class="a-llama"><path d="M56 330 q10 -40 22 -10 q8 -36 20 -4 q10 -30 22 6 q6 -20 12 8z" fill="#ff8a20"/><path d="M70 330 q8 -24 16 -4 q8 -22 16 2 q6 -14 10 2z" fill="#ffd27a"/></g>'
    b += '<path d="M10 150 q20 14 40 0 q20 14 40 0 q20 14 40 0 q20 14 40 0" stroke="#2e5a2e" stroke-width="9" fill="none"/>' + ''.join(f'<circle cx="{x}" cy="160" r="4" fill="#b02020"/>' for x in (30, 70, 110, 150))
    b += '<g transform="translate(60 132)"><rect x="-4" y="0" width="8" height="18" fill="#e8e0c8"/><path class="a-parpadeo" d="M0 -2 q-3 -7 0 -12 q3 5 0 12z" fill="#ffd070"/></g><g transform="translate(120 132)"><rect x="-4" y="0" width="8" height="18" fill="#e8e0c8"/><path class="a-parpadeo" d="M0 -2 q-3 -7 0 -12 q3 5 0 12z" fill="#ffd070"/></g>'
    # el retrato de Don Julián, con crespón negro
    b += '<rect x="330" y="40" width="110" height="140" fill="#6a4a1a"/><rect x="340" y="50" width="90" height="120" fill="#2a2420"/><circle cx="385" cy="96" r="22" fill="#8a7a68"/><path d="M355 170 q30 -50 60 0" fill="#1a1612"/><path d="M330 40 l40 40 M440 40 l-40 40" stroke="#0a0a0a" stroke-width="8"/>'
    # ventana con nieve
    b += '<rect x="560" y="50" width="150" height="190" fill="#1a2232"/>' + ''.join(f'<circle cx="{560+(k*37)%150}" cy="{50+(k*53)%190}" r="1.6" fill="#e8eef8" opacity=".8"/>' for k in range(30))
    b += '<path d="M635 50V240M560 145H710" stroke="#2a1a10" stroke-width="7"/><rect x="552" y="44" width="166" height="202" fill="none" stroke="#2a1a10" stroke-width="9"/>'
    b += '<path d="M540 40 q20 120 0 220 h30 q-10 -110 0 -220z M730 40 q-20 120 0 220 h-30 q10 -110 0 -220z" fill="#5a1a1a"/>'
    # comensales al otro lado de la mesa (sentados; la mesa los tapa de cintura para abajo)
    b += fig(PJ.NF(PJ.clara, 1), 262, 430, 1/1.6, who='Clara Arrieta', cls='c24clara" style="transition:transform .6s ease,opacity 1s')
    b += fig(PJ.NF(PJ.inigo, 1), 344, 430, 1/1.6, who='Íñigo Arrieta', cls='c24inigo" style="transition:transform .6s ease,opacity 1s')
    b += fig(PJ.NF(PJ.lola, 1), 428, 432, 1/1.6, who='Lola', cls='c24lola" style="transition:transform .6s ease,opacity 1s')
    _sal = PJ.salazar(1); _sal = _sal[:_sal.index('<ellipse cx="0" cy="-138"')] + '<path d="M-13 -132 Q-12 -145 0 -144 Q12 -145 13 -132 Q6 -138 0 -137 Q-6 -138 -13 -132Z" fill="#b8b4ac"/>'
    b += fig(f'<g transform="scale(1.6)">{_sal}</g>', 512, 446, 1/1.6, who='Dr. Salazar', cls='doc24s" style="transition:transform .6s ease,opacity 1s')
    # Leonor, en la cabecera (izquierda), de perfil; Ibarra en la otra punta
    b += fig(PJ.NF(LEONOR_S, 1), 168, 468, 1.15/1.6, who='Doña Leonor', cls='c24leonor" style="transition:transform .6s ease,opacity 1s')
    b += fig(PJ.NF(IBARRA_S, 1), 604, 468, 1.15/1.6, True, who='Comisario Ibarra', cls='c24ibarra" style="transition:transform .6s ease,opacity 1s')
    # la mesa, con el mantel
    b += '<path d="M196 352 H574 L584 392 H186Z" fill="#e8e2d2"/><path d="M186 392 H584 V448 H186Z" fill="#d8d0bc"/>' + ''.join(f'<path d="M{x} 392 q4 28 0 56" stroke="#bfb6a0" stroke-width="2" fill="none"/>' for x in range(204, 584, 26))
    b += '<path d="M186 448 q14 6 28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t28 0 t26 0" stroke="#bfb6a0" stroke-width="2" fill="none"/>'
    # cosas de la mesa: candelabro, besugo, platos, copas, botella, turrón
    b += '<g transform="translate(386 372)"><rect x="-3" y="-40" width="6" height="40" fill="#c9a24a"/><path d="M-26 -40 h52" stroke="#c9a24a" stroke-width="4"/>' + ''.join(f'<rect x="{x-3}" y="-58" width="6" height="18" fill="#f0e8d0"/><path class="a-parpadeo" d="M{x} -60 q-3 -7 0 -12 q3 5 0 12z" fill="#ffd070"/>' for x in (-24, 0, 24)) + '<ellipse cx="0" cy="0" rx="14" ry="4" fill="#a8822a"/></g>'
    b += '<g transform="translate(320 376)"><ellipse rx="34" ry="8" fill="#e8e8e4" stroke="#a8a8a0"/><path d="M-26 0 q20 -10 44 0 l8 -6 v12 l-8 -6 q-24 10 -44 0z" fill="#d07a5a"/><circle cx="-18" cy="-1" r="1.6" fill="#111"/></g>'
    b += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="4.5" fill="#f4f2ec" stroke="#b8b4a8"/>' for x, y in ((228, 370), (262, 362), (344, 360), (428, 360), (512, 362), (548, 372)))
    b += ''.join(f'<path d="M{x-4} {y-16} h8 l-2 10 h-4z M{x} {y-6} v6 M{x-4} {y} h8" stroke="#d8e4e8" stroke-width="1.4" fill="#b02838" fill-opacity=".5" opacity=".9"/>' for x, y in ((244, 368), (284, 360), (366, 358), (452, 358), (532, 362)))
    b += '<g transform="translate(470 378)"><rect x="-5" y="-30" width="10" height="30" rx="3" fill="#1a3a1a"/><rect x="-2" y="-40" width="4" height="10" fill="#1a3a1a"/><rect x="-5" y="-20" width="10" height="9" fill="#e8dcc0"/></g>'
    b += '<g transform="translate(436 382)"><rect x="-16" y="-8" width="32" height="10" fill="#c8a060"/><path d="M-16 -8 h32" stroke="#e8d0a0" stroke-width="2"/></g>'
    # Candela, de pie, y Aitor detrás (los dos mirando a la mesa)
    b += aitor_vuelto(750, 462, .62)
    b += fig(CAND_PS, 688, 474, 1.3/1.6, True, who='Candela')
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .2, [(386, 300, 330, 200, 1), (90, 260, 130, 140, .9), (690, 330, 120, 200, .6)], [(386, 310, 200, 'warm', .35, 0), (90, 280, 120, 'warm', .3, 0)], tono=.08))
SVG['salon24'] = salon24()

def comisaria24():
    b = '<rect width="800" height="500" fill="#2a2620"/><rect width="800" height="330" fill="#3a3a30"/>' + ''.join(f'<path d="M0 {y}H800" stroke="#33332a" stroke-width="2"/>' for y in range(30, 330, 30))
    b += '<rect y="330" width="800" height="170" fill="#2a2118"/>' + ''.join(f'<path d="M{x} 330 L{x*1.4-160} 500" stroke="#221a12" stroke-width="2"/>' for x in range(0, 900, 60))
    # ventana de noche, el retrato del rey, el archivador y el perchero con el gabán
    b += '<rect x="80" y="60" width="140" height="170" fill="#141a26"/>' + ''.join(f'<circle cx="{80+(k*41)%140}" cy="{60+(k*29)%170}" r="1.4" fill="#e8eef8" opacity=".7"/>' for k in range(18)) + '<path d="M150 60V230M80 145H220" stroke="#2a2418" stroke-width="6"/><rect x="74" y="54" width="152" height="182" fill="none" stroke="#2a2418" stroke-width="8"/>'
    b += '<rect x="330" y="60" width="80" height="100" fill="#6a5020"/><rect x="338" y="68" width="64" height="84" fill="#3a3430"/><circle cx="370" cy="98" r="15" fill="#7a6a58"/><path d="M350 152 q20 -34 40 0" fill="#1a1a1a"/>'
    b += '<rect x="690" y="150" width="90" height="190" fill="#4a4030"/>' + ''.join(f'<rect x="698" y="{160+k*44}" width="74" height="36" fill="#3a3224"/><rect x="726" y="{174+k*44}" width="18" height="6" fill="#c9a24a"/>' for k in range(4))
    b += '<path d="M630 330 V140" stroke="#2a1a10" stroke-width="6"/><path d="M612 150 h36" stroke="#2a1a10" stroke-width="5"/><path d="M618 152 q-10 80 4 150 h20 q14 -70 4 -150z" fill="#4a3a28"/><path d="M620 140 q10 -14 20 0z" fill="#0b0c0d"/>'
    # Ibarra sentado a su mesa, de perfil, mirando a Candela
    b += fig(PJ.NF(IBARRA_S, 1), 560, 478, 1.25/1.6, True, who='Comisario Ibarra')
    b += '<rect x="360" y="384" width="250" height="16" fill="#5a3a20"/><rect x="370" y="400" width="230" height="72" fill="#4a2e18"/><path d="M380 420 h210 M380 448 h210" stroke="#3a2412" stroke-width="3"/>'
    b += '<g transform="translate(440 384)"><rect x="-30" y="-6" width="60" height="6" fill="#e8dcc0"/><rect x="-26" y="-10" width="52" height="5" fill="#ddd2b4" transform="rotate(-3)"/></g><g transform="translate(380 384)"><path d="M-8 0 h16 l-3 -12 h-10z" fill="#6a5030"/><path class="a-parpadeo" d="M0 -15 q-3 -7 0 -14 q3 7 0 14z" fill="#ffd070"/></g>'
    b += '<g transform="translate(500 380)"><rect x="-10" y="-3" width="20" height="3" fill="#111"/><path d="M-6 -3 a6 6 0 1 1 12 0" stroke="#888" stroke-width="2" fill="none"/></g>'
    b += aitor_quieto(214, 470, .63)
    b += fig(CAND_PS, 300, 478, 1.3/1.6, who='Candela')
    b += '<rect width="800" height="500" fill="url(#vig)"/>'
    return wrap(conluz(b, .25, [(560, 300, 220, 200, 1), (300, 330, 180, 220, .8)], [(560, 300, 160, 'warm', .35, 0)], tono=.08))
SVG['comisaria24'] = comisaria24()

def dispensario24():  # el dispensario de noche, con todos dentro; la Underwood en el mostrador
    d = SVG['dispensario23']
    # la Underwood, más pequeña y con su teclado, como en Capitanía y en la imprenta
    i0 = d.index('<g transform="translate(430 440)">'); i1 = d.index('</defs></g>', i0) + len('</defs></g>')
    um = ('<g transform="translate(430 452) scale(.72)"><path d="M-70 0 L-62 -38 H62 L70 0Z" fill="#1c1c1e"/><rect x="-80" y="-56" width="160" height="20" rx="8" fill="#141416"/>'
          '<rect x="-66" y="-152" width="132" height="100" fill="#f2ecdc"/><g transform="translate(0 -32)"><g class="papel23"></g></g>'
          + ''.join(f'<circle cx="{-54+c*12+r*4}" cy="{-24+r*9}" r="4.4" fill="#2a2a2c" stroke="#5a5a5e"/>' for r in range(3) for c in range(9))
          + '<defs>' + tinta18.defs(('nota',)) + '</defs></g>')
    d = d[:i0] + um + d[i1:]
    import os as _o, re as _re; laika = _re.sub(r'^<svg[^>]*>|</svg>\s*$', '', open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'laika.svgfrag')).read().strip()); eki = open(_o.path.join(_o.path.dirname(_o.path.abspath(__file__)), 'eki.svgfrag')).read().replace('<svg viewBox="0 -18 124 110" aria-hidden="true">', '<svg x="-60" y="-96" width="120" height="106" viewBox="0 -18 124 110" overflow="visible">', 1)
    gente = fig(IBARRA, 722, 452, .78, True, who='Comisario Ibarra') + f'<g class="doc24" style="transform-box:fill-box;transform-origin:50% 100%;transition:transform 1.1s ease-in">{fig(PJ.NF(PJ.salazar), 600, 448, .82, who="Dr. Salazar")}</g>'
    return d.replace('<rect width="800" height="500" fill="url(#vig)" opacity=".7"/>', gente + f'<g class="eki24"><ellipse cx="684" cy="466" rx="40" ry="5" fill="#000" opacity=".45"/><g transform="translate(684 474) scale(-.7 .7)"><svg x="-62" y="-86" width="124" height="86" viewBox="0 0 124 86" overflow="visible">{laika}</svg></g></g>' + '<rect width="800" height="500" fill="url(#vig)" opacity=".7"/>', 1)
def _alejar24(svg, k=.85):
    # la cámara un poco más atrás: se ven los pies de todos (los puntos de day24.js van con la misma cuenta)
    dx, dy = 400*(1-k), 250*(1-k)
    i = svg.index('</defs>') + len('</defs>'); j = svg.rindex('</svg>')
    fondo = '<rect width="800" height="500" fill="#1c2024"/><rect y="320" width="800" height="180" fill="#16110c"/>'
    return svg[:i] + fondo + f'<g transform="translate({dx:.1f} {dy:.1f}) scale({k})">' + svg[i:j] + '</g>' + svg[j:]
SVG['dispensario24'] = dispensario24()

def cocina24():  # la cocina de casa, Nochebuena: velas, guirnalda y la cena
    c = cocina(mesa=True)
    import random as _r; _r.seed(24)
    nieve = ('<defs><clipPath id="vent24"><rect x="556" y="68" width="154" height="154"/></clipPath></defs><style>@keyframes nieve24{from{transform:translateY(-20px)}to{transform:translateY(175px)}}</style>'
             '<rect x="556" y="68" width="154" height="154" fill="#1c2836"/><g clip-path="url(#vent24)">'
             + ''.join(f'<circle cx="{_r.uniform(558,708):.0f}" cy="{_r.uniform(48,70):.0f}" r="{_r.uniform(1.2,2.6):.1f}" fill="#eef2f8" opacity="{_r.uniform(.5,.95):.2f}" style="animation:nieve24 {_r.uniform(5,9):.1f}s linear {-_r.uniform(0,9):.1f}s infinite"/>' for _ in range(46))
             + '</g><path d="M556 145H710M633 68V222" stroke="#0e0907" stroke-width="5"/><rect x="552" y="64" width="162" height="162" fill="none" stroke="#0e0907" stroke-width="8"/>'
             + '<rect x="552" y="224" width="162" height="8" fill="#2a1a10"/><path d="M558 222 h150" stroke="#eef2f8" stroke-width="3" opacity=".7"/>')
    arbol = ('<g transform="translate(633 488) scale(1.42) translate(-633 -488)"><rect x="626" y="430" width="14" height="40" fill="#3a2414"/><path d="M596 470 h74 l-6 18 h-62z" fill="#6a2a20"/>'
             + ''.join(f'<path d="M{633-w} {y} L633 {y-62} L{633+w} {y}Z" fill="#1e4a2a" stroke="#143820" stroke-width="2"/>' for w, y in ((58, 440), (48, 388), (38, 338), (28, 292)))
             + '<path d="M633 222 l5 10 l11 1 l-8 7 l3 11 l-11 -6 l-11 6 l3 -11 l-8 -7 l11 -1z" fill="#e8c24a"/>'
             + ''.join(f'<circle class="a-parpadeo" cx="{x}" cy="{y}" r="3.4" fill="{c}" style="animation-delay:{d}s"/>' for x, y, c, d in ((610, 420, '#ffd27a', 0), (652, 410, '#e05040', .4), (624, 372, '#ffd27a', .8), (648, 352, '#6ab0e0', .2), (618, 318, '#e05040', .6), (640, 300, '#ffd27a', 1), (600, 432, '#6ab0e0', .3), (664, 432, '#ffd27a', .7)))
             + '<path d="M590 428 q43 16 86 0 M602 380 q31 12 62 0 M612 332 q21 8 42 0" stroke="#c9a24a" stroke-width="1.6" fill="none" opacity=".8"/></g>')
    nav = nieve + arbol + ('<path d="M0 30 q25 16 50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0 t50 0" stroke="#2e5a2e" stroke-width="9" fill="none"/>'
           + ''.join(f'<circle cx="{x}" cy="40" r="4" fill="#b02020"/>' for x in range(25, 800, 50))
           + '<g transform="translate(376 330)"><rect x="-5" y="-26" width="10" height="26" fill="#f0e8d0"/><path class="a-parpadeo" d="M0 -28 q-4 -9 0 -16 q4 7 0 16z" fill="#ffd070"/><circle cy="-34" r="40" fill="url(#warm)" opacity=".35"/></g>'
           + '<g transform="translate(300 330)"><ellipse rx="26" ry="5" fill="#e8e8e4" stroke="#a8a8a0"/><path d="M-18 -2 q14 -8 32 0 l6 -5 v10 l-6 -5 q-18 8 -32 0z" fill="#d07a5a"/></g>'
           + '<g transform="translate(450 330)"><rect x="-14" y="-7" width="28" height="7" fill="#c8a060"/></g>'
           + '<g class="rubor24" style="opacity:0;transition:opacity 1.2s"><ellipse cx="305" cy="240" rx="7" ry="4" fill="#e0404a" opacity=".55" filter="url(#b5)"/><ellipse cx="331" cy="240" rx="7" ry="4" fill="#e0404a" opacity=".55" filter="url(#b5)"/></g>')
    return c.replace('<!--fin-->', nav + '<!--fin-->', 1) if '<!--fin-->' in c else c[:c.rindex('</svg>')] + nav + '</svg>'
SVG['cocina24'] = cocina24()
