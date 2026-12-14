# Personajes nuevos al estilo del faro y del bar (ta2/fa2)
SK='#c8a089';NK='#b38d77'
def P(d,fill,L,op=1,extra=''):  # forma con sombreado según el lado de la luz
    g='lgR' if L>0 else 'lgL'
    return f'<path d="{d}" fill="{fill}" opacity="{op}" {extra}/><path d="{d}" fill="url(#{g})"/>'
def S(d,col,w,L):  # brazo (trazo) con sombreado
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'
def head(cx,cy,r,L,op=.38,skin=SK):
    sw=0 if L>0 else 1
    return f'<rect x="{cx-6}" y="{cy+r-4}" width="12" height="12" fill="{NK}"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{skin}"/><path d="M{cx} {cy-r} A{r} {r} 0 0 {sw} {cx} {cy+r}Z" fill="#000" opacity="{op}"/>'
def legs(c='#15100c',a=-7,b=7,h=44):
    return f'<path d="M{a} 0 V-{h} M{b} 0 V-{h}" stroke="{c}" stroke-width="5"/><path d="M{a-5} 0h8M{b-3} 0h8" stroke="#080605" stroke-width="3"/>'
def shadow(): return '<ellipse rx="34" ry="6" fill="#000" opacity=".6"/>'
def eye(x,y): return f'<circle cx="{x}" cy="{y}" r="1.3" fill="#111"/>'

def candela(L):  # más estirada y fina: cuerpo más estrecho y largo, cabeza 10 más arriba
    s=shadow()+legs('#2a2420',-5,5,48)
    s+=P('M-19 -42 L-16 -114 Q0 -124 16 -114 L19 -42Z','#6e6248',L)
    s+='<path d="M-17 -76h34" stroke="#4e4434" stroke-width="3.5"/><path d="M0 -120 V-42" stroke="#4e4434" stroke-width="1.5"/><path d="M-8 -116 L0 -102 L8 -116" stroke="#4e4434" stroke-width="3" fill="none"/>'
    s+=S('M13 -110 Q23 -86 24 -62','#5e5440',8,L)+f'<circle cx="24" cy="-60" r="4.5" fill="{SK}"/>'
    s+='<rect x="15" y="-56" width="24" height="19" rx="2" fill="#4a2e1a"/><path d="M21 -56v-4h12v4" stroke="#2a1a0e" stroke-width="2" fill="none"/>'
    s+=S('M-13 -110 Q-21 -86 -19 -64','#5e5440',8,L)+f'<circle cx="-19" cy="-62" r="4.5" fill="{SK}"/>'
    s+='<g transform="translate(0 -10)">'
    s+='<path d="M-14 -134 Q-17 -108 -15 -92 Q-10 -90 -8 -96 L-8 -128Z M14 -134 Q17 -108 15 -92 Q10 -90 8 -96 L8 -128Z" fill="#2e1e14"/>'
    s+=head(0,-128,12,L)+eye(-4,-129)+eye(4,-129)+'<path d="M-3 -121 Q1 -119 4 -121" stroke="#8a4a3a" stroke-width="1.4" fill="none"/>'
    s+='<path d="M-12 -134 Q-11 -143 0 -143 Q11 -143 12 -134 Q2 -139 -12 -134Z" fill="#2e1e14"/>'
    s+='<ellipse cx="0" cy="-140" rx="19" ry="4.5" fill="#2a2420"/><path d="M-11 -141 Q-11 -155 0 -155 Q11 -155 11 -141Z" fill="#3a322b"/><path d="M-11 -145h22" stroke="#7a2018" stroke-width="3"/>'
    s+='</g>'
    return s
def aitor(L):
    s=shadow()+legs('#121418',-8,8,40)
    s+=P('M-30 0 Q-30 -60 -24 -104 Q0 -118 24 -104 Q30 -60 30 0Z','#232a33',L)
    s+='<g stroke="#14181d" stroke-width="1.4" fill="none"><path d="M-14 -92 Q-18 -40 -16 0M12 -92 Q16 -40 14 0"/></g><path d="M-27 -58h54" stroke="#1a130d" stroke-width="5"/>'
    s+='<circle cx="-2" cy="-96" r="2" fill="#c9a24a"/><circle cx="-2" cy="-82" r="2" fill="#c9a24a"/><circle cx="-2" cy="-70" r="2" fill="#c9a24a"/>'
    s+='<circle cx="16" cy="-50" r="5" fill="none" stroke="#c9a24a" stroke-width="1.6"/><path d="M14 -46l-2 8M18 -46l2 8" stroke="#c9a24a" stroke-width="1.6"/>'
    s+='<path d="M-38 -150 V0" stroke="#2a1d12" stroke-width="3.5"/><path d="M-41 -150l3 -14 3 14z" fill="#8d8a80"/>'
    s+=S('M-22 -98 Q-38 -84 -38 -64','#232a33',10,L)+f'<circle cx="-38" cy="-62" r="5.5" fill="{SK}"/>'
    s+=S('M22 -98 Q40 -82 44 -60','#232a33',10,L)+'<path d="M44 -60v8" stroke="#111" stroke-width="2"/><rect x="36" y="-52" width="16" height="22" rx="3" fill="#ffe3a0"/><path d="M36 -52h16M36 -30h16M44 -52v22" stroke="#111" stroke-width="2.5"/>'
    s+=head(0,-132,14,L)
    s+='<path d="M-14 -130 Q-14 -112 0 -110 Q14 -112 14 -130 Q8 -122 0 -123 Q-8 -122 -14 -130Z" fill="#7a736a"/><path d="M-6 -122 Q0 -119 6 -122" stroke="#4a423b" stroke-width="3" fill="none"/>'+eye(-5,-136)+eye(5,-136)
    s+='<path d="M-17 -140 Q-24 -134 -20 -126M17 -140 Q24 -134 20 -126" stroke="#4a3a2e" stroke-width="3" fill="none"/>'
    s+='<path d="M-16 -142 Q-16 -158 0 -158 Q16 -158 16 -142Z" fill="#1d2026"/><path d="M-19 -142 Q0 -137 22 -142 l-2 4 Q0 -133 -19 -138Z" fill="#0c0d10"/><rect x="-5" y="-154" width="10" height="5" fill="#c9a24a"/>'
    return s
def leonor(L):
    s=shadow()
    s+=P('M-26 0 Q-24 -60 -18 -104 Q0 -114 18 -104 Q24 -60 26 0Z','#141113',L)
    s+='<g stroke="#0a0809" stroke-width="1.2" fill="none"><path d="M-10 -80 Q-14 -40 -14 0M8 -80 Q12 -40 12 0"/></g>'
    s+=S('M-14 -100 Q-22 -80 -6 -66','#141113',9,L)+S('M14 -100 Q22 -80 6 -66','#141113',9,L)+f'<circle cx="0" cy="-64" r="5.5" fill="{SK}"/>'
    s+=head(0,-128,13,L,.45,'#c9b0a0')+eye(-4,-129)+eye(5,-129)+'<path d="M-4 -120h8" stroke="#5a3a34" stroke-width="1.4"/>'
    s+='<path d="M-13 -132 Q-14 -120 -10 -116 L-12 -136Z M13 -132 Q14 -120 10 -116 L12 -136Z" fill="#1a1414"/>'
    s+='<ellipse cx="0" cy="-139" rx="20" ry="4.5" fill="#0c0a0b"/><path d="M-11 -140 Q-11 -152 0 -152 Q11 -152 11 -140Z" fill="#141113"/>'
    s+='<path d="M-20 -139 Q-22 -126 -14 -118 L14 -118 Q22 -126 20 -139Z" fill="#000" opacity=".35"/>'
    return s
def salazar(L):
    s=shadow()+legs('#1a1b1e',-7,7,44)
    s+=P('M-24 -36 L-22 -104 Q0 -116 22 -104 L24 -36Z','#3a3c40',L)
    s+='<path d="M-6 -108 L0 -90 L6 -108Z" fill="#d8d4cc"/><path d="M-1 -104 v12" stroke="#1a1b1e" stroke-width="2"/><path d="M0 -90V-38" stroke="#26272a" stroke-width="1.4"/>'
    s+='<circle cx="-3" cy="-80" r="1.6" fill="#1a1b1e"/><circle cx="-3" cy="-64" r="1.6" fill="#1a1b1e"/>'
    s+=S('M-18 -100 Q-30 -76 -30 -56','#3a3c40',10,L)+f'<circle cx="-30" cy="-54" r="5" fill="{SK}"/>'
    s+='<path d="M-44 -50 h26 l2 20 h-30z" fill="#1e1410"/><path d="M-36 -50 q5 -8 10 0" stroke="#1e1410" stroke-width="2.5" fill="none"/><rect x="-33" y="-42" width="4" height="4" fill="#c9a24a"/>'
    s+=S('M18 -100 Q28 -78 24 -58','#3a3c40',10,L)+f'<circle cx="24" cy="-56" r="5" fill="{SK}"/>'
    s+=head(0,-128,13,L)+'<g fill="none" stroke="#1a1410" stroke-width="1.4"><circle cx="-5" cy="-129" r="3.6"/><circle cx="5" cy="-129" r="3.6"/><path d="M-1.5 -129h3"/></g>'
    s+='<path d="M-5 -119 Q0 -116 5 -119" stroke="#6a4a3a" stroke-width="1.4" fill="none"/><path d="M-13 -132 q-3 6 0 10M13 -132 q3 6 0 10" stroke="#b8b4ac" stroke-width="2.5" fill="none"/>'
    s+='<ellipse cx="0" cy="-138" rx="19" ry="4" fill="#0c0c0c"/><path d="M-12 -138 Q-12 -156 0 -156 Q12 -156 12 -138Z" fill="#151515"/><path d="M-12 -142h24" stroke="#2a2a2a" stroke-width="2"/>'
    return s
def inigo(L):
    s=shadow()+legs('#121216',-7,7,46)
    s+=P('M-24 -40 L-22 -106 Q0 -116 22 -106 L24 -40Z','#1e2130',L)
    s+='<path d="M-7 -110 L0 -84 L7 -110Z" fill="#e0dbd0"/><path d="M0 -104 l-2 14 2 4 2 -4z" fill="#7a1e18"/><path d="M-9 -108 L0 -80 M9 -108 L0 -80" stroke="#121420" stroke-width="2"/>'
    s+=S('M-18 -102 Q-28 -80 -26 -56','#1e2130',10,L)+f'<circle cx="-26" cy="-54" r="5" fill="{SK}"/><path d="M-26 -54 L-30 0" stroke="#3a2416" stroke-width="2.5"/><circle cx="-26" cy="-54" r="3" fill="#c9a24a"/>'
    s+=S('M18 -102 Q32 -90 26 -76 Q20 -84 14 -86','#1e2130',10,L)+f'<circle cx="16" cy="-86" r="5" fill="{SK}"/>'
    s+='<path d="M18 -88 l12 -4" stroke="#eee" stroke-width="1.8"/><circle cx="30" cy="-92" r="1.6" fill="#ff8a30"/><path class="a-humoP" d="M31 -95 q-4 -9 2 -15 q6 -6 0 -15 q-5 -7 2 -15 q8 -9 1 -19" stroke="#e8e0d0" stroke-width="3.2" fill="none" opacity=".35" filter="url(#humoB)"/>'
    s+=head(0,-130,13,L)+eye(-4,-131)+eye(5,-131)+'<path d="M-4 -122 Q1 -119 5 -123" stroke="#6a3a2a" stroke-width="1.4" fill="none"/>'
    s+='<path d="M-14 -132 Q-14 -146 0 -146 Q14 -146 14 -134 Q8 -142 -4 -140 Q-10 -138 -14 -132Z" fill="#0e0b09"/>'
    return s
def clara(L):
    s=shadow()+legs('#1a1416',-5,5,22)
    s+=P('M-20 -20 L-16 -102 Q0 -112 16 -102 L20 -20Z','#3a2434',L)
    s+='<path d="M-6 -104 Q0 -98 6 -104" stroke="#d8d0c4" stroke-width="2.5" fill="none"/>'
    s+=S('M-14 -100 Q-24 -78 -22 -58','#3a2434',9,L)+f'<circle cx="-22" cy="-56" r="5" fill="{SK}"/>'
    s+=S('M14 -100 Q24 -78 22 -58','#3a2434',9,L)+f'<circle cx="22" cy="-56" r="5" fill="{SK}"/>'
    s+='<g fill="#1e2a6a"><circle cx="20" cy="-58" r="1.5"/><circle cx="24" cy="-55" r="1.2"/><circle cx="22" cy="-52.5" r="1"/><ellipse cx="25.5" cy="-58" rx="1.3" ry=".8"/></g>'  # manchas de tinta
    s+='<rect x="16" y="-54" width="12" height="4" fill="#c9a24a"/><rect x="20" y="-72" width="4" height="18" fill="#efe6d0"/><path d="M22 -72 q-3 -5 0 -10 q3 5 0 10z" fill="#ffcf60"/>'
    s+=head(0,-126,12,L)+eye(-4,-127)+eye(4,-127)+'<path d="M-3 -119h6" stroke="#7a4a3a" stroke-width="1.3"/>'
    s+='<path d="M-14 -124 Q-16 -142 0 -142 Q16 -142 14 -124 L14 -114 L9 -114 L9 -130 Q0 -134 -9 -130 L-9 -114 L-14 -114Z" fill="#2a1a12"/>'
    return s
def mateo(L):
    s=shadow()+legs('#22262a',-8,8,46)
    s+=P('M-24 -42 L-22 -106 Q0 -116 22 -106 L24 -42Z','#bdb5a2',L)
    s+='<path d="M-12 -108 V-42 M12 -108 V-42" stroke="#3a2a1a" stroke-width="3"/>'
    s+=S('M-18 -98 Q-26 -80 8 -76','#a8a08e',11,L)+S('M18 -98 Q26 -80 -8 -72','#bdb5a2',11,L)+f'<circle cx="8" cy="-76" r="5" fill="{SK}"/><circle cx="-8" cy="-72" r="5" fill="{SK}"/>'
    s+=head(0,-130,14,L)+eye(-5,-131)+eye(5,-131)+'<path d="M-7 -122 Q0 -126 7 -122" stroke="#a88a40" stroke-width="3" fill="none"/>'
    s+='<path d="M-14 -134 Q-12 -148 0 -148 Q14 -148 14 -134 Q6 -140 -2 -138 Q-10 -138 -14 -134Z" fill="#d8b860"/>'
    return s

def lola(L):
    s=shadow()+'<path d="M-6 0 V-40 M6 0 V-40" stroke="#c8a089" stroke-width="3.5"/><path d="M-9 0h6M3 0h6" stroke="#3a0e0e" stroke-width="3"/>'
    s+=P('M-17 -34 L-14 -104 Q0 -112 14 -104 L17 -34Z','#6a1418',L)
    s+='<path d="M-17 -34 l3 8 3 -8 3 8 3 -8 3 8 3 -8 3 8 3 -8 3 8 3 -8" stroke="#8a2020" stroke-width="1.5" fill="none"/><g fill="#a83030" opacity=".6"><circle cx="-6" cy="-80" r="1"/><circle cx="4" cy="-70" r="1"/><circle cx="-4" cy="-56" r="1"/><circle cx="7" cy="-90" r="1"/><circle cx="6" cy="-48" r="1"/></g>'
    s+=S('M-14 -100 Q-22 -80 -20 -62','#c8a089',5,L)+S('M14 -100 Q24 -90 24 -76','#c8a089',5,L)
    s+='<path d="M-20 -104 Q0 -94 20 -104 Q26 -96 18 -92 Q0 -86 -18 -92 Q-26 -96 -20 -104Z" fill="#e8dcd0" opacity=".95"/>'
    s+='<path d="M24 -78 l14 -10" stroke="#111" stroke-width="1.6"/><circle cx="38" cy="-88" r="1.6" fill="#ff8a30"/><path class="a-humoP" d="M39 -91 q-4 -9 2 -15 q6 -6 0 -15 q-5 -7 2 -15 q8 -9 1 -19" stroke="#e8e0d0" stroke-width="3.2" fill="none" opacity=".35" filter="url(#humoB)"/>'
    s+=head(0,-124,12,L)+eye(-4,-125)+eye(4,-125)+'<path d="M-3 -117 Q0 -115 3 -117" stroke="#b01818" stroke-width="2.2" fill="none"/>'
    s+='<path d="M-14 -122 Q-16 -140 0 -140 Q16 -140 14 -122 L14 -116 Q12 -112 9 -116 L9 -128 Q0 -132 -9 -128 L-9 -116 Q-12 -112 -14 -116Z" fill="#0c0808"/>'
    s+='<path d="M10 -136 q8 -14 18 -14 q-8 6 -12 16z" fill="#c8505a"/><circle cx="10" cy="-134" r="2.5" fill="#c9a24a"/>'
    return s

def salazar_k(L):  # arrodillado junto al cuerpo
    s='<ellipse rx="44" ry="6" fill="#000" opacity=".6"/>'
    s+='<path d="M-6 -40 L-12 -4 L-40 -2" stroke="#1a1b1e" stroke-width="6" fill="none" stroke-linejoin="round"/><path d="M8 -40 L28 -40 L28 0" stroke="#1a1b1e" stroke-width="6" fill="none" stroke-linejoin="round"/><path d="M-46 -2h8M24 0h10" stroke="#080605" stroke-width="3"/>'
    s+=P('M-22 -36 L-26 -98 Q-6 -112 16 -100 L20 -36Z','#3a3c40',L)
    s+='<path d="M-10 -104 L-4 -88 L2 -104Z" fill="#d8d4cc"/><circle cx="-6" cy="-78" r="1.6" fill="#1a1b1e"/><circle cx="-6" cy="-62" r="1.6" fill="#1a1b1e"/>'
    s+=S('M-20 -96 Q-36 -70 -44 -40','#3a3c40',10,L)+f'<circle cx="-45" cy="-38" r="5" fill="{SK}"/>'
    s+=S('M14 -96 Q30 -74 26 -52','#3a3c40',10,L)+f'<circle cx="26" cy="-50" r="5" fill="{SK}"/>'
    s+='<path d="M40 -22 h34 l2 22 h-38z" fill="#2a1a10"/><path d="M48 -22 q9 -10 18 0" stroke="#2a1a10" stroke-width="3" fill="none"/><rect x="54" y="-14" width="5" height="5" fill="#c9a24a"/>'
    s+=head(-6,-126,13,L)+'<g fill="none" stroke="#1a1410" stroke-width="1.4"><circle cx="-11" cy="-127" r="3.6"/><circle cx="-1" cy="-127" r="3.6"/><path d="M-7.5 -127h3"/></g>'
    s+='<path d="M-11 -117 Q-6 -114 -1 -117" stroke="#6a4a3a" stroke-width="1.4" fill="none"/><path d="M-19 -130 q-3 6 0 10M7 -130 q3 6 0 10" stroke="#b8b4ac" stroke-width="2.5" fill="none"/>'
    s+='<ellipse cx="-6" cy="-136" rx="19" ry="4" fill="#0c0c0c"/><path d="M-18 -136 Q-18 -154 -6 -154 Q6 -154 6 -136Z" fill="#151515"/><path d="M-18 -140h24" stroke="#2a2a2a" stroke-width="2"/>'
    return s
def guardia(L):  # guardia civil con capa, tricornio y farol
    s='<ellipse rx="40" ry="7" fill="#000" opacity=".55"/>'
    s+=P('M-30 0 Q-30 -60 -24 -104 Q0 -118 24 -104 Q30 -60 30 0Z','#232c28',L)
    s+='<g stroke="#161c19" stroke-width="1.4" fill="none"><path d="M-14 -90 Q-18 -40 -16 0M10 -90 Q14 -40 12 0"/></g><path d="M-26 -60 h52" stroke="#3a2a1a" stroke-width="4"/><rect x="-4" y="-63" width="8" height="6" fill="#c9a24a"/>'
    s+='<path d="M-2 -110 V-62" stroke="#161c19" stroke-width="2"/><circle cx="-2" cy="-98" r="2" fill="#c9a24a"/><circle cx="-2" cy="-84" r="2" fill="#c9a24a"/><circle cx="-2" cy="-70" r="2" fill="#c9a24a"/>'
    s+=head(-1,-132,14,L,.4)+'<path d="M-8 -126 Q-1 -121 6 -126" stroke="#2a1c14" stroke-width="3" fill="none"/>'+eye(-6,-134)+eye(4,-134)
    s+='<path d="M-20 -140 Q-20 -160 -1 -160 Q16 -160 18 -146 L24 -150 L22 -138 Q-2 -136 -20 -140Z" fill="#0c0c0c"/><path d="M-20 -140 Q-2 -136 22 -138" stroke="#333" stroke-width="1" fill="none"/>'
    s+=S('M22 -96 Q40 -80 44 -58','#232c28',10,L)+'<path d="M44 -58 v8" stroke="#111" stroke-width="2"/><rect x="36" y="-50" width="16" height="22" rx="3" fill="#ffe3a0"/><path d="M36 -50h16M36 -28h16M44 -50v22" stroke="#111" stroke-width="2.5"/>'
    return s
def ibarra(L):  # comisario: gabán, bigote, prisa
    s=shadow()+legs('#1e1a16',-8,8,44)
    s+=P('M-28 -36 L-26 -106 Q0 -118 26 -106 L28 -36Z','#4a3a28',L)
    s+='<path d="M0 -112V-38" stroke="#2e2418" stroke-width="1.6"/><g fill="#c9a24a"><circle cx="-4" cy="-94" r="2"/><circle cx="-4" cy="-78" r="2"/><circle cx="-4" cy="-62" r="2"/></g><path d="M-12 -110 L0 -96 L12 -110" stroke="#2e2418" stroke-width="4" fill="none"/>'
    s+=S('M-22 -100 Q-32 -78 -30 -56','#4a3a28',11,L)+f'<circle cx="-30" cy="-54" r="5.5" fill="{SK}"/>'
    s+=S('M22 -100 Q34 -84 30 -64','#4a3a28',11,L)+f'<circle cx="30" cy="-62" r="5.5" fill="{SK}"/><rect x="28" y="-70" width="12" height="16" fill="#e9dfc7" transform="rotate(8 34 -62)"/>'
    s+=head(0,-132,15,L)+eye(-5,-135)+eye(6,-135)+'<path d="M-10 -125 Q0 -131 10 -125 Q5 -121 0 -123 Q-5 -121 -10 -125Z" fill="#3a3a3a"/>'
    s+='<path d="M-20 -140 Q-20 -162 -1 -162 Q16 -162 18 -148 L24 -152 L22 -140 Q-2 -138 -20 -140Z" fill="#0b0c0d"/><path d="M-20 -140 Q-2 -137 22 -140" stroke="#333" stroke-width="1" fill="none"/>'
    return s
def txomin(L):  # crío asomado: busto, en las unidades de la escena (pecho en y=60)
    s=P('M-34 60 Q-34 16 0 10 Q34 16 34 60Z','#3a2e22',L)
    s+='<path d="M-20 14 Q0 24 20 14 L24 26 Q0 36 -24 26Z" fill="#7a2018"/><path d="M14 20 l6 26 8 -4 -6 -22z" fill="#7a2018"/>'
    s+=head(0,-12,17,L,.38)+eye(-6,-13)+eye(7,-13)+'<path d="M-4 0 Q0 3 4 0" stroke="#7a3a2a" stroke-width="2" fill="none"/>'
    s+='<path d="M-20 -18 Q-18 -38 2 -38 Q22 -38 24 -20 Q10 -26 0 -25 Q-10 -24 -20 -18Z" fill="#1a1c20"/><circle cx="2" cy="-38" r="3" fill="#1a1c20"/>'
    return s
NF=lambda fn,L=1:f'<g transform="scale(1.6)">{fn(L)}</g>'

def clara_sv(L):  # Clara sin vela
    s=clara(L)
    i=s.index('<rect x="16" y="-54"');j=s.index('/>',s.index('<path d="M22 -72'))+2
    return s[:i]+s[j:]
def estibador(L):  # COL y COL2 se sustituyen en cada uno
    s=shadow()+legs('#1a1612',-7,7,42)+P('M-22 -36 L-20 -100 Q0 -112 20 -100 L22 -36Z','COL',L)
    s+=S('M-16 -96 Q-24 -76 10 -72','COL2',10,L)+S('M16 -96 Q24 -76 -10 -68','COL',10,L)+f'<circle cx="10" cy="-72" r="4.5" fill="{SK}"/><circle cx="-10" cy="-68" r="4.5" fill="{SK}"/>'
    s+=head(0,-124,13,L)+eye(-4,-125)+eye(5,-125)+'<path d="M-4 -116h8" stroke="#3a2a1a" stroke-width="1.6"/>'
    s+='<path d="M-14 -128 Q-14 -142 0 -142 Q14 -142 16 -130 L22 -128 L-14 -126Z" fill="#141414"/>'
    return s
def paco(L):  # tabernero: calvo, bigote, mandil
    s=shadow()+legs('#1a1410',-8,8,44)
    s+=P('M-28 -36 L-24 -108 Q0 -122 24 -108 L28 -36Z','#33302c',L)+'<path d="M-16 -86 L16 -86 L22 -36 L-22 -36Z" fill="#cfc8b6" opacity=".85"/>'
    s+=S('M-24 -100 Q-44 -70 -36 -44','#33302c',11,L)+f'<circle cx="-36" cy="-42" r="6" fill="{SK}"/>'+S('M24 -100 Q38 -76 30 -52','#33302c',11,L)+f'<circle cx="30" cy="-50" r="6" fill="{SK}"/>'
    s+=head(0,-138,15,L,.35)+eye(-5,-140)+eye(5,-140)
    s+='<path d="M-15 -142 Q0 -162 15 -142 Q0 -152 -15 -142Z" fill="#111"/><path d="M-14 -140 q-3 6 0 12M14 -140 q3 6 0 12" stroke="#2a2420" stroke-width="3" fill="none"/>'
    s+='<path d="M-11 -130 Q0 -124 11 -130 L9 -126 Q0 -121 -9 -126Z" fill="#2a1a10"/>'
    return s
def benigna_base(L):  # ama de llaves: vestido oscuro, delantal blanco, moño gris
    s=shadow()+'<path d="M-6 0 V-20 M6 0 V-20" stroke="#121014" stroke-width="5"/>'
    s+=P('M-24 -18 L-20 -102 Q0 -112 20 -102 L24 -18Z','#1e1e24',L)
    s+='<path d="M-14 -86 Q0 -90 14 -86 L18 -22 L-18 -22Z" fill="#d8d2c4" opacity=".9"/><path d="M-14 -86 Q0 -96 14 -86" stroke="#d8d2c4" stroke-width="3" fill="none"/>'
    s+=head(0,-126,13,L,.38,'#c4a08a')+eye(-4,-127)+eye(4,-127)+'<path d="M-4 -119h8" stroke="#5a3a2a" stroke-width="1.4"/>'
    s+='<path d="M-13 -128 Q-12 -142 0 -142 Q12 -142 13 -128 Q6 -134 0 -134 Q-6 -134 -13 -128Z" fill="#8a8680"/><circle cx="0" cy="-143" r="6" fill="#8a8680"/>'
    return s
def benigna(L):
    return benigna_base(L)+S('M-16 -98 Q-22 -78 -4 -66','#1e1e24',9,L)+S('M16 -98 Q22 -78 4 -66','#1e1e24',9,L)+f'<circle cx="0" cy="-64" r="5.5" fill="{SK}"/>'
def obrera(L):  # COL: vestido, PAN: pañuelo
    s=shadow()+'<path d="M-6 0 V-22 M6 0 V-22" stroke="#1a1612" stroke-width="5"/>'
    s+=P('M-20 -20 L-16 -100 Q0 -110 16 -100 L20 -20Z','COL',L)+'<path d="M-12 -84 L12 -84 L16 -24 L-16 -24Z" fill="#cfc8b6" opacity=".8"/>'
    s+=S('M-14 -96 Q-22 -76 -18 -58','COL',8,L)+f'<circle cx="-18" cy="-56" r="4.5" fill="{SK}"/>'+S('M14 -96 Q22 -76 18 -58','COL',8,L)+f'<circle cx="18" cy="-56" r="4.5" fill="{SK}"/>'
    s+=head(0,-124,12,L)+eye(-4,-125)+eye(4,-125)+'<path d="M-3 -117 Q0 -115 3 -117" stroke="#6a3a2a" stroke-width="1.3" fill="none"/>'
    s+='<path d="M-14 -124 Q-14 -142 0 -142 Q14 -142 14 -124 L16 -118 Q0 -130 -16 -118Z" fill="PAN"/>'
    return s
def remedios(L):  # encargada: seca, moño, llavero
    s=shadow()+'<path d="M-7 0 V-20 M7 0 V-20" stroke="#121214" stroke-width="5"/>'
    s+=P('M-24 -18 L-20 -104 Q0 -114 20 -104 L24 -18Z','#1a1a1e',L)
    s+=S('M-16 -100 Q-24 -76 -20 -56','#1a1a1e',9,L)+f'<circle cx="-20" cy="-54" r="5" fill="{SK}"/>'+S('M16 -100 Q24 -76 20 -56','#1a1a1e',9,L)+f'<circle cx="20" cy="-54" r="5" fill="{SK}"/>'
    s+='<path d="M20 -50v12" stroke="#8a7a5a" stroke-width="1.6"/><circle cx="20" cy="-34" r="4" fill="none" stroke="#c9a24a" stroke-width="1.5"/>'
    s+=head(0,-128,13,L)+eye(-4,-129)+eye(5,-129)+'<path d="M-9 -134l6 2M9 -134l-6 2" stroke="#2a2a2a" stroke-width="1.4"/><path d="M-5 -120h10" stroke="#5a3a2a" stroke-width="1.4"/>'
    s+='<path d="M-14 -130 Q-13 -144 0 -144 Q13 -144 14 -130 Q6 -136 0 -136 Q-6 -136 -14 -130Z" fill="#3a3a3a"/><circle cx="0" cy="-146" r="5.5" fill="#3a3a3a"/>'
    return s
def portero(L):
    s=shadow()+legs('#0a0a0c',-9,9,44)+P('M-30 -40 L-28 -106 Q0 -120 28 -106 L30 -40Z','#141418',L)
    s+=S('M-24 -100 Q-34 -76 -30 -50','#141418',13,L)+f'<circle cx="-30" cy="-48" r="7" fill="{SK}"/>'+S('M24 -100 Q34 -76 30 -50','#141418',13,L)+f'<circle cx="30" cy="-48" r="7" fill="{SK}"/>'
    s+=head(0,-132,14,L,.45)+eye(-5,-134)+eye(5,-134)+'<path d="M-9 -138l7 2M9 -138l-7 2" stroke="#111" stroke-width="2"/><path d="M-8 -124 h16" stroke="#2a1a14" stroke-width="2"/>'
    s+='<path d="M-15 -138 Q-15 -150 0 -150 Q15 -150 15 -138Z" fill="#0a0a0a"/>'
    return s
def mateo_cap(L): return mateo(L)
def candela_sin(L):  # sin sombrero ni maletín (en casa)
    s=candela(L)
    s=s[:s.index('<ellipse cx="0" cy="-140"')]+'</g>'
    i=s.index('<rect x="15" y="-56"');j=s.index('fill="none"/>',i)+13
    return s[:i]+s[j:]
def benigna_bandeja(L):  # con la bandeja de copas en las manos
    s=benigna_base(L)
    s+=S('M-16 -98 Q-24 -80 -16 -66','#1e1e24',9,L)+S('M16 -98 Q24 -80 16 -66','#1e1e24',9,L)
    s+=f'<circle cx="-16" cy="-65" r="5" fill="{SK}"/><circle cx="16" cy="-65" r="5" fill="{SK}"/>'
    s+='<ellipse cx="0" cy="-70" rx="27" ry="4.5" fill="#9a9a98"/><ellipse cx="0" cy="-71" rx="23" ry="3" fill="#c8c8c4"/>'
    s+='<path d="M-12 -72v-9h6v9M4 -72v-11h6v11" fill="#e8e2d4" opacity=".85"/><path d="M-11 -80h4M5 -82h4" stroke="#fff" stroke-width=".8" opacity=".6"/>'
    return s
def benigna_sorpresa(L):  # se le ha caído la bandeja: ojos como platos y boca abierta
    s=benigna_base(L)
    i=s.index('<circle cx="-4" cy="-127"');j=s.index('<path d="M-13 -128')
    s=s[:i]+'<circle cx="-4.5" cy="-127.5" r="2.6" fill="#f4efe6"/><circle cx="4.5" cy="-127.5" r="2.6" fill="#f4efe6"/><circle cx="-4.5" cy="-127.5" r="1.3" fill="#1a1410"/><circle cx="4.5" cy="-127.5" r="1.3" fill="#1a1410"/><path d="M-8 -132q3 -2 6 -1M2 -133q3 -1 6 1" stroke="#5e5a55" stroke-width="1.2" fill="none"/><ellipse cx="0" cy="-119" rx="2.2" ry="3" fill="#4a2620"/>'+s[j:]
    s+=S('M-16 -98 Q-28 -110 -24 -122','#1e1e24',9,L)+S('M16 -98 Q28 -110 24 -122','#1e1e24',9,L)
    s+=f'<circle cx="-24" cy="-124" r="5" fill="{SK}"/><circle cx="24" cy="-124" r="5" fill="{SK}"/>'
    return s

# ---------- personajes de perfil (para colocarlos de forma natural, no todos de frente) ----------
def sentado(col,hat=True,cigarro=False,naipes=False):
    def f(L):  # de perfil, mirando a la derecha; pies en y=0
        s='<ellipse cx="4" rx="30" ry="5" fill="#000" opacity=".55"/>'
        s+='<path d="M-16 0V-44M10 0V-44" stroke="#120a06" stroke-width="3"/><rect x="-20" y="-49" width="36" height="5" rx="2" fill="#2a160c"/><path d="M-17 -49 Q-24 -80 -16 -102" stroke="#2a160c" stroke-width="4" fill="none"/>'
        s+='<path d="M22 -46 V-3" stroke="#141416" stroke-width="9" stroke-linecap="round"/><path d="M20 -2h13" stroke="#070707" stroke-width="5" stroke-linecap="round"/>'
        s+='<path d="M-8 -50 H24" stroke="#18181c" stroke-width="12" stroke-linecap="round"/>'
        s+=P('M-14 -46 L-8 -104 Q2 -112 12 -102 L14 -46Z',col,L)
        s+='<path d="M8 -104 L12 -94 L4 -96Z" fill="#d8d4cc"/>'
        s+=S('M6 -98 Q22 -86 38 -72',col,9,L)+f'<circle cx="40" cy="-71" r="5" fill="{SK}"/>'
        if naipes: s+='<g transform="translate(42 -76) rotate(-20)"><rect x="-3" y="-8" width="7" height="10" fill="#f2ead6"/><rect x="0" y="-9" width="7" height="10" fill="#efe6d0" transform="rotate(14)"/></g>'
        if cigarro: s+='<path d="M16 -119 l10 2" stroke="#5a3a1a" stroke-width="2.6"/><circle cx="27" cy="-117" r="1.6" fill="#ff8a30"/><path class="a-humoP" d="M28 -120 q-4 -9 2 -15 q6 -6 0 -15 q-5 -7 2 -15 q8 -9 1 -19" stroke="#e8e0d0" stroke-width="3.2" fill="none" opacity=".35" filter="url(#humoB)"/>'
        s+=f'<rect x="-2" y="-114" width="10" height="10" fill="#b38d77"/><circle cx="4" cy="-124" r="13" fill="{SK}"/><path d="M4 -137 A13 13 0 0 0 4 -111Z" fill="#000" opacity=".4"/><path d="M16 -126 l4 4 -4 1" fill="{SK}"/><circle cx="10" cy="-127" r="1.4" fill="#111"/><path d="M8 -118 h6" stroke="#3a2a1a" stroke-width="1.4"/>'
        if hat: s+='<ellipse cx="4" cy="-133" rx="21" ry="3.6" fill="#0c0c0c"/><path d="M-8 -134 Q-8 -150 4 -150 Q16 -150 16 -134Z" fill="#141414"/><path d="M-8 -137h24" stroke="#3a3a3a" stroke-width="1.6"/>'
        else: s+='<path d="M-9 -128 Q-8 -140 4 -138 Q14 -138 16 -130 Q6 -134 -2 -130Z" fill="#1a120c"/>'
        return s
    return f
def depie(col,hat=False,puro=False):
    def f(L):  # de pie y de perfil, mirando a la derecha
        s='<ellipse cx="2" rx="26" ry="5" fill="#000" opacity=".55"/>'
        s+='<path d="M-4 -60 L-8 -2 M6 -60 L10 -2" stroke="#101012" stroke-width="9" stroke-linecap="round"/><path d="M-10 -2h12M8 -2h12" stroke="#060606" stroke-width="5" stroke-linecap="round"/>'
        s+=P('M-14 -56 L-10 -110 Q2 -118 12 -108 L14 -56Z',col,L)
        s+='<path d="M8 -110 L13 -96 L4 -98Z" fill="#e8e4dc"/>'
        s+=S('M6 -102 Q22 -88 34 -74',col,9,L)+f'<circle cx="36" cy="-73" r="5" fill="{SK}"/>'
        s+=f'<rect x="-2" y="-120" width="10" height="10" fill="#b38d77"/><circle cx="4" cy="-130" r="13" fill="{SK}"/><path d="M4 -143 A13 13 0 0 0 4 -117Z" fill="#000" opacity=".4"/><path d="M16 -132 l4 4 -4 1" fill="{SK}"/><circle cx="10" cy="-133" r="1.4" fill="#111"/>'
        s+='<path d="M6 -124 q5 -2 10 0" stroke="#1a1410" stroke-width="2.4" fill="none"/>'
        if puro: s+='<path d="M16 -125 l11 2" stroke="#5a3a1a" stroke-width="3"/><circle cx="28" cy="-123" r="1.8" fill="#ff8a30"/><path class="a-humoP" d="M29 -126 q-4 -9 2 -15 q6 -6 0 -15 q-5 -7 2 -15 q8 -9 1 -19" stroke="#e8e0d0" stroke-width="3.2" fill="none" opacity=".35" filter="url(#humoB)"/>'
        if hat: s+='<ellipse cx="4" cy="-139" rx="20" ry="3.6" fill="#0c0c0c"/><path d="M-7 -140 Q-7 -155 4 -155 Q15 -155 15 -140Z" fill="#141414"/>'
        else: s+='<path d="M-9 -134 Q-8 -146 4 -144 Q14 -144 16 -136 Q6 -140 -2 -136Z" fill="#0a0a0a"/>'
        return s
    return f
def crupier(L):  # de frente, tras la ruleta: chaleco, pajarita y rastrillo
    s=shadow()+legs('#0e0e10',-7,7,44)
    s+=P('M-24 -40 L-22 -106 Q0 -116 22 -106 L24 -40Z','#141416',L)
    s+='<path d="M-10 -108 L0 -60 L10 -108Z" fill="#e8e4dc"/><path d="M-6 -104 l6 4 6 -4 v6 l-6 -4 -6 4z" fill="#111"/><path d="M-18 -100 L-6 -60 M18 -100 L6 -60" stroke="#2a2a30" stroke-width="3"/>'
    s+=S('M-18 -100 Q-30 -80 -22 -62','#e8e4dc',8,L)+f'<circle cx="-22" cy="-60" r="5" fill="{SK}"/>'+S('M18 -100 Q34 -84 40 -74','#e8e4dc',8,L)+f'<circle cx="42" cy="-73" r="5" fill="{SK}"/><path d="M44 -74 l26 -6" stroke="#6a4a2a" stroke-width="3"/>'
    s+=head(0,-128,13,L)+eye(-4,-129)+eye(5,-129)+'<path d="M-7 -121 q7 -4 14 0" stroke="#1a1410" stroke-width="2.4" fill="none"/>'
    s+='<path d="M-13 -130 Q-13 -144 0 -144 Q13 -144 13 -132 Q4 -140 -4 -139 Q-10 -137 -13 -130Z" fill="#0a0a0a"/><path d="M-12 -138 h24" stroke="#3a3a3a" stroke-width=".8"/>'
    return s

def caballo(col,crin,mancha=False):  # cabeza y cuello de perfil asomando por la media puerta
    L=1
    s=P('M-26 0 C-28 -46 -18 -86 2 -104 Q14 -112 28 -104 L66 -70 Q74 -62 68 -54 Q62 -48 52 -52 L36 -60 Q22 -58 18 -70 Q14 -48 14 0Z',col,L)
    s+=f'<ellipse cx="28" cy="-72" rx="14" ry="12" fill="{col}"/><ellipse cx="28" cy="-72" rx="14" ry="12" fill="#000" opacity=".18"/>'
    s+=f'<path d="M-26 0 C-28 -46 -18 -86 2 -104 Q-6 -92 -10 -80 Q-20 -50 -18 0Z" fill="{crin}"/><path d="M2 -104 q-8 6 -4 14 q2 -8 9 -10z" fill="{crin}"/>'
    s+=f'<path d="M6 -106 l-3 -14 9 10z M14 -110 l2 -14 5 12z" fill="{col}"/><path d="M14 -110 l2 -14 5 12z" fill="#000" opacity=".25"/>'
    s+='<circle cx="34" cy="-90" r="2.4" fill="#0a0a0a"/><ellipse cx="64" cy="-60" rx="2" ry="1.4" fill="#0a0a0a"/>'
    s+='<path d="M30 -100 L52 -66 L40 -60 L24 -72" stroke="#1a100a" stroke-width="2.2" fill="none" opacity=".6"/>'
    if mancha: s+='<path d="M36 -96 L60 -66 L55 -63 L32 -92Z" fill="#d8d0c0" opacity=".75"/>'
    return s
def tomas(L):  # mozo de cuadras, de perfil, con la horca
    s='<ellipse cx="2" rx="26" ry="5" fill="#000" opacity=".55"/>'
    s+='<path d="M-4 -60 L-10 -2 M6 -60 L12 -2" stroke="#3a3024" stroke-width="9" stroke-linecap="round"/><path d="M-12 -2h12M10 -2h12" stroke="#120c08" stroke-width="5" stroke-linecap="round"/>'
    s+=P('M-14 -56 L-10 -108 Q2 -116 12 -106 L14 -56Z','#5a4a32',L)
    s+='<path d="M-12 -98 L12 -98 L14 -56 L-14 -56Z" fill="#3a2a1a" opacity=".5"/>'
    s+=S('M6 -100 Q20 -86 30 -70','#5a4a32',9,L)+f'<circle cx="31" cy="-69" r="5" fill="{SK}"/>'
    s+='<path d="M-30 -20 L60 -110" stroke="#6a4a2a" stroke-width="3.4"/><path d="M58 -112 l12 -12 M62 -108 l14 -10 M54 -116 l10 -14" stroke="#7a7a7a" stroke-width="2.2"/>'
    s+=f'<rect x="-2" y="-118" width="10" height="10" fill="#b38d77"/><circle cx="4" cy="-128" r="13" fill="{SK}"/><path d="M4 -141 A13 13 0 0 0 4 -115Z" fill="#000" opacity=".4"/><path d="M16 -130 l4 4 -4 1" fill="{SK}"/><circle cx="10" cy="-131" r="1.4" fill="#111"/>'
    s+='<path d="M-11 -132 Q-10 -146 4 -146 Q18 -146 19 -134 L26 -132 L-11 -130Z" fill="#2a2620"/>'
    return s

# ---- Día 11: el faro por dentro ----
def anselmo(L):  # farero viejo, sentado de perfil, pipa
    s=sentado('#2c3448',hat=False)(L)
    s+='<path d="M-6 -122 Q-4 -104 8 -102 Q18 -104 19 -116 Q12 -112 6 -114 Q0 -114 -6 -122Z" fill="#d8d4cc"/><path d="M8 -118 q6 -3 11 1" stroke="#cfcac0" stroke-width="3" fill="none"/>'
    s+='<path d="M-10 -128 Q-10 -141 4 -141 Q16 -141 17 -131 Z" fill="#1a2030"/><path d="M12 -131 L27 -128 L14 -127Z" fill="#0c0e14"/><path d="M-8 -132 h22" stroke="#b09048" stroke-width="1.6"/>'
    s+='<path d="M16 -115 q8 2 10 8 h6 v-6" stroke="#3a2414" stroke-width="3" fill="none"/><path class="a-humoP" d="M32 -122 q-4 -9 2 -15 q6 -6 0 -15 q-5 -7 2 -15" stroke="#e8e0d0" stroke-width="3.2" fill="none" opacity=".4" filter="url(#humoB)"/>'
    return s
def candela_sentada(L):  # sentada de perfil mirando a la derecha; mismo abrigo, pelo y sombrero que de pie
    c='#6e6248'; c2='#5e5440'; ln='#4e4434'
    s='<ellipse cx="6" rx="32" ry="5" fill="#000" opacity=".55"/>'
    # silla
    s+='<path d="M-18 0V-46M12 0V-46" stroke="#1a0e06" stroke-width="3.4"/><rect x="-22" y="-51" width="38" height="5" rx="2" fill="#2a160c"/><path d="M-19 -51 Q-26 -84 -18 -108" stroke="#2a160c" stroke-width="4.5" fill="none"/>'
    # maletín en el suelo, junto a la silla
    s+='<rect x="-50" y="-19" width="24" height="19" rx="2" fill="#4a2e1a"/><path d="M-44 -19v-4h12v4" stroke="#2a1a0e" stroke-width="2" fill="none"/>'
    # piernas (medias oscuras) y zapatos
    s+='<path d="M20 -40 V-4" stroke="#201a16" stroke-width="6" stroke-linecap="round"/><path d="M17 -3h11" stroke="#0c0806" stroke-width="4.5" stroke-linecap="round"/><path d="M26 -40 V-4" stroke="#2a2420" stroke-width="6" stroke-linecap="round"/><path d="M23 -3h12" stroke="#140c08" stroke-width="4.5" stroke-linecap="round"/>'
    # abrigo: falda del abrigo sobre los muslos y cuerpo
    s+=P('M-14 -58 Q8 -62 28 -56 Q33 -50 30 -36 L22 -34 Q18 -44 -12 -42Z',c2,L)
    s+=P('M-14 -52 L-10 -110 Q0 -120 12 -110 L14 -52Z',c,L)
    s+=f'<path d="M-12 -80 h26" stroke="{ln}" stroke-width="3.5"/><path d="M10 -112 L14 -98 L6 -96Z" fill="{ln}"/><path d="M12 -110 V-52" stroke="{ln}" stroke-width="1.5"/>'
    # brazo hacia la mesa
    s+=S('M4 -104 Q16 -84 36 -74',c2,8,L)+f'<circle cx="38" cy="-73" r="4.5" fill="{SK}"/>'
    # pelo largo por detrás
    # cabeza de perfil con media cara en sombra
    s+=f'<rect x="0" y="-122" width="9" height="12" fill="#b38d77"/><circle cx="5" cy="-132" r="12" fill="{SK}"/><path d="M5 -144 A12 12 0 0 0 5 -120Z" fill="#000" opacity=".38"/>'
    s+=f'<path d="M16 -134 l3.5 4 -3.5 1" fill="{SK}"/><circle cx="11" cy="-135" r="1.3" fill="#111"/><path d="M10 -125 Q13 -123 16 -126" stroke="#8a4a3a" stroke-width="1.4" fill="none"/>'
    # pelo largo por fuera: tapa la parte de atrás de la cabeza y cae por delante del abrigo hasta los hombros
    s+='<path d="M8 -144 Q-4 -147 -10 -136 Q-15 -114 -12 -92 Q-6 -86 1 -92 Q-2 -104 -1 -116 Q0 -126 3 -132 Q5 -138 9 -141Z" fill="#2e1e14"/><path d="M-4 -132 Q-8 -112 -6 -96" stroke="#3e2a1c" stroke-width="1.4" fill="none"/>'
    s+='<path d="M-7 -138 Q-5 -146 5 -146 Q15 -146 17 -139 Q8 -142 -7 -138Z" fill="#2e1e14"/>'
    # sombrero con la cinta roja
    s+='<ellipse cx="5" cy="-143" rx="19" ry="4.5" fill="#2a2420"/><path d="M-6 -144 Q-6 -158 5 -158 Q16 -158 16 -144Z" fill="#3a322b"/><path d="M-6 -148h22" stroke="#7a2018" stroke-width="3"/>'
    return s

# ---- Día 12 ----
def candela_perfil(L, lupa=True, maletin=True):  # de pie, de perfil mirando a la derecha; mismo abrigo, pelo y sombrero
    c='#6e6248'; c2='#5e5440'; ln='#4e4434'
    s='<ellipse cx="2" rx="24" ry="4.5" fill="#000" opacity=".55"/>'
    s+='<path d="M-2 -44 V-4 M6 -44 V-4" stroke="#2a2420" stroke-width="6" stroke-linecap="round"/><path d="M-5 -3h11M3 -3h12" stroke="#140c08" stroke-width="4.5" stroke-linecap="round"/>'
    # brazo de atrás con el maletín
    s+=S('M-6 -112 Q-14 -88 -12 -66',c2,8,L)+f'<circle cx="-12" cy="-64" r="4.5" fill="{SK}"/>'+('<rect x="-24" y="-60" width="24" height="19" rx="2" fill="#4a2e1a"/><path d="M-18 -60v-4h12v4" stroke="#2a1a0e" stroke-width="2" fill="none"/>' if maletin else '')
    s+=P('M-15 -42 L-12 -118 Q0 -128 12 -118 L15 -42Z',c,L)
    s+=f'<path d="M-14 -80 h29" stroke="{ln}" stroke-width="3.5"/><path d="M10 -120 L14 -104 L6 -102Z" fill="{ln}"/><path d="M13 -118 V-42" stroke="{ln}" stroke-width="1.5"/>'
    if lupa:  # brazo levantado con la lupa
        s+=S('M6 -112 L14 -90',c2,8,L)+S('M14 -90 L24 -112',c2,7,L)+f'<circle cx="25" cy="-114" r="4.2" fill="{SK}"/><path d="M26 -118 l3 -6" stroke="#3a2614" stroke-width="2.6"/><circle cx="31" cy="-130" r="6" fill="#cfe0e4" opacity=".55" stroke="#b8963e" stroke-width="2"/>'
    else:
        s+=S('M6 -112 Q16 -90 14 -66',c2,8,L)+f'<circle cx="14" cy="-64" r="4.5" fill="{SK}"/>'
    o=-6  # cabeza un poco más arriba que sentada
    s+=f'<g transform="translate(0 {o})">'
    s+=f'<rect x="0" y="-122" width="9" height="12" fill="#b38d77"/><circle cx="5" cy="-132" r="12" fill="{SK}"/><path d="M5 -144 A12 12 0 0 0 5 -120Z" fill="#000" opacity=".38"/>'
    s+=f'<path d="M16 -134 l3.5 4 -3.5 1" fill="{SK}"/><circle cx="11" cy="-135" r="1.3" fill="#111"/><path d="M10 -125 Q13 -123 16 -126" stroke="#8a4a3a" stroke-width="1.4" fill="none"/>'
    s+='<path d="M8 -144 Q-4 -147 -10 -136 Q-15 -114 -12 -92 Q-6 -86 1 -92 Q-2 -104 -1 -116 Q0 -126 3 -132 Q5 -138 9 -141Z" fill="#2e1e14"/><path d="M-4 -132 Q-8 -112 -6 -96" stroke="#3e2a1c" stroke-width="1.4" fill="none"/>'
    s+='<path d="M-7 -138 Q-5 -146 5 -146 Q15 -146 17 -139 Q8 -142 -7 -138Z" fill="#2e1e14"/>'
    s+='<ellipse cx="5" cy="-143" rx="19" ry="4.5" fill="#2a2420"/><path d="M-6 -144 Q-6 -158 5 -158 Q16 -158 16 -144Z" fill="#3a322b"/><path d="M-6 -148h22" stroke="#7a2018" stroke-width="3"/>'
    s+='</g>'
    return s

# ---- Día 13: Olaso, el capitán del puerto ----
def _olaso_cabeza(dy):
    return (f'<g transform="translate(0 {dy})"><path d="M10 -119 q4 -3 9 0" stroke="#8a8278" stroke-width="3.2" fill="none"/>'
            '<path d="M-9 -131 Q-9 -146 5 -146 Q19 -146 19 -133Z" fill="#14182a"/><path d="M-9 -134 h28" stroke="#c9a24a" stroke-width="2.4"/>'
            '<path d="M14 -132 l13 3 -13 1z" fill="#0a0a0e"/><circle cx="12" cy="-140" r="2.2" fill="#c9a24a"/></g>')
def olaso(L):  # sentado a la mesa de juego, con naipes
    s=sentado('#1c2436',False,False,True)(L)
    s+=''.join(f'<circle cx="11" cy="{y}" r="1.8" fill="#c9a24a"/>' for y in (-94,-82,-70,-58))
    return s+_olaso_cabeza(0)
def olaso_pie(L):  # de pie, en la puerta de la caseta
    s=depie('#1c2436')(L)
    s+=''.join(f'<circle cx="11" cy="{y}" r="1.8" fill="#c9a24a"/>' for y in (-100,-88,-76,-64))
    return s+_olaso_cabeza(-6)

# ---- Día 14: Zubeldia, el prestamista ----
def zubeldia(L):  # sentado de perfil tras el mostrador: visera verde, quevedos y manguitos
    s=sentado('#3a3226',False)(L)
    s+='<path d="M14 -94 L36 -74" stroke="#1a1a1a" stroke-width="10" stroke-linecap="round" opacity=".55"/>'
    s+='<path d="M-6 -134 Q4 -142 18 -136 L30 -132 L16 -128 Q4 -132 -6 -128Z" fill="#2e6a3e" opacity=".9"/>'
    s+='<circle cx="12" cy="-126" r="4" fill="none" stroke="#c9a24a" stroke-width="1.4"/>'
    s+='<path class="a-pluma" d="M40 -71 l10 -14" stroke="#1a1a1a" stroke-width="1.6"/>'
    return s

# ---- Día 15: Doña Engracia, la comadrona ----
def engracia(L):  # de pie, de perfil: falda larga, delantal, pañuelo a la cabeza y moño gris
    s='<ellipse cx="2" rx="26" ry="5" fill="#000" opacity=".55"/>'
    s+=P('M-17 -2 L-14 -62 H14 L19 -2Z','#2a2226',L)+'<path d="M-12 -2h10M4 -2h10" stroke="#060606" stroke-width="4" stroke-linecap="round"/>'
    s+=P('M-12 -60 L-10 -110 Q2 -118 12 -108 L14 -60Z','#3e2c2c',L)
    s+='<path d="M3 -66 H15 L20 -8 H6Z" fill="#d8d0c0"/><path d="M3 -66 l-8 -2" stroke="#d8d0c0" stroke-width="3"/>'
    s+=S('M6 -102 Q16 -86 22 -72','#3e2c2c',8,L)+f'<circle cx="23" cy="-70" r="4.6" fill="{SK}"/><path d="M18 -66 q8 4 12 14" stroke="#e8e4dc" stroke-width="5" fill="none"/>'
    s+=f'<rect x="-1" y="-120" width="9" height="10" fill="#b38d77"/><circle cx="4" cy="-130" r="12.5" fill="{SK}"/><path d="M4 -142 A12.5 12.5 0 0 0 4 -117Z" fill="#000" opacity=".38"/>'
    s+=f'<path d="M15 -132 l4 4 -4 1" fill="{SK}"/><circle cx="10" cy="-133" r="1.3" fill="#111"/><path d="M8 -123 q3 1 6 -1" stroke="#7a4a3a" stroke-width="1.3" fill="none"/>'
    s+='<circle cx="-9" cy="-128" r="6" fill="#a8a29a"/>'  # moño gris
    s+='<path d="M-10 -132 Q-8 -147 5 -146 Q17 -145 17 -134 Q8 -139 -4 -134 Z" fill="#2a2a3a"/><path d="M-6 -126 l-6 10 l8 -4" fill="#2a2a3a"/>'  # pañuelo
    return s

def lola_perfil(L):  # de perfil, mirando a la derecha (al espejo), empolvándose
    s=shadow()+'<path d="M-2 0 V-40 M6 0 V-40" stroke="#c8a089" stroke-width="3.5"/><path d="M-4 0h7M4 0h8" stroke="#3a0e0e" stroke-width="3"/>'
    s+=P('M-13 -34 L-10 -104 Q2 -112 12 -102 L15 -34Z','#6a1418',L)
    s+='<path d="M-13 -34 l3 8 3 -8 3 8 3 -8 3 8 3 -8 3 8 3 -8" stroke="#8a2020" stroke-width="1.5" fill="none"/>'
    s+=S('M-6 -100 Q-14 -82 -10 -64','#c8a089',5,L)  # brazo de atrás
    s+='<path d="M-14 -104 Q0 -96 16 -104 Q22 -96 14 -92 Q0 -88 -14 -92 Q-20 -96 -14 -104Z" fill="#e8dcd0" opacity=".95"/>'  # la boa
    s+=S('M8 -100 Q22 -96 20 -116','#c8a089',5,L)+'<circle cx="20" cy="-119" r="4" fill="#f4e8d8"/>'  # la borla de los polvos, a la cara
    s+=f'<rect x="-1" y="-114" width="8" height="10" fill="#b38d77"/><circle cx="4" cy="-124" r="12" fill="{SK}"/>'
    s+=f'<path d="M15 -126 l3.5 4 -3.5 1" fill="{SK}"/><circle cx="10" cy="-127" r="1.3" fill="#111"/><path d="M11 -117 q3 1 5 -1" stroke="#b01818" stroke-width="2.2" fill="none"/>'
    s+='<path d="M-10 -116 Q-14 -138 4 -138 Q16 -138 16 -128 Q8 -132 2 -128 Q-2 -122 -4 -112 Q-8 -110 -10 -116Z" fill="#0c0808"/>'  # melena corta
    s+='<path d="M-2 -134 q8 -14 18 -14 q-8 6 -12 16z" fill="#c8505a"/><circle cx="-2" cy="-132" r="2.5" fill="#c9a24a"/>'
    return s

def lola_espalda(L):  # de espaldas, mirándose al espejo y empolvándose
    s=shadow()+'<path d="M-6 0 V-40 M6 0 V-40" stroke="#c8a089" stroke-width="3.5"/><path d="M-9 0h6M3 0h6" stroke="#3a0e0e" stroke-width="3"/>'
    s+=P('M-17 -34 L-14 -104 Q0 -112 14 -104 L17 -34Z','#5a1014',L)
    s+='<path d="M-17 -34 l3 8 3 -8 3 8 3 -8 3 8 3 -8 3 8 3 -8 3 8 3 -8" stroke="#8a2020" stroke-width="1.5" fill="none"/><path d="M0 -104 V-40" stroke="#4a0c10" stroke-width="1.5"/>'
    s+=S('M-14 -100 Q-24 -110 -12 -122','#c8a089',5,L)+S('M14 -100 Q26 -96 24 -80','#c8a089',5,L)  # una mano a la cara, la otra baja
    s+='<path d="M-20 -104 Q0 -96 20 -104 Q26 -96 18 -92 Q0 -88 -18 -92 Q-26 -96 -20 -104Z" fill="#e8dcd0" opacity=".95"/>'
    s+=f'<rect x="-4" y="-114" width="8" height="10" fill="#b38d77"/>'
    s+='<path d="M-14 -116 Q-16 -140 0 -140 Q16 -140 14 -116 Q8 -110 0 -110 Q-8 -110 -14 -116Z" fill="#0c0808"/>'  # la melena, por detrás
    s+='<path d="M8 -134 q8 -14 18 -14 q-8 6 -12 16z" fill="#c8505a"/><circle cx="8" cy="-132" r="2.5" fill="#c9a24a"/>'
    return s

# ---- Día 16: el sepulturero ----
def sepulturero(L):  # viejo, encorvado, con boina y un farol
    s=depie('#3a3630')(L)
    s+='<path d="M-11 -136 Q-6 -146 6 -146 Q18 -145 18 -136 Q4 -140 -11 -136Z" fill="#1e1e22"/><circle cx="4" cy="-146" r="2" fill="#1e1e22"/>'
    s+='<path d="M-6 -120 q-2 8 4 12 M12 -118 q2 6 -4 10" stroke="#cfcac0" stroke-width="2.5" fill="none"/>'
    s+='<path d="M36 -73 v10" stroke="#111" stroke-width="2"/><rect x="29" y="-63" width="14" height="18" rx="2" fill="#ffe3a0" stroke="#222" stroke-width="2"/>'
    return s

# ---- Día 18: Mateo y Clara de perfil (la calle y la imprenta) ----
def _mateo_cabeza(dy=0):
    s=f'<g transform="translate(0 {dy})"><rect x="-1" y="-122" width="10" height="12" fill="{NK}"/><circle cx="4" cy="-132" r="13.5" fill="{SK}"/><path d="M4 -145.5 A13.5 13.5 0 0 0 4 -118.5Z" fill="#000" opacity=".38"/>'
    s+=f'<path d="M16.5 -134 l4 4.5 -4 1" fill="{SK}"/><circle cx="11" cy="-135" r="1.4" fill="#111"/><path d="M9 -124 q4 -2 8 0" stroke="#a88a40" stroke-width="3" fill="none"/>'
    s+='<path d="M-10 -134 Q-10 -150 4 -149 Q18 -149 18 -138 Q10 -144 2 -140 Q-4 -138 -6 -128 Z" fill="#d8b860"/></g>'
    return s
def mateo_perfil(L, paso=0):  # de pie, de perfil mirando a la derecha; paso=1: andando
    s='<ellipse cx="2" rx="26" ry="5" fill="#000" opacity=".55"/>'
    if paso: s+='<path d="M-2 -58 L-14 -2 M6 -58 L16 -2" stroke="#22262a" stroke-width="10" stroke-linecap="round"/><path d="M-18 -2h12M12 -2h12" stroke="#080605" stroke-width="5" stroke-linecap="round"/>'
    else: s+='<path d="M-4 -58 L-6 -2 M6 -58 L8 -2" stroke="#22262a" stroke-width="10" stroke-linecap="round"/><path d="M-10 -2h12M4 -2h12" stroke="#080605" stroke-width="5" stroke-linecap="round"/>'
    s+=S('M-4 -104 Q-14 -84 -8 -64','#a8a08e',10,L)  # brazo de atrás
    s+=P('M-15 -54 L-12 -110 Q2 -118 14 -108 L16 -54Z','#bdb5a2',L)
    s+='<path d="M2 -114 V-54" stroke="#3a2a1a" stroke-width="3.5"/><path d="M-15 -56 H16" stroke="#22262a" stroke-width="5"/>'
    return s, _mateo_cabeza()
def mateo_anda(L):  # andando, manos en los bolsillos
    s,c=mateo_perfil(L,1); return s+S('M6 -104 Q14 -84 8 -62','#bdb5a2',10,L)+c
def mateo_mira(L):  # parado, girando la cabeza hacia atrás (se dibuja volteado: mira a la izquierda)
    s,c=mateo_perfil(L,0); return s+S('M6 -104 Q14 -84 8 -62','#bdb5a2',10,L)+c
def mateo_caja(L):  # en la caja de tipos: un brazo al cajetín, el componedor en la otra mano
    s,c=mateo_perfil(L,0)
    s+=S('M6 -104 Q22 -96 36 -102','#bdb5a2',10,L)+f'<circle cx="38" cy="-103" r="5" fill="{SK}"/>'
    s+=S('M4 -100 Q16 -80 28 -78','#a8a08e',10,L)+f'<circle cx="30" cy="-78" r="5" fill="{SK}"/><rect x="22" y="-84" width="20" height="6" fill="#8a8a8a"/>'
    return s+c
def clara_prensa(L):  # de pie, de perfil: una mano en la palanca de la prensa, la otra con una hoja
    s='<ellipse cx="2" rx="24" ry="4.5" fill="#000" opacity=".55"/>'
    s+=P('M-17 -2 L-13 -70 H13 L18 -2Z','#2e1c2a',L)+'<path d="M-10 -2h9M4 -2h10" stroke="#060606" stroke-width="4" stroke-linecap="round"/>'
    s+=S('M-4 -100 Q-12 -82 -6 -66','#3a2434',8,L)+f'<circle cx="-6" cy="-64" r="4.5" fill="{SK}"/>'
    s+=P('M-12 -68 L-10 -108 Q2 -116 12 -106 L14 -68Z','#3a2434',L)
    s+='<path d="M2 -70 H14 L18 -10 H5Z" fill="#8a8478" opacity=".85"/><g fill="#1e2a6a" opacity=".8"><circle cx="9" cy="-40" r="2"/><circle cx="13" cy="-26" r="1.5"/><circle cx="7" cy="-18" r="1.2"/></g>'  # delantal con tinta
    s+=S('M6 -102 Q18 -86 32 -84','#3a2434',8,L)+f'<circle cx="34" cy="-84" r="4.6" fill="{SK}"/><g fill="#1e2a6a"><circle cx="36" cy="-86" r="1.4"/><circle cx="33" cy="-81" r="1.1"/></g>'
    s+=f'<rect x="-1" y="-118" width="8" height="10" fill="{NK}"/><circle cx="4" cy="-128" r="12" fill="{SK}"/><path d="M4 -140 A12 12 0 0 0 4 -116Z" fill="#000" opacity=".38"/>'
    s+=f'<path d="M15 -130 l3.5 4 -3.5 1" fill="{SK}"/><circle cx="10" cy="-131" r="1.3" fill="#111"/><path d="M9 -121 q3 1 6 -1" stroke="#7a4a3a" stroke-width="1.3" fill="none"/>'
    s+='<path d="M3 -110 Q8 -104 13 -109" stroke="#d8d0c4" stroke-width="2.2" fill="none"/>'
    s+='<path d="M-9 -126 Q-10 -142 4 -142 Q16 -142 16 -132 Q8 -137 0 -133 Q-4 -128 -5 -120 Z" fill="#2a1a12"/><circle cx="-9" cy="-125" r="6.5" fill="#2a1a12"/>'  # pelo recogido en moño
    return s

# ---------- Día 20: la familia Goñi ----------
def josefa(L):  # la madre: de perfil mirando a la derecha; camisón claro, toquilla oscura por los hombros, pelo recogido
    s='<ellipse cx="2" rx="24" ry="5" fill="#000" opacity=".55"/>'
    s+=P('M-16 -2 L-13 -64 H13 L17 -2Z','#cfc6b4',L)+'<path d="M-10 -2h9M4 -2h9" stroke="#2a1e16" stroke-width="4" stroke-linecap="round"/>'
    s+=P('M-12 -62 L-10 -108 Q2 -116 12 -106 L14 -62Z','#d8d0c0',L)
    s+=P('M-14 -70 L-12 -108 Q2 -118 14 -106 L16 -76 Q2 -66 -14 -70Z','#5a2e2a',L)  # toquilla
    s+=S('M6 -100 Q18 -86 22 -72','#5a2e2a',8,L)+f'<circle cx="23" cy="-70" r="4.5" fill="{SK}"/>'
    s+=f'<rect x="-1" y="-118" width="9" height="10" fill="#b38d77"/><circle cx="4" cy="-128" r="12" fill="{SK}"/><path d="M4 -140 A12 12 0 0 0 4 -116Z" fill="#000" opacity=".38"/>'
    s+=f'<path d="M15 -130 l4 4 -4 1" fill="{SK}"/><circle cx="10" cy="-131" r="1.3" fill="#111"/><path d="M8 -121 q3 1 6 -1" stroke="#7a4a3a" stroke-width="1.3" fill="none"/>'
    s+='<path d="M-9 -126 Q-10 -142 4 -142 Q16 -142 16 -132 Q8 -137 -2 -133 Q-6 -128 -9 -120Z" fill="#2a1a14"/><circle cx="-9" cy="-130" r="6.5" fill="#2a1a14"/>'
    return s
def amona(L):  # la abuela: de perfil, encorvada, de negro, moño blanco y bastón
    s='<ellipse cx="4" rx="24" ry="5" fill="#000" opacity=".55"/>'
    s+=P('M-15 -2 L-12 -56 H14 L18 -2Z','#1a1618',L)+'<path d="M-9 -2h9M5 -2h9" stroke="#060606" stroke-width="4" stroke-linecap="round"/>'
    s+=P('M-12 -54 L-8 -96 Q6 -106 16 -92 L14 -54Z','#221c1e',L)
    s+=S('M10 -90 Q22 -74 26 -58','#221c1e',8,L)+f'<circle cx="26" cy="-56" r="4.5" fill="{SK}"/><path d="M27 -58 L31 -2" stroke="#4a3424" stroke-width="3"/>'
    s+=f'<rect x="3" y="-104" width="9" height="9" fill="#b38d77"/><circle cx="10" cy="-112" r="11.5" fill="#c9a892"/><path d="M10 -123.5 A11.5 11.5 0 0 0 10 -100.5Z" fill="#000" opacity=".38"/>'
    s+=f'<path d="M20 -114 l4 4 -4 1" fill="#c9a892"/><circle cx="16" cy="-115" r="1.2" fill="#111"/><path d="M13 -106 q3 1 6 0" stroke="#6a4a3a" stroke-width="1.2" fill="none"/><path d="M14 -118 l5 -1" stroke="#6a5a4a" stroke-width="1"/>'
    s+='<path d="M-1 -110 Q-1 -125 10 -125 Q21 -125 21 -116 Q12 -120 4 -116 Q1 -110 -1 -104Z" fill="#d8d4cc"/><circle cx="-2" cy="-114" r="6" fill="#d8d4cc"/>'
    return s
def miren(L):  # la niña: camisón blanco, pelo oscuro, de perfil
    s='<ellipse cx="2" rx="16" ry="4" fill="#000" opacity=".55"/>'
    s+='<path d="M-4 0 V-12 M4 0 V-12" stroke="#c8a089" stroke-width="3"/>'
    s+=P('M-11 -10 L-8 -52 Q1 -58 9 -52 L12 -10Z','#e8e2d6',L)
    s+=S('M5 -48 Q14 -40 16 -30','#e8e2d6',6,L)+f'<circle cx="16" cy="-28" r="3.5" fill="{SK}"/>'
    s+=f'<circle cx="2" cy="-66" r="10" fill="{SK}"/><path d="M2 -76 A10 10 0 0 0 2 -56Z" fill="#000" opacity=".35"/><circle cx="7" cy="-68" r="1.1" fill="#111"/><path d="M11 -68 l3 3 -3 1" fill="{SK}"/>'
    s+='<path d="M-9 -62 Q-10 -78 3 -78 Q13 -78 13 -70 Q5 -74 -2 -70 Q-6 -64 -8 -52Z" fill="#2a1a14"/>'
    return s
def amona_manta(L):  # sentada en una caja de pescado, envuelta en una manta, tosiendo (de perfil, mira a la derecha)
    s='<ellipse cx="2" rx="30" ry="5" fill="#000" opacity=".55"/><rect x="-24" y="-26" width="48" height="26" fill="#5a4630"/><path d="M-24 -13h48" stroke="#3a2c1e" stroke-width="2"/>'
    s+=P('M-20 -24 Q-24 -60 -10 -84 Q6 -96 18 -82 Q28 -56 24 -24Z','#6a6a5a',L)+'<path d="M-16 -50 L22 -54 M-18 -36 L24 -40" stroke="#4a4a3e" stroke-width="2"/>'
    s+=f'<circle cx="21" cy="-58" r="4.5" fill="#c9a892"/>'
    s+=f'<circle cx="8" cy="-96" r="11" fill="#c9a892"/><path d="M8 -107 A11 11 0 0 0 8 -85Z" fill="#000" opacity=".38"/><circle cx="14" cy="-98" r="1.2" fill="#111"/><path d="M15 -90 q3 0 5 1" stroke="#6a4a3a" stroke-width="1.4" fill="none"/>'
    s+='<path d="M-6 -88 Q-8 -112 8 -112 Q22 -112 22 -100 Q12 -106 2 -102 Q-2 -94 -6 -86Z" fill="#d8d4cc"/>'
    s+=P('M-14 -86 Q-12 -114 8 -114 Q24 -112 22 -96 Q10 -108 -2 -100 Q-8 -92 -14 -82Z','#6a6a5a',L)  # la manta por la cabeza
    return s
def patxi(L):  # el padre: de perfil, txapela, camisa y pantalón de faena, ancho de espaldas
    s='<ellipse cx="2" rx="28" ry="5" fill="#000" opacity=".55"/>'
    s+='<path d="M-6 -2 V-56 M8 -2 V-56" stroke="#2a2a30" stroke-width="10" stroke-linecap="round"/><path d="M-12 -2h12M2 -2h14" stroke="#0a0806" stroke-width="5" stroke-linecap="round"/>'
    s+=P('M-16 -54 L-14 -108 Q2 -118 16 -108 L18 -54Z','#d8d0bc',L)+'<path d="M-15 -60h34" stroke="#3a2a1e" stroke-width="4"/>'
    s+=S('M8 -102 Q22 -86 26 -66','#d8d0bc',10,L)+f'<circle cx="27" cy="-64" r="5.5" fill="{SK}"/>'
    s+=f'<rect x="-1" y="-122" width="10" height="11" fill="#b38d77"/><circle cx="5" cy="-132" r="13" fill="{SK}"/><path d="M5 -145 A13 13 0 0 0 5 -119Z" fill="#000" opacity=".38"/>'
    s+=f'<path d="M17 -134 l4 4 -4 1" fill="{SK}"/><circle cx="11" cy="-135" r="1.4" fill="#111"/><path d="M6 -124 q6 2 12 -1" stroke="#3a2a20" stroke-width="3" fill="none"/>'
    s+='<ellipse cx="4" cy="-143" rx="17" ry="5.5" fill="#141418"/><circle cx="4" cy="-149" r="2" fill="#141418"/>'
    return s
def patxi_manta(L):  # sentado en una caja de pescado, con una manta por los hombros, tosiendo
    s='<ellipse cx="2" rx="30" ry="5" fill="#000" opacity=".55"/><rect x="-24" y="-26" width="48" height="26" fill="#5a4630"/><path d="M-24 -13h48" stroke="#3a2c1e" stroke-width="2"/>'
    s+='<path d="M8 -28 L30 -28 L32 -2" stroke="#2a2a30" stroke-width="10" fill="none" stroke-linejoin="round"/><path d="M28 -2h12" stroke="#0a0806" stroke-width="5" stroke-linecap="round"/>'
    s+=P('M-20 -24 Q-24 -60 -12 -90 Q6 -100 18 -88 Q28 -58 24 -24Z','#6a6a5a',L)+'<path d="M-16 -52 L22 -56 M-18 -38 L24 -42" stroke="#4a4a3e" stroke-width="2"/>'
    s+=f'<circle cx="20" cy="-60" r="5" fill="{SK}"/>'
    s+=f'<circle cx="6" cy="-104" r="12" fill="{SK}"/><path d="M6 -116 A12 12 0 0 0 6 -92Z" fill="#000" opacity=".38"/><circle cx="12" cy="-106" r="1.3" fill="#111"/><path d="M14 -98 q3 0 5 1" stroke="#6a4a3a" stroke-width="1.4" fill="none"/>'
    s+='<ellipse cx="5" cy="-114" rx="16" ry="5" fill="#141418"/><circle cx="5" cy="-120" r="2" fill="#141418"/>'
    return s
def nino(L):  # el crío (unos ocho años): camisón, pelo corto, descalzo
    s='<ellipse cx="2" rx="16" ry="4" fill="#000" opacity=".55"/>'
    s+='<path d="M-4 0 V-14 M4 0 V-14" stroke="#c8a089" stroke-width="3.4"/>'
    s+=P('M-10 -12 L-8 -54 Q1 -60 9 -54 L11 -12Z','#e0dace',L)
    s+=S('M5 -50 Q14 -40 16 -30','#e0dace',6,L)+f'<circle cx="16" cy="-28" r="3.5" fill="{SK}"/>'
    s+=f'<circle cx="2" cy="-68" r="10" fill="{SK}"/><path d="M2 -78 A10 10 0 0 0 2 -58Z" fill="#000" opacity=".35"/><circle cx="7" cy="-70" r="1.1" fill="#111"/><path d="M11 -70 l3 3 -3 1" fill="{SK}"/>'
    s+='<path d="M-8 -66 Q-9 -80 3 -79 Q12 -79 12 -72 Q5 -75 -2 -72 Q-6 -70 -8 -64Z" fill="#2a1a14"/>'
    return s
def perro(L):  # perrillo de la casa, de perfil mirando a la derecha: blanco con manchas canela
    s='<ellipse cx="0" rx="20" ry="3.5" fill="#000" opacity=".5"/>'
    s+='<path d="M-12 0 V-12 M-6 0 V-12 M8 0 V-12 M13 0 V-12" stroke="#e8e0d0" stroke-width="3.4" stroke-linecap="round"/>'
    s+='<path d="M-16 -10 Q-18 -24 -4 -24 L12 -24 Q18 -24 18 -12 Q16 -8 10 -9 L-10 -9 Q-16 -8 -16 -10Z" fill="#e8e0d0"/><ellipse cx="0" cy="-19" rx="7" ry="5" fill="#b87a3a"/>'
    s+='<path d="M-15 -20 Q-24 -28 -22 -34" stroke="#e8e0d0" stroke-width="3" fill="none" stroke-linecap="round"/>'
    s+='<circle cx="17" cy="-28" r="7" fill="#e8e0d0"/><path d="M21 -27 l7 2 l-6 3z" fill="#e8e0d0"/><circle cx="28" cy="-25" r="1.4" fill="#111"/><circle cx="19" cy="-30" r="1.2" fill="#111"/>'
    s+='<path d="M12 -33 q-3 6 0 9 q4 -2 3 -9z" fill="#b87a3a"/>'
    return s

# ---------- Día 22: Lola, atacada en su camerino ----------
def lola_tumbada(L):  # sin sentido en el diván, boca arriba: la cabeza a la izquierda, en el cojín; un brazo cuelga
    s='<path d="M-66 -22 Q-60 -32 -40 -30 L40 -26 Q58 -24 60 -14 L58 -4 L-62 -6 Q-70 -12 -66 -22Z" fill="#6a1418"/>'  # el vestido
    s+='<path d="M40 -26 l3 7 3 -7 3 7 3 -7 3 7" stroke="#8a2020" stroke-width="1.4" fill="none"/>'
    s+='<path d="M58 -16 h30 M58 -9 h30" stroke="#c8a089" stroke-width="3.4"/><path d="M88 -19 v6 M88 -12 v6" stroke="#3a0e0e" stroke-width="3"/>'
    s+='<path d="M-44 -14 Q-46 4 -52 22" stroke="#c8a089" stroke-width="4.6" fill="none" stroke-linecap="round"/>'  # el brazo que cuelga
    s+='<path d="M-70 -26 Q-66 -32 -58 -30 Q-54 -24 -58 -18Z" fill="#e8dcd0"/>'
    s+='<circle cx="-80" cy="-24" r="11" fill="#e0b89a"/><path d="M-82 -32 q2 3 0 6" stroke="#3a2420" stroke-width="1.2" fill="none"/><path d="M-72 -26 q1 3 -1 5" stroke="#b01818" stroke-width="1.8" fill="none"/>'
    s+='<path d="M-88 -14 Q-96 -26 -90 -34 Q-82 -40 -74 -34 Q-82 -30 -84 -22 Q-86 -16 -88 -14Z" fill="#0c0808"/><path d="M-92 -34 q-6 -12 -16 -12 q6 6 8 14z" fill="#c8505a"/>'
    return s
def lola_sentada(L):  # ya despierta, sentada en el diván, con la mano en la nuca
    s='<path d="M30 -40 L32 -2 M38 -40 L40 -2" stroke="#c8a089" stroke-width="3.5"/><path d="M28 -2h8M36 -2h8" stroke="#3a0e0e" stroke-width="3"/>'
    s+='<path d="M-14 -36 Q-14 -48 0 -48 L36 -46 Q44 -44 42 -34 Q40 -26 34 -28 L-10 -28 Q-16 -30 -14 -36Z" fill="#6a1418"/>'
    s+=P('M-14 -40 L-12 -96 Q0 -104 14 -96 L16 -40Z','#6a1418',L)
    s+=S('M12 -92 Q24 -104 14 -118','#c8a089',5,L)+S('M-12 -92 Q-18 -70 -6 -56','#c8a089',5,L)
    s+='<path d="M-18 -96 Q0 -88 18 -96 Q24 -88 16 -84 Q0 -80 -16 -84 Q-24 -88 -18 -96Z" fill="#e8dcd0" opacity=".95"/>'
    s+=head(0,-116,12,L)+'<path d="M-7 -117 q3 -1 6 0 M1 -117 q3 -1 6 0" stroke="#3a2420" stroke-width="1.3" fill="none"/><path d="M-3 -109 Q0 -110 3 -109" stroke="#b01818" stroke-width="2.2" fill="none"/>'
    s+='<path d="M-14 -114 Q-16 -132 0 -132 Q16 -132 14 -114 L14 -106 Q12 -102 9 -106 L9 -120 Q0 -124 -9 -120 L-9 -106 Q-12 -102 -14 -106Z" fill="#0c0808"/>'
    return s
