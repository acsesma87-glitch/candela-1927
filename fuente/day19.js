// ---------- Día 19: la Gaviota ----------
const d19=()=>D(19).flags;
// --- la trinca del banco de popa: un cabo liado entre cabillas. Se sacan y se vuelven a clavar donde se quiera;
// la trinca se suelta cuando ningún tramo de cabo pasa por encima de otro (sin cortarlo, para que nadie note que hemos estado aquí) ---
const CABO19E=[[4,5],[3,7],[0,8],[6,10],[0,11],[4,10],[1,3],[1,7],[7,10],[5,10],[9,10],[2,3],[9,11],[8,11],[1,9],[0,1],[0,2],[7,9],[3,6],[1,2],[4,11],[6,7]];
const CABO19P=[[190,320],[350,120],[550,400],[510,280],[190,200],[390,400],[230,280],[390,80],[510,360],[270,400],[550,320],[590,200]];// 12 cabillas, 22 tramos, 75 cruces al empezar (hay solución en la rejilla)
let cabo19Drag=null;
function cabo19Pos(){const f=d19();if(!f.cabo||f.cabo.length!==CABO19P.length)f.cabo=CABO19P.map(p=>p.slice());return f.cabo}
function cabo19Cruza(a,b,c,d){const o=(p,q,r)=>(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0]);return o(a,b,c)*o(a,b,d)<0&&o(c,d,a)*o(c,d,b)<0}
function cabo19Cruces(){const P=cabo19Pos(),m=new Set();let n=0;
  CABO19E.forEach(([a,b],i)=>CABO19E.forEach(([c,d],j)=>{if(j<=i||new Set([a,b,c,d]).size<4)return;if(cabo19Cruza(P[a],P[b],P[c],P[d])){n++;m.add(i);m.add(j)}}));return{n,m}}
function cabo19Pinta(){const P=cabo19Pos(),{m}=cabo19Cruces(),flojo=!!d19().abierto;let h='';
  CABO19E.forEach(([a,b],i)=>{const[x1,y1]=P[a],[x2,y2]=P[b],tenso=m.has(i)&&!flojo,mx=(x1+x2)/2,my=(y1+y2)/2+(tenso?0:10);
    const d=`M${x1} ${y1} Q${mx} ${my} ${x2} ${y2}`;h+=`<path d="${d}" stroke="#2a1e10" stroke-width="11" fill="none" stroke-linecap="round"/><path d="${d}" stroke="${tenso?'#b89a62':'#cdb682'}" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="7 3"/>`});
  P.forEach(([x,y])=>{h+=`<circle cx="${x}" cy="${y+3}" r="15" fill="#000" opacity=".35"/><circle cx="${x}" cy="${y}" r="14" fill="#a8885a" stroke="#3a2614" stroke-width="3"/><circle cx="${x}" cy="${y}" r="6" fill="#7a5a34"/>`});
  allSel('.cabo19',g=>g.innerHTML=h)}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.cabo19||busy||tool!=='mano'||d19().abierto)return;if(!st.contains(e.target)&&e.target!==st)return;
  const[x,y]=rel(e),P=cabo19Pos();let k=-1,dm=30;P.forEach(([px,py],i)=>{const d=Math.hypot(px-x,py-y);if(d<dm){dm=d;k=i}});if(k<0)return;
  cabo19Drag={k,dx:P[k][0]-x,dy:P[k][1]-y};AU.sfx('tic');e.stopPropagation()},true);
document.addEventListener('pointermove',e=>{if(!cabo19Drag)return;const[x,y]=rel(e),P=cabo19Pos();
  P[cabo19Drag.k]=[Math.max(178,Math.min(622,x+cabo19Drag.dx)),Math.max(72,Math.min(428,y+cabo19Drag.dy))];cabo19Pinta()});
['pointerup','pointercancel'].forEach(t=>document.addEventListener(t,()=>{if(!cabo19Drag)return;const cabo19Drag0=cabo19Drag.k;cabo19Drag=null;
  // la cabilla se clava en el agujero libre más cercano
  const P=cabo19Pos(),k=cabo19Drag0,[x,y]=P[k];let best=null;
  for(let hx=190;hx<=610;hx+=40)for(let hy=80;hy<=420;hy+=40){if(P.some((q,i)=>i!==k&&q[0]===hx&&q[1]===hy))continue;const d=Math.hypot(hx-x,hy-y);if(!best||d<best[0])best=[d,hx,hy]}
  P[k]=[best[1],best[2]];save();cabo19Pinta();AU.sfx('clic');
  if(!cabo19Cruces().n)run(abre19)}));
async function abre19(){const f=d19();f.abierto=1;save();cabo19Pinta();AU.sfx('cerradura');
  await bubble('Ningún tramo pisa a otro: el cabo se afloja de golpe y la trinca se suelta sola. La tapa del banco de popa se levanta.',4600);
  goScene(5)}

// Aitor va hasta el borde del pantalán, se arrodilla junto a la Gaviota y rasca el casco con la navaja
function diario19(bajado){allSel('.diarioA19',g=>g.style.display=bajado?'none':'inline');allSel('.diarioB19',g=>g.style.display=bajado?'inline':'none')}
// los dos saltan a la Gaviota: Aitor primero y luego Candela; el costado de la barca los tapa de la borda para abajo
async function salta19(){const salto=async(sel,x0,x1,y1)=>{allSel(sel,g=>{g.style.transition='transform .3s ease-out';g.style.transform=`translate(${(x0+x1)/2}px,-56px)`});AU.sfx('paso',.4);await sleep(300);
    allSel('.cascoF19',g=>g.style.display='inline');allSel(sel,g=>{g.style.transition='transform .3s ease-in';g.style.transform=`translate(${x1}px,${y1}px)`});await sleep(320);AU.sfx('golpe',.4)};
  allSel('.ait19',g=>{g.style.transition='none';g.style.transform='translate(238px,0px)';g.style.display='inline'});allSel('.aitK19',g=>g.style.display='none');
  await salto('.ait19',238,420,-8);await sleep(300);
  allSel('.cand19',g=>{g.style.transition='transform 1.4s ease-in-out';g.style.transform='translate(150px,0px)'});for(let k=0;k<3;k++){AU.sfx('paso',.25);await sleep(470)}
  await salto('.cand19',150,240,-6);await sleep(400)}
async function rasca19(){allSel('.ait19',g=>{g.style.transition='transform 1.8s ease-in-out';g.style.transform='translate(238px,0px)'});
  for(let k=0;k<4;k++){AU.sfx('paso',.3);await sleep(450)}
  allSel('.ait19',g=>g.style.display='none');allSel('.aitK19',g=>g.style.display='inline');await sleep(500);
  AU.sfx('arrastre');allSel('.brazo19',g=>g.animate([{transform:'rotate(0deg)'},{transform:'rotate(-5deg)'},{transform:'rotate(0deg)'}],{duration:320,iterations:5}));await sleep(1100);
  allSel('.rasp19',g=>g.style.display='inline');await sleep(500)}
function levanta19(){allSel('.aitK19',g=>g.style.display='none');allSel('.ait19',g=>{g.style.transition='none';g.style.transform='translate(238px,0px)';g.style.display='inline'})}
DAYS[19]=[
// ===== Periódico =====
{svg:SVG.periodico19,dark:0,tools:['mano','linterna','lupa'],cartel:'LUNES<br>19 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p19ecos',tool:'lupa',x:600,y:420,w:300,h:80,act:async()=>{await bubble('Olaso, de mal humor y sin dormir. Debe dinero… y algo más, me temo.',3600)}},
 ],
 enter:async()=>{nar('Lunes. Ibarra da por cerrado lo de Anselmo: «el farero se quitó la vida».<br><br><i>La Gaviota no es de nadie, según Olaso. Algo será de alguien. En el club náutico lo sabrán.</i>');
   narBtn('Ir al club náutico',async()=>{narPaso('El club náutico es una caseta de madera junto a la grada, con olor a brea y a barniz.');await sleep(4200);goScene(1)})}},

// ===== El club náutico =====
{svg:SVG.club19,pre:()=>diario19(!!d19().fermin),salida:{btn:['Esperar a la noche'],need:['llave19','socios19','cabos19']},dark:.04,tools:['mano','linterna','lupa','laika','eki'],cartel:'ALTAMAR<br>CLUB NÁUTICO',laikaHome:220,ekiHome:420,
 ekiSpots:[
  {who:'Fermín, el conserje',x:690,y:350,act:async()=>{await bubble('Eki se mete debajo de la mesa del conserje. Fermín, sin dejar el periódico, le da una corteza de pan. Se nota que no es la primera vez.',4600);ekiLog('Fermín, el conserje del club','le da cortezas de pan (no es la primera vez).')}},
 ],
 spots:[
  {id:'fermin19',tool:'mano',x:690,y:350,r:60,once:false,act:async()=>{const f=d19();
    if(f.fermin){await talk('Fermín, el conserje','Yo aquí no veo nada, señorita. Abro, cierro y apunto. Lo que pase en el agua, pregúntele a Capitanía.');endTalk();return}
    diario19(true);AU.sfx('papel');
    await talk('Fermín, el conserje','(Baja el periódico.) Buenos días. Si vienen por las regatas, la inscripción cierra el viernes.');
    await talk('Candela','Venimos por la Gaviota. ¿De quién es?');
    await talk('Fermín, el conserje','De nadie y de todos: es del club. La usan los socios que la piden. Bueno… los que la piden a quien tiene la llave.');
    await talk('Candela','¿Y quién tiene la llave?');
    await talk('Fermín, el conserje','(Señala el tablero.) Capitanía. Don Ernesto Olaso, el capitán del puerto, se la llevó hace un año, «por si hay que moverla en un temporal». Desde entonces, si quiere la Gaviota, se la pide a él.');
    await talk('Fermín, el conserje','Y el sábado vino él mismo a mandarla sacar del agua. Que la pintaran. Con una prisa…');endTalk();
    f.fermin=1;save();
    persona('Olaso','Guarda la llave de la Gaviota (la barca del club) en Capitanía desde hace un año. El 1 de diciembre, el día después del crimen, mandó pintarla entera de blanco.');
    await pista('llave19','La llave de la Gaviota','La Gaviota no es de ningún particular: es del club náutico y la usan los socios. Pero la llave la tiene Olaso en Capitanía desde hace un año. Y el 1 de diciembre, el día después del crimen, mandó pintarla entera de blanco.')}},
  {id:'llaves19',tool:'lupa',x:155,y:175,w:170,h:130,act:async()=>{await bubble('El tablero de llaves del club. Todas en su gancho… menos la de la Gaviota. En su sitio, una etiqueta: «EN CAPITANÍA».',4600)}},
  {id:'registro19p',tool:'mano',x:460,y:300,r:44,once:false,act:async()=>{goScene(2)}},
 ],
 enter:async()=>{const f=d19();nar('La caseta del club: trofeos, una foto de regata y un tablero de llaves. Detrás de su mesa, el conserje lee el periódico. Por la ventana se ve el muelle chico.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Esperar a la noche';
   b.onclick=()=>run(async()=>{if(!(hasP('llave19')&&hasP('socios19')&&hasP('cabos19'))){await bubble('(Todavía no. Quiero saber de quién es esa barca… y qué dicen las cuentas del club.)',3800);return}
     narPaso('Esperamos a que se haga de noche y a que el conserje cierre. Luego bajamos al muelle chico, donde amarra la Gaviota.');await sleep(4600);goScene(3)});a.appendChild(b)}},

// ===== El registro del club (basta con abrirlo) =====
{svg:SVG.registro19,dark:0,tools:['mano'],
 enter:async()=>{nar('El registro del club: a la izquierda, los socios y sus cuotas; a la derecha, los gastos.');
   if(!hasP('socios19')){await sleep(700);await bubble('Los socios del club: Olaso, Don Julián (con su cruz), Íñigo, el doctor Salazar, Iriondo el de las cuadras, Ugalde el impresor, Zurutuza el de las pinturas, el notario Echániz, Patxi Goñi (sin cuota este año) y un tal Amézaga.',7000);
    await pista('socios19','Los socios del club','Pueden usar la Gaviota los socios del club: Olaso, Don Julián, Íñigo Arrieta, el doctor Salazar, Iriondo, Ugalde, Zurutuza, el notario Echániz, Patxi Goñi y Amézaga. Pero tienen que pedirle la llave a Olaso.')}
   if(!hasP('cabos19')){await bubble('Los gastos del club. Cabos alquitranados con hilo rojo para la Gaviota… el 14 de abril. Desde entonces, ningún cabo más. Y el 1 de diciembre, el día después de la muerte de Julián: «pintura blanca, Gaviota, una mano entera, orden del Cap. Olaso».',7000);
    await talk('Candela','(Baja la voz.) Olaso nos dijo que el club había cambiado los cabos de los socios «el sábado». Aquí no consta ningún cabo desde abril.');
    await talk('Aitor','Mintió. Y el día después del crimen manda pintar la barca entera. (Se rasca la barba.) Una barca no se pinta en diciembre, Candela. Se pinta en primavera.');endTalk();
    await pista('cabos19','Olaso mintió','Según las cuentas del club, no se ha comprado ningún cabo desde abril: Olaso mintió con lo de que «el club cambió los cabos el sábado». Y el 1 de diciembre, el día después del crimen, mandó pintar la Gaviota entera de blanco.')}
   narBtn('Dejar el registro',()=>goScene(1))}},

// ===== El muelle chico, de noche =====
{svg:SVG.muelle19,pre:()=>{if(d19().rasp){allSel('.rasp19',g=>g.style.display='inline');levanta19()}},dark:0,tools:['mano','linterna','lupa','laika','eki'],cartel:'ALTAMAR<br>EL MUELLE CHICO, DE NOCHE',laikaHome:30,ekiHome:100,
 laika:()=>({x:300,act:async()=>{await bubble('Laika olfatea el cabo de la Gaviota y estornuda: alquitrán nuevo.',3600)}}),
 spots:[
  {id:'farolG19',tool:'lupa',x:520,y:214,w:40,h:30,act:async()=>{await bubble('En lo alto del mástil, el gancho del farol. Vacío, como el día de los estibadores.',3800)}},
  {id:'casco19',tool:'mano',x:380,y:378,r:45,once:false,act:async()=>{const f=d19();
    if(f.rasp){await bubble('Debajo del blanco, verde. La Gaviota era blanca y verde.',3000);return}
    await talk('Aitor','Espera. Déjame comprobar una cosa.');endTalk();
    await rasca19();f.rasp=1;save();
    await talk('Aitor','(De rodillas en el borde del pantalán, rasca el casco con la navaja. Saltan escamas de pintura blanca… y debajo asoma el verde.) Mira. Pintura de un día encima de otra de años.');
    await talk('Candela','Blanca y verde. Como la vio Anselmo la noche del 30. Como la raya de las rocas. La pintaron de blanco al día siguiente.');
    await talk('Aitor','Y por eso el día 2, en el muelle, te pareció tan bonita. Recién pintada… y ya sin su farol.');endTalk();levanta19();
    await pista('casco19','La Gaviota era verde','Bajo la pintura blanca, la Gaviota es verde: era blanca y verde, como la barca que vio Anselmo la noche del 30 y como la raya de las rocas. La pintaron de blanco el 1 de diciembre, el día después.')}},
  {id:'subir19',tool:'mano',x:590,y:360,r:55,once:false,act:async()=>{if(!hasP('casco19')){await bubble('(Antes de subir, quiero ver bien esa barca por fuera.)',3200);return}
    await salta19();
    if(d19().abierto){goScene(5);return}
    if(!d19().subio){d19().subio=1;save();await talk('Aitor','Mira: la tapa del banco de popa está trincada con un cabo liado entre las cabillas. Si lo cortamos, quien lo ató sabrá que alguien ha estado aquí.');endTalk()}goScene(4)}},
 ],
 enter:async()=>{nar('El muelle chico, de noche. La Gaviota, en su amarre, blanquísima a la luz de la luna. En el mástil, el gancho vacío del farol.')}},

// ===== La trinca del banco de popa (puzle) =====
{svg:SVG.cabo19,pre:()=>cabo19Pinta(),dark:0,tools:['mano'],
 enter:async()=>{cabo19Pinta();
   nar('La tapa del banco de popa está trincada con un cabo, liado a propósito entre las cabillas del cabillero. Las cabillas se pueden sacar y clavar en otro agujero.<br><br><i>Arrastra las cabillas. Hay que soltar la trinca sin cortar el cabo.</i>');
   const a=$('#acts');a.innerHTML='';
   [['Dejar las cabillas como estaban',()=>{d19().cabo=null;save();cabo19Pinta();AU.sfx('arrastre')}],['Bajar de la barca',()=>goScene(3)]].forEach(([t,fn])=>{const b=document.createElement('button');b.className='go';b.textContent=t;b.onclick=fn;a.appendChild(b)})}},

// ===== El escondite =====
{svg:SVG.escondite19,salida:{btn:['Dejarlo todo como estaba'],need:['hoja19','farol19','chaqueton19']},dark:0,tools:['mano','lupa'],
 spots:[
  {id:'tabaco19',tool:'lupa',x:225,y:330,w:240,h:50,act:async()=>{await bubble('Paquetes de picadura sin precinto de la Tabacalera. Tabaco de contrabando, como el de las latas de Julián.',4200)}},
  {id:'hoja19',tool:'lupa',x:210,y:172,w:150,h:110,act:async()=>{await bubble('Una hoja con fechas y puertos: Bayona, Biarritz… y «30-XI · entrega de M.». Las mismas entregas del libro de envíos de la conservera.',5200);
    await pista('hoja19','El escondite de la Gaviota','Bajo el suelo de la Gaviota hay un escondite con tabaco de contrabando y una hoja de entregas: «12-XI Bayona · 26-XI Biarritz · 30-XI entrega de M.». La Gaviota es la barca del contrabando de Julián.')}},
  {id:'farol19',tool:'lupa',x:400,y:195,w:60,h:80,act:async()=>{await bubble('Un farol de barca con el cristal verde. El que falta en el gancho del mástil. «La barca del farol verde», escribió Anselmo.',5200);
    await pista('farol19','El farol verde','En el escondite de la Gaviota está su farol, de cristal verde, quitado del mástil. Es la barca del farol verde que vio Anselmo la noche del 30.')}},
  {id:'chaqueton19',tool:'lupa',x:600,y:290,w:220,h:240,act:async()=>{await bubble('Un chaquetón de marino, azul oscuro, con botones dorados de ancla, los de Capitanía. Y una gorra de marino. Como el hombre que vio Lola.',5200);
    await talk('Aitor','Botones de ancla… Eso lo lleva Olaso todos los días.');endTalk();
    await pista('chaqueton19','El chaquetón y la gorra','En el escondite de la Gaviota hay un chaquetón de marino con botones de ancla de Capitanía, como el de Olaso, y una gorra de marino: lo que llevaba el hombre que vio Lola la noche del 30.')}},
 ],
 enter:async()=>{nar('Bajo el banco de popa, un escondite forrado de tela encerada.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Dejarlo todo como estaba';
   b.onclick=()=>run(async()=>{if(!(hasP('hoja19')&&hasP('farol19')&&hasP('chaqueton19'))){await bubble('(Antes, quiero ver bien todo lo que hay aquí.)',3000);return}
     await talk('Candela','¿Nos lo llevamos a Ibarra?');
     await talk('Aitor','Si nos lo llevamos, quien lo guardó aquí sabrá que lo sabemos. Lo dejamos todo como estaba. (Vuelve a liar el cabo entre las cabillas, vuelta por vuelta, como lo encontramos.)');endTalk();
     narPaso('Bajamos de la barca sin hacer ruido. El conserje sigue con su periódico.');await sleep(4200);goScene(6)});a.appendChild(b)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón. Aitor repasa la libreta a la luz del quinqué.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===19).length}.<br>La Gaviota es la barca del farol verde, la del contrabando. Era blanca y verde, y Olaso la mandó pintar de blanco el día después del crimen. La llave la tiene él. Mintió con los cabos. Y en el escondite, un chaquetón con botones de Capitanía.`);
   await sleep(5000);narAdd('Todo apunta al capitán del puerto.<br><br>Fuera, el viento ha cambiado. Huele a humo… será alguna chimenea.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 19 resuelto. Todo apunta a Olaso.')})}},
];
FACES['Fermín, el conserje']=FACE_FERMIN;
