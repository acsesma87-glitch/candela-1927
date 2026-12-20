// ---------- Día 21: el sobre de Don Julián ----------
const d21=()=>D(21).flags;

// --- la báscula: nueve sacos de sal; en uno está el libro y ese pesa más.
// Dos pesadas y abrir un solo saco. El saco bueno no está decidido: la balanza responde siempre
// lo que deja más sacos posibles, así que solo se acierta razonando, no por suerte.
const B21={px:300,py:112,L:140,cuelga:112};
let bas21A=0;
function bas21(){const f=d21();if(!f.bas)f.bas={pos:Array(9).fill(0),pes:[],cand:bas21Todos(),abrir:0};return f.bas}
function bas21Todos(){const c=[];for(let i=0;i<9;i++)c.push([i,1]);return c}
function bas21Saco(x,y,n,k){return `<g transform="translate(${x} ${y}) scale(${k})"><path d="M-19 0 Q-24 -20 -15 -37 L15 -37 Q24 -20 19 0 Z" fill="#c8b48a" stroke="#7a6440" stroke-width="2"/>`+
  `<path d="M-15 -37 Q0 -32 15 -37 L8 -44 Q0 -40 -8 -44 Z" fill="#b09a6c" stroke="#7a6440" stroke-width="1.5"/><path d="M-6 -46 l-5 -6 M0 -46 v-7 M6 -46 l5 -6" stroke="#8a7450" stroke-width="2"/>`+
  `<text x="0" y="-27" text-anchor="middle" font-family="Georgia" font-size="6.5" fill="#6a5434" letter-spacing="1">SAL</text>`+
  `<text x="0" y="-8" text-anchor="middle" font-family="Georgia" font-size="16" font-weight="bold" fill="#2a1d10">${n}</text></g>`}
function bas21Suelo(i){return i<5?[70+i*92,404]:[116+(i-5)*92,474]}
function bas21Plato(p,j){const a=bas21A*Math.PI/180,sg=p===1?-1:1,ex=B21.px+sg*B21.L*Math.cos(a),ey=B21.py+sg*B21.L*Math.sin(a)+B21.cuelga;
  return[ex+((j%3)-1)*32,ey-4-Math.floor(j/3)*31]}
function bas21Pinta(){const s=bas21(),a=bas21A*Math.PI/180;let h='';
  // la cruz y los platos
  h+=`<g transform="rotate(${bas21A} ${B21.px} ${B21.py})"><rect x="${B21.px-B21.L-6}" y="${B21.py-5}" width="${2*B21.L+12}" height="10" rx="4" fill="#b8902e" stroke="#6a4e1e" stroke-width="2"/><circle cx="${B21.px}" cy="${B21.py}" r="9" fill="#d8b24a" stroke="#6a4e1e" stroke-width="2"/></g>`;
  h+=`<path d="M${B21.px} ${B21.py} l0 -46" stroke="#c9a24a" stroke-width="3" transform="rotate(${bas21A} ${B21.px} ${B21.py})"/>`;
  [1,2].forEach(p=>{const sg=p===1?-1:1,ex=B21.px+sg*B21.L*Math.cos(a),ey=B21.py+sg*B21.L*Math.sin(a),py=ey+B21.cuelga;
    h+=`<path d="M${ex} ${ey} L${ex-58} ${py} M${ex} ${ey} L${ex+58} ${py} M${ex} ${ey} L${ex} ${py}" stroke="#8a6a2a" stroke-width="1.6"/>`;
    h+=`<ellipse cx="${ex}" cy="${py+3}" rx="66" ry="9" fill="#a8822a" stroke="#6a4e1e" stroke-width="2"/>`;
    s.pos.map((q,i)=>[q,i]).filter(([q])=>q===p).forEach(([,i],j)=>{const[x,y]=bas21Plato(p,j);h+=bas21Saco(x,y,i+1,.74)})});
  s.pos.forEach((q,i)=>{const[x,y]=bas21Suelo(i);h+=q===0?bas21Saco(x,y,i+1,1):`<ellipse cx="${x}" cy="${y-2}" rx="18" ry="4" fill="#3a2c1e"/>`});
  // la hoja de las pesadas
  h+='<g transform="rotate(-2 660 410)"><rect x="530" y="336" width="260" height="150" fill="#ece2c8"/><text x="546" y="360" font-family="Georgia" font-size="14" font-weight="bold" fill="#5a2a1a">Pesadas</text>'+
    `<text x="774" y="360" text-anchor="end" font-family="Georgia" font-size="12" fill="#5a2a1a">quedan ${2-s.pes.length}</text>`;
  s.pes.forEach((w,k)=>{const r=w.r===0?'iguales':w.r>0?'baja la izq.':'baja la dcha.';
    h+=`<text x="546" y="${388+k*32}" font-family="Georgia" font-style="italic" font-size="12.5" fill="#2a1d10">${k+1}ª · ${w.l.join(' ')} | ${w.d.join(' ')}</text><text x="774" y="${388+k*32}" text-anchor="end" font-family="Georgia" font-size="12" fill="#8a2a20">${r}</text>`});
  h+='</g>';
  if(s.abrir)h+='<text x="250" y="370" text-anchor="middle" font-family="Georgia" font-size="15" font-style="italic" fill="#ffd27a">¿Cuál abro?</text>';
  allSel('.basc21',g=>g.innerHTML=h)}
function bas21Gira(fin){return new Promise(r=>{const a0=bas21A,t0=performance.now();
  const f=t=>{const k=Math.min(1,(t-t0)/900),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;bas21A=a0+(fin-a0)*e;bas21Pinta();k<1?requestAnimationFrame(f):r()};requestAnimationFrame(f)})}
function bas21Donde(x,y){const s=bas21();
  for(let i=0;i<9;i++){const q=s.pos[i];if(q!==0)continue;const[px,py]=bas21Suelo(i);if(Math.abs(x-px)<26&&y>py-52&&y<py+6)return i}
  for(const p of[1,2]){const en=s.pos.map((q,i)=>[q,i]).filter(([q])=>q===p);for(let j=0;j<en.length;j++){const[px,py]=bas21Plato(p,j);if(Math.abs(x-px)<17&&y>py-38&&y<py+4)return en[j][1]}}
  return -1}
async function bas21Toca(x,y){const s=bas21(),i=bas21Donde(x,y);if(i<0)return;
  if(s.abrir){await bas21Abre(i);return}
  const n=p=>s.pos.filter(q=>q===p).length;let q=s.pos[i];
  do{q=(q+1)%3}while(q!==0&&n(q)>=6);
  s.pos[i]=q;AU.sfx('arrastre',.5);save();if(bas21A)await bas21Gira(0);else bas21Pinta()}
async function bas21Pesa(){const s=bas21();
  if(s.pes.length>=2){await bubble('(Ya no da tiempo a otra pesada: el guarda está al llegar. Hay que abrir un saco.)',3600);return}
  const l=[],d=[];s.pos.forEach((q,i)=>{if(q===1)l.push(i);if(q===2)d.push(i)});
  if(!l.length&&!d.length){await bubble('(Primero, sacos en los platos. Toca un saco para pasarlo al plato de la izquierda; otra vez, al de la derecha; otra, al suelo.)',4600);return}
  if(l.length!==d.length){await bubble('(Con más sacos en un plato que en otro, siempre bajará el que lleva más. Así no se sabe nada: el mismo número en cada plato.)',4400);return}
  // la balanza contesta lo que deja más sacos posibles
  const g={'1':[],'0':[],'-1':[]};s.cand.forEach(c=>{const v=l.includes(c[0])?c[1]:d.includes(c[0])?-c[1]:0;g[v].push(c)});
  let mx=Math.max(...Object.values(g).map(a=>a.length));const ops=Object.keys(g).filter(k=>g[k].length===mx);const r=+ops[Math.floor(Math.random()*ops.length)];
  s.cand=g[r];s.pes.push({l:l.map(i=>i+1),d:d.map(i=>i+1),r});save();AU.sfx('clic');
  await bas21Gira(r===0?0:-9*r);AU.sfx('golpe',.25);
  await bubble(r===0?'La balanza se queda quieta. Iguales.':r>0?'Baja el plato de la izquierda.':'Baja el plato de la derecha.',2400);
  if(s.pes.length>=2)await bubble('(Se oyen pasos al fondo del muelle. Ya no hay tiempo para otra pesada.)',3200)}
async function bas21Abre(i){const s=bas21();s.abrir=0;save();AU.sfx('papel');
  if(s.cand.every(c=>c[0]===i)){
    await bubble(`Descoso el saco ${i+1}. Entre la sal, un paquete envuelto en hule.`,4000);
    d21().vagon=1;save();goScene(3);return}
  await bubble(`Descoso el saco ${i+1}… Solo sal.`,2600);shake();AU.sfx('paso');
  await bubble('Pasos en la grava. El guarda. Nos escondemos detrás del vagón hasta que se aleja, con el corazón en la boca.',4400);
  const f21=d21();f21.fallos=(f21.fallos||0)+1;
  await talk('Aitor','(Muy bajo.) He vuelto a coser el saco. Otra vez, y esta vez pensando: no podemos abrir a ciegas.');
  if(f21.fallos>=2)await talk('Aitor','Oye… ¿y si no subimos todos los sacos a la balanza? Los que se quedan en el suelo también dicen algo.');
  endTalk();
  d21().bas=null;save();bas21A=0;bas21Pinta()}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.bascula21||busy||tool!=='mano'||d21().vagon)return;if(!st.contains(e.target)&&e.target!==st)return;
  const[x,y]=rel(e);run(()=>bas21Toca(x,y))},true);

const CARTA21='<div style="text-align:left;font-size:15px;line-height:1.75;font-family:Georgia,serif;font-style:italic"><b style="font-style:normal;color:#8a2a20">Altamar, 29 de noviembre de 1927</b><br>A quien traiga mi ficha:<br><br>Si está leyendo esto, es que no llegué.<br><br>Me muero. El doctor me da unos meses, y no quiero irme con esto encima. Desde hace dos años paso género con Francia, de ida y de vuelta, en las latas de la conservera: unas veces una cosa y otras otra, y para gente distinta. Yo pago; otros ponen la barca y cargan. Qué se pasa, para quién y cuándo, todo está apuntado.<br><br>El día 1 de diciembre pensaba llevar a la Guardia Civil de San Sebastián mi libro de cuentas. No el libro de envíos de la oficina, que sin la rueda no dice nada: el mío, el de verdad, con lo que se ha pagado, a quién y cuándo. A los que están metidos ya les he dicho que lo dejo. No les ha gustado.<br><br>El libro está en la vía de la conservera, en el vagón de la sal, cosido dentro de uno de los sacos.<br><br>A Leonor y a Clara les dejo todo arreglado. Y que a los Goñi no les falte de nada.<br><br><span style="font-style:normal">Julián Arrieta</span></div>';
const LIBRO21='<div style="text-align:left;font-size:14px;line-height:1.7;font-family:Georgia,serif"><b style="color:#8a2a20">Cuentas · 1926–1927</b><br><i>O.: Cap. Olaso (pone la barca, la Gaviota) · R.: Mateo, el Rubio (carga las latas)</i><br><br>…<br>5-XI · tabaco · Bayona · O. 400 · R. 60<br>12-XI · café · Biarritz · O. 400 · R. 60<br>19-XI · entrega de M. · San Juan de Luz · O. 400 · R. 60<br>26-XI · tabaco · Biarritz · O. 400 · R. 60<br>30-XI · entrega de M. · O. 400 · R. 60 · <u>pendiente</u><br><br><i>Al margen, con la letra de Julián: «Se acabó. El 1, a San Sebastián».</i></div>';

// --- la detención: los sacan por la puerta, Olaso forcejea y, al irnos, se los llevan calle abajo
const anda21=(sel,dx,ms)=>allSel(sel,g=>{g.style.transition=`transform ${ms}ms linear`;g.style.transform=`translate(${dx}px,0px)`;
  g.animate([{translate:'0 0'},{translate:'0 -3px'},{translate:'0 0'}],{duration:420,iterations:Math.ceil(ms/420)})});
function det21Pre(){const f=d21();if(f.det){allSel('.grupoO21,.mateoG21',g=>{g.style.opacity=1})}else allSel('.grupoO21,.mateoG21',g=>{g.style.opacity=0;g.style.transform='translate(30px,-4px)'})}
async function det21Salen(){AU.sfx('cerradura');allSel('.grupoO21',g=>{g.style.transition='opacity .5s, transform 1.4s ease-out';g.style.opacity=1;g.style.transform='translate(0px,0px)'});AU.sfx('paso');await sleep(900);
  allSel('.mateoG21',g=>{g.style.transition='opacity .5s, transform 1.4s ease-out';g.style.opacity=1;g.style.transform='translate(0px,0px)'});AU.sfx('paso');await sleep(1500)}
function det21Tiron(){AU.sfx('arrastre');allSel('.olasoT21',g=>g.animate([{transform:'translateX(0)'},{transform:'translateX(16px)'},{transform:'translateX(-6px)'},{transform:'translateX(3px)'},{transform:'translateX(0)'}],{duration:650,easing:'ease-out'}))}
async function det21Llevan(){anda21('.grupoO21',-420,3200);await sleep(500);anda21('.mateoG21',-480,3400);for(let k=0;k<6;k++){AU.sfx('paso',.3);await sleep(520)}
  allSel('.ibarraG21',g=>{g.style.transition='transform 1.6s ease-in-out';g.style.transform='translate(36px,0px)'});await sleep(1700)}
DAYS[21]=[
// ===== Periódico =====
{svg:SVG.periodico21,dark:0,tools:['mano','linterna','lupa'],cartel:'MIÉRCOLES<br>21 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p21goni',tool:'lupa',x:243,y:250,w:280,h:110,act:async()=>{await bubble('Los Goñi, salvados. El periódico no dice quién atrancó la puerta. Ni lo dirá.',3600)}},
  {id:'p21ecos',tool:'lupa',x:600,y:420,w:300,h:80,act:async()=>{await bubble('Olaso, desaparecido de Capitanía. Y la Guardia Civil preguntando por barcas…',3600)}},
 ],
 enter:async()=>{nar('Miércoles. Llevo la ficha del Casino en el bolsillo desde el primer día. Esta noche, sin poder dormir, la miré al trasluz: en el canto tiene una muesca y unas letras rayadas con una punta: «Z. 29».<br><br><i>Z. de Zubeldia. 29 de noviembre: la víspera.</i>');
   narBtn('Ir a El Monte',async()=>{narPaso('El Monte abre tarde. Zubeldia ya está detrás del mostrador, con sus manguitos y sus quevedos.');await sleep(4200);goScene(1)})}},

// ===== El Monte =====
{svg:SVG.tienda14,pre:()=>{espejoPinta14();allSel('.cajaAb',g=>g.style.display='');allSel('.cajaCe',g=>g.style.display='none');allSel('.aitR14',g=>g.style.display='none');allSel('.aitC21',g=>g.style.display='');allSel('.sobreCaja',g=>g.style.display=d21().sobre?'none':'')},dark:.05,tools:['mano','linterna','lupa'],cartel:'EL MONTE<br>CASA ZUBELDIA, PRÉSTAMOS',
 spots:[
  {id:'zubeldia21',tool:'mano',x:650,y:310,r:60,once:false,act:async()=>{const f=d21();
    if(f.sobre){await talk('Zubeldia','Yo ya he cumplido con Don Julián, señorita. Ahora cumpla usted.');endTalk();return}
    await talk('Candela','(Deja la ficha roja en el mostrador, con el canto hacia él.) «Z. 29».');
    await talk('Zubeldia','(Se ajusta los quevedos. La mira mucho rato.) La muesca la hice yo, con esta lima. (Levanta la vista.) ¿De dónde la ha sacado?');
    await talk('Candela','De la mano de Don Julián. La apretaba cuando lo encontraron en las rocas.');
    await talk('Zubeldia','(Calla un momento.) El 29 me dejó un sobre y esta ficha. Me dijo: «El sobre, solo a quien traiga la ficha. Ni a mi mujer, ni a mis hijos, ni al comisario». Una ficha del Casino no la mira nadie dos veces, dijo.');
    allSel('.sobreCaja',g=>g.style.display='none');AU.sfx('papel');
    await talk('Zubeldia','(Abre la caja fuerte y deja el sobre lacrado en el mostrador.) Pensé que se la llevaría a la tumba. Ya veo que no.');endTalk();
    f.sobre=1;save();AU.sfx('papel');objeto({id:'sobre21',t:'El sobre de Don Julián',d:'Lacrado con el sello de los Arrieta. Zubeldia lo guardaba para quien trajera la ficha del Casino.'});
    await docShow(CARTA21);
    await talk('Aitor','(Lee por encima de tu hombro.) El 1 de diciembre lo iba a entregar todo… y el 30 por la noche aparece muerto en las rocas.');
    await talk('Candela','Y alguien se tomó la molestia de que pareciera un suicidio. Ninguna póliza paga a un suicida, Aitor: con un suicidio, Leonor no cobra nada.');
    await talk('Aitor','Así que a Leonor no le convenía nada que pareciera que se había tirado.');
    await talk('Candela','Los que tenían miedo a ese libro son los que salen en él.');endTalk();
    persona('Doña Leonor','Julián le dejaba todo arreglado. Con la muerte disfrazada de suicidio, el seguro no le pagaba.');
    await pista('carta21','La carta de Julián','En el sobre de Zubeldia, una carta de Julián del 29: estaba enfermo y quería dejar el contrabando; el 1 de diciembre iba a llevar a la Guardia Civil el libro de cuentas («lo que se ha pagado, a quién y cuándo») y ya había avisado a los que estaban metidos. El libro está cosido dentro de uno de los sacos del vagón de la sal, en la vía de la conservera.');
    await pista('descarte21','A Leonor no le convenía','A Julián lo mataron disfrazándolo de suicidio, y con un suicidio el seguro no paga: Doña Leonor, la beneficiaria, no cobraba nada.')}},
 ],
 enter:async()=>{nar('La tienda de Zubeldia, con su loro disecado y su caja fuerte.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Ir a la vía de la conservera';
   b.onclick=()=>run(async()=>{if(!hasP('carta21')){await bubble('(Antes, el sobre.)',2400);return}
     await talk('Aitor','¿Vamos ya a la conservera?');
     await talk('Candela','¿A plena luz, con toda la conservera trabajando? Esta noche, cuando cierren.');endTalk();
     narPaso('Volvemos a casa a esperar a que anochezca.');await sleep(3000);goScene(6)});a.appendChild(b)}},

// ===== La báscula (puzle) =====
{svg:SVG.bascula21,pre:()=>{bas21A=0;bas21Pinta()},dark:0,tools:['mano'],
 enter:async()=>{bas21A=0;bas21Pinta();
   nar('Nueve sacos iguales, cosidos y con el plomo de la conservera. En uno está el libro, y el libro pesa: ese saco pesará algo más que los otros.<br><br>Descoser un saco hace ruido y el guarda vuelve enseguida: solo da tiempo a pesar dos veces y a abrir uno.<br><br><i>Toca un saco para pasarlo al plato de la izquierda; otra vez, al de la derecha; otra, al suelo.</i>');
   const a=$('#acts');a.innerHTML='';
   [['Pesar',()=>run(bas21Pesa)],['Abrir un saco',()=>run(async()=>{const s=bas21();s.abrir=1;save();bas21Pinta();await bubble('(Toca el saco que quieres abrir.)',2400)})],
    ['Bajar los sacos',()=>run(async()=>{const s=bas21();s.pos=Array(9).fill(0);s.abrir=0;save();AU.sfx('arrastre');await bas21Gira(0)})]].forEach(([t,fn])=>{const b=document.createElement('button');b.className='go';b.textContent=t;b.onclick=fn;a.appendChild(b)})}},

// ===== El libro =====
{svg:SVG.bascula21,pre:()=>{bas21A=0;bas21Pinta()},dark:.1,tools:['mano'],
 enter:async()=>{nar('Dentro del hule, un libro pequeño de tapas negras, con la letra de Julián. No es el libro de envíos de la oficina: es su libro de cuentas, el de verdad.');await sleep(1200);
   await docShow(LIBRO21);
   await talk('Aitor','(Vuelve a coser el saco y lo sube al vagón con los demás.) «O.» y «R.». Olaso pone la barca y el Rubio carga. Con fechas y pesetas.');
   await talk('Candela','Esto no es un rumor de taberna. Esto lo entiende hasta Ibarra.');endTalk();
   persona('Olaso','En el libro de cuentas de Julián: «O.», pone la barca (la Gaviota) y cobra 400 pesetas por entrega. Julián iba a entregar el libro a la Guardia Civil el 1 de diciembre.');
   persona('Mateo «el Rubio»','En el libro de cuentas de Julián: «R.», carga las latas y cobra 60 pesetas por entrega.');
   await pista('libro21','El libro de cuentas','En el vagón de la sal, el libro de cuentas del contrabando: «O.» (el capitán Olaso, que pone la Gaviota) y «R.» (Mateo, que carga las latas), con cada entrega y lo que cobraban: tabaco, café… y, aparte, un cliente que firma «M.», que no es Mateo (Mateo es «R.»). La del 30-XI, «entrega de M.», quedó pendiente. Al margen: «Se acabó. El 1, a San Sebastián».');
   narBtn('Llevar el libro a Ibarra',async()=>{narPaso('Ibarra lee el libro en su despacho sin decir nada. Luego coge el sombrero. «Esto sí lo entiende un juez», dice. Esa misma noche…');await sleep(4800);goScene(4)})}},

// ===== Esa noche, en Capitanía =====
{svg:SVG.detencion21,pre:det21Pre,dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>CAPITANÍA, ESA NOCHE',
 spots:[
  {id:'olaso21',tool:'mano',x:300,y:360,r:44,once:false,when:()=>!d21().idos,act:async()=>{det21Tiron();await talk('Olaso','(Forcejea con el guardia.) ¡El tabaco, sí! ¡La barca, sí! ¡Pero yo a Julián no le toqué un pelo!');endTalk()}},
  {id:'mateo21',tool:'mano',x:380,y:360,r:40,once:false,when:()=>!d21().idos,act:async()=>{await talk('Mateo «el Rubio»','(Sin levantar la cabeza.) Dígale a Clara que no se preocupe por mí. Y que siga imprimiendo.');endTalk()}},
  {id:'ibarra21',tool:'mano',x:520,y:360,r:44,once:false,act:async()=>{await talk('Comisario Ibarra','Contrabandistas que se pelean por el dinero, señorita. Julián quería hablar y estos dos no le dejaron. Caso cerrado. Y esta vez de verdad.');endTalk()}},
 ],
 enter:async()=>{const f=d21();nar('A la puerta de Capitanía, dos guardias civiles sacan a Olaso. Mateo ya está fuera, esposado. Ibarra lo mira todo con las manos en los bolsillos.');
   if(!f.det){await det21Salen();f.det=1;save();await sleep(400);det21Tiron();
     await talk('Olaso','(A gritos, forcejeando con el guardia.) ¡Contrabando, sí! ¡Yo no he matado a nadie! ¡Esa noche yo estaba…! (Se calla de golpe.)');
     await talk('Aitor','(En voz baja.) ¿Estaba dónde?');endTalk()}
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!d21().idos){d21().idos=1;save();await det21Llevan();await bubble('Ibarra se queda solo bajo la farola, encendiendo un cigarro.',3000)}
     narPaso('Volvemos a casa por el muelle. En la Gaviota, a oscuras, no hay nadie.');await sleep(3600);goScene(5)});a.appendChild(b)}},

// ===== Esa noche, en casa =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===21).length}.<br>Julián iba a entregar el libro del contrabando el 1 de diciembre, y el 30 lo mataron. Olaso y Mateo salen en el libro y ya están en el calabozo. Leonor no ganaba nada con un suicidio.`);
   await sleep(5200);narAdd('Ibarra da el caso por cerrado.<br><br>Pero Olaso, cuando se lo llevaban, empezó a decir dónde estaba esa noche… y se calló.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 21 resuelto. Olaso y Mateo, detenidos.')})}},

// ===== En casa, esperando a que anochezca =====
{svg:SVG.noche,dark:.3,tools:['mano','linterna','lupa'],laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA TARDE',
 enter:async()=>{nar('En casa, esperando a que anochezca. Leo la carta de Julián otra vez. «Cosido dentro de uno de los sacos.»<br><br>Laika y Eki no entienden por qué no nos sentamos.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Ir a la conservera';
   b.onclick=()=>run(async()=>{narPaso('A las once, con la conservera ya a oscuras, salimos por la calle de atrás, sin farol.');await sleep(3600);goScene(7)});a.appendChild(b)}},

// ===== La tapia de la conservera =====
{svg:SVG.tapia21,pre:()=>{if(d21().guarda)allSel('.guarda21',g=>{g.style.transition='none';g.style.transform='translate(170px,-14px)';g.style.opacity=0})},dark:0,tools:['mano','linterna','lupa'],cartel:'LA CONSERVERA<br>LA TAPIA DE LA VÍA',
 spots:[
  {id:'guarda21',tool:'lupa',x:612,y:240,w:50,h:50,once:false,when:()=>!d21().guarda,act:async()=>{d21().guarda=1;save();
    allSel('.guarda21',g=>{g.style.transform='translate(170px,-14px)';g.style.opacity=0});
    await bubble('El guarda, con su farol, se aleja hacia los almacenes… y dobla la esquina. Tarda un buen rato en dar la vuelta entera.',4400)}},
  {id:'porton21',tool:'mano',x:400,y:350,w:140,h:110,once:false,act:async()=>{AU.sfx('cerradura');await bubble('El portón de la vía, con cadena y candado. Por aquí no.',2800)}},
  {id:'cajas21',tool:'mano',x:600,y:375,w:90,h:100,once:false,act:async()=>{if(!d21().guarda){await bubble('(Antes de saltar, ver dónde anda el guarda.)',2800);return}
    AU.sfx('paso');await bubble('Aitor sube a las cajas, me da la mano y saltamos la tapia. Al otro lado, la vía muerta.',4000);
    narPaso('El vagón de la sal está al fondo de la vía muerta, junto al muelle de carga y su báscula. Aitor descorre la portezuela y baja los nueve sacos, uno a uno, sin hacer ruido.');await sleep(5400);goScene(2)}},
 ],
 enter:async()=>{nar('La tapia de atrás de la conservera, por donde entra la vía. El portón está cerrado con cadena. Arrimadas a la tapia, unas cajas viejas.<br><br>Al fondo, entre los almacenes, se mueve un farol.')}},
];
