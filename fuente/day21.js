// ---------- Día 21: el sobre de Don Julián ----------
const d21=()=>D(21).flags;

// --- la vía muerta de la conservera: hay que llevar el vagón de la sal al fondo de la vía 3, bajo la grúa,
// y dejar todo lo demás como dice la pizarra del guardagujas (para que mañana nadie note nada).
// La locomotora está en la vía de maniobras, que solo tiene sitio para ella y dos vagones.
// Tocar un vagón de una vía: la locomotora lo engancha y se lo lleva con todos los que tenga delante.
// Tocar un vagón del tren: se marca desde ahí hasta el final; luego, tocar una vía: los deja ahí (sin marcar, los deja todos).
const V21={cap:[4,2,3],tren:2,y:[130,250,370],x0:435,paso:90,txL:165,
  ini:[['vacio','carbon','latas','sal'],[],['madera','cajas']],meta:[['vacio','carbon','latas'],[],['madera','cajas','sal']],
  nom:{vacio:'VACÍO',carbon:'CARBÓN',latas:'LATAS',sal:'SAL',madera:'MADERA',cajas:'CAJAS'}};
let via21Sel=null;
function via21(){const f=d21();if(!f.via)f.via={t:[],v:V21.ini.map(a=>a.slice())};return f.via}
function via21Pos(i,j){const s=via21(),L=s.v[i];return[V21.x0+(V21.cap[i]-L.length+j)*V21.paso,V21.y[i]]}// los vagones, arrimados al tope
function via21Vagon(k,x,y,marca){const col={vacio:'#6a5a46',carbon:'#1a1a1c',latas:'#8a8a84',sal:'#efeae0',madera:'#8a5a2a',cajas:'#b89a62'}[k];
  let h=`<g transform="translate(${x} ${y})"><rect x="-41" y="-21" width="82" height="42" rx="3" fill="#3a2a1e"/><rect x="-37" y="-17" width="74" height="34" fill="${k==='vacio'?'#2a2018':col}"/>`;
  if(k==='carbon')h+=[...Array(9)].map((_,i)=>`<circle cx="${-28+(i%5)*14}" cy="${-8+Math.floor(i/5)*14}" r="5" fill="#2e2e32"/>`).join('');
  if(k==='latas')h+=[...Array(10)].map((_,i)=>`<circle cx="${-29+(i%5)*14.5}" cy="${-7+Math.floor(i/5)*14}" r="5.5" fill="#b8b8b0" stroke="#6a6a64"/>`).join('');
  if(k==='madera')h+=[-9,0,9].map(d=>`<rect x="-34" y="${d-3.5}" width="68" height="7" rx="3.5" fill="#a87440" stroke="#6a4420"/>`).join('');
  if(k==='cajas')h+=[-24,0,24].map(d=>`<rect x="${d-10}" y="-12" width="20" height="24" fill="#c8aa70" stroke="#7a5a2a"/>`).join('');
  if(k==='sal')h+='<path d="M-30 6 Q-10 -12 10 2 Q22 -8 30 6" fill="#fff" opacity=".7"/>';
  h+=`<rect x="-28" y="-9" width="56" height="18" rx="2" fill="#efe6d0" opacity=".92"/><text x="0" y="5" text-anchor="middle" font-family="Georgia" font-size="11" font-weight="bold" fill="#2a1d10">${V21.nom[k]}</text>`;
  if(marca)h+='<rect x="-45" y="-25" width="90" height="50" rx="5" fill="none" stroke="#ffd060" stroke-width="4"/>';
  return h+'</g>'}
function via21Pinta(){const s=via21();let h='';
  s.v.forEach((L,i)=>L.forEach((k,j)=>{const[x,y]=via21Pos(i,j);h+=via21Vagon(k,x,y,false)}));
  // la locomotora (mirando a la aguja) y los vagones que lleva enganchados
  h+='<g transform="translate(75 250)"><rect x="-38" y="-19" width="76" height="38" rx="4" fill="#1e2a24"/><rect x="-38" y="-19" width="26" height="38" fill="#2a3a32"/><circle cx="22" cy="0" r="10" fill="#141c18"/><circle cx="22" cy="0" r="4" fill="#3a3a3a"/><path d="M38 -10 v20" stroke="#c9a24a" stroke-width="3"/></g>';
  s.t.forEach((k,j)=>{h+=`<path d="M${V21.txL+j*V21.paso-49} 250 h8" stroke="#2a2a2a" stroke-width="4"/>`+via21Vagon(k,V21.txL+j*V21.paso,250,via21Sel!=null&&j>=via21Sel)});
  allSel('.via21',g=>g.innerHTML=h)}
async function via21Toca(x,y){const s=via21();
  // ¿un vagón del tren?
  for(let j=0;j<s.t.length;j++){if(Math.abs(x-(V21.txL+j*V21.paso))<44&&Math.abs(y-250)<24){via21Sel=via21Sel===j?null:j;AU.sfx('tic');via21Pinta();return}}
  // ¿un vagón de una vía?: engancharlo con los que tiene delante
  for(let i=0;i<3;i++)for(let j=0;j<s.v[i].length;j++){const[px,py]=via21Pos(i,j);if(Math.abs(x-px)<44&&Math.abs(y-py)<24){
    if(via21Sel!=null){await bubble('(Primero, deja los vagones marcados en una vía libre: toca un trozo de vía vacío.)',3000);return}
    if(s.t.length+j+1>V21.tren){await bubble(`(En la vía de maniobras solo caben la locomotora y dos vagones. ${j+1>1?'Para llegar a ese hay que sacar los que tiene delante, y son demasiados.':'Ya lleva dos.'})`,3800);return}
    s.t=s.t.concat(s.v[i].slice(0,j+1));s.v[i]=s.v[i].slice(j+1);AU.sfx('golpe',.35);save();via21Pinta();await sleep(250);return}}
  // ¿un trozo de vía?: dejar ahí los vagones marcados (o todos)
  let via=-1;if(x>380){V21.y.forEach((vy,i)=>{if(Math.abs(y-vy)<34&&x<(i===0?780:i===1?600:690))via=i})}else if(x>320&&x<=380){via=y<200?0:y>300?2:1}
  if(via<0||!s.t.length)return;
  const desde=via21Sel==null?0:via21Sel,mv=s.t.slice(desde);
  if(s.v[via].length+mv.length>V21.cap[via]){await bubble('(En esa vía no caben tantos.)',2400);return}
  s.v[via]=mv.concat(s.v[via]);s.t=s.t.slice(0,desde);via21Sel=null;AU.sfx('arrastre');save();via21Pinta();
  if(!s.t.length&&JSON.stringify(s.v)===JSON.stringify(V21.meta))await abreVagon21()}
async function abreVagon21(){const f=d21();if(f.vagon)return;f.vagon=1;save();await sleep(500);AU.sfx('cerradura');
  await bubble('El vagón de la sal, bajo la grúa. Y los demás, tal como dice la pizarra. Aitor baja de la locomotora y descorre la portezuela.',4600);
  goScene(3)}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.via21||busy||tool!=='mano'||d21().vagon)return;if(!st.contains(e.target)&&e.target!==st)return;
  const[x,y]=rel(e);run(()=>via21Toca(x,y))},true);

const CARTA21='<div style="text-align:left;font-size:15px;line-height:1.75;font-family:Georgia,serif;font-style:italic"><b style="font-style:normal;color:#8a2a20">Altamar, 29 de noviembre de 1927</b><br>A quien traiga mi ficha:<br><br>Si está leyendo esto, es que no llegué.<br><br>Me muero. El doctor me da unos meses, y no quiero irme con esto encima. Desde hace dos años paso género con Francia, de ida y de vuelta, en las latas de la conservera: unas veces una cosa y otras otra, y para gente distinta. Yo pago; otros ponen la barca y cargan. Qué se pasa, para quién y cuándo, todo está apuntado.<br><br>El día 1 de diciembre pensaba llevar a la Guardia Civil de San Sebastián el libro de cuentas: lo que se ha pagado, a quién y cuándo. A los que están metidos ya les he dicho que lo dejo. No les ha gustado.<br><br>El libro está en la vía de la conservera, en el vagón de la sal.<br><br>A Leonor y a Clara les dejo todo arreglado. Y que a los Goñi no les falte de nada.<br><br><span style="font-style:normal">Julián Arrieta</span></div>';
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
    await pista('carta21','La carta de Julián','En el sobre de Zubeldia, una carta de Julián del 29: estaba enfermo y quería dejar el contrabando; el 1 de diciembre iba a llevar a la Guardia Civil el libro de cuentas («lo que se ha pagado, a quién y cuándo») y ya había avisado a los que estaban metidos. El libro está en el vagón de la sal de la vía de la conservera.');
    await pista('descarte21','A Leonor no le convenía','A Julián lo mataron disfrazándolo de suicidio, y con un suicidio el seguro no paga: Doña Leonor, la beneficiaria, no cobraba nada.')}},
 ],
 enter:async()=>{nar('La tienda de Zubeldia, con su loro disecado y su caja fuerte.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Ir a la vía de la conservera';
   b.onclick=()=>run(async()=>{if(!hasP('carta21')){await bubble('(Antes, el sobre.)',2400);return}
     narPaso('La vía muerta de la conservera, detrás de los almacenes. Los vagones llevan tres semanas quietos. Aitor se sube a la locomotora de maniobras; yo subo a lo alto de la grúa, desde donde se ve toda la vía.');await sleep(5200);goScene(2)});a.appendChild(b)}},

// ===== La vía muerta (puzle) =====
{svg:SVG.via21,pre:()=>{via21Sel=null;via21Pinta()},dark:0,tools:['mano'],
 enter:async()=>{via21Sel=null;via21Pinta();
   nar('El vagón de la sal está al fondo de la vía 1, detrás de otros tres, y solo se puede abrir bajo la grúa, al fondo de la vía 3.<br><br>Pero el guardagujas apunta en su pizarra cómo deja cada vagón: si mañana algo no cuadra, sabrá que alguien ha estado aquí.<br><br>En la vía de maniobras solo caben la locomotora y dos vagones.<br><br><i>Toca un vagón para engancharlo (se lleva también los que tiene delante). Toca un vagón del tren para marcar desde dónde soltar, y luego un trozo de vía libre para dejarlos.</i>');
   const a=$('#acts');a.innerHTML='';
   [['Dejar la vía como estaba',()=>{if(busy)return;d21().via=null;via21Sel=null;save();via21Pinta();AU.sfx('arrastre')}]].forEach(([t,fn])=>{const b=document.createElement('button');b.className='go';b.textContent=t;b.onclick=fn;a.appendChild(b)})}},

// ===== Dentro del vagón: el libro =====
{svg:SVG.via21,pre:()=>via21Pinta(),dark:.1,tools:['mano'],
 enter:async()=>{nar('Debajo de los sacos de sal, envuelto en hule, un libro de cuentas.');await sleep(1200);
   await docShow(LIBRO21);
   await talk('Aitor','«O.» y «R.». Olaso pone la barca y el Rubio carga. Con fechas y pesetas.');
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
];
