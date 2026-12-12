// ---------- Día 19: la Gaviota ----------
const d19=()=>D(19).flags;
// --- el suelo de la Gaviota: tablas que solo se deslizan a lo largo; la de la argolla tiene que entrar en el cajón de popa ---
const TAB19=[[0,2,2,1],[3,1,2,0],[2,2,2,0],[0,0,2,1],[2,0,2,0],[4,1,2,1],[5,3,2,0],[3,3,2,0],[1,4,2,1],[4,3,2,0],[0,3,2,0]];
const T19={W:6,H:5,X:190,Y:70,C:70};
let tab19Drag=null;
function tab19Pos(){const f=d19();if(!f.tab||f.tab.length!==TAB19.length)f.tab=TAB19.map(([x,y])=>[x,y]);return f.tab}
function tab19Pinta(extra){const p=tab19Pos();TAB19.forEach(([,,l,h],i)=>{let[x,y]=p[i];if(extra&&extra.i===i){if(h)x+=extra.d;else y+=extra.d}
  allSel(`.tb19[data-i="${i}"]`,g=>g.style.transform=`translate(${T19.X+x*T19.C}px,${T19.Y+y*T19.C}px)`)})}
function tab19Celdas(i,x,y){const[,,l,h]=TAB19[i];return Array.from({length:l},(_,k)=>h?[x+k,y]:[x,y+k])}
function tab19Libre(i){// cuánto puede moverse la tabla i hacia atrás (min) y hacia delante (max)
  const p=tab19Pos(),occ=new Set();p.forEach(([x,y],j)=>{if(j!==i)tab19Celdas(j,x,y).forEach(([a,b])=>occ.add(a+','+b))});
  const[x,y]=p[i],[,,l,h]=TAB19[i];const libre=(a,b)=>a>=0&&b>=0&&a<T19.W&&b<T19.H&&!occ.has(a+','+b);
  let mn=0,mx=0;while(tab19Celdas(i,h?x+mn-1:x,h?y:y+mn-1).every(([a,b])=>libre(a,b)))mn--;while(tab19Celdas(i,h?x+mx+1:x,h?y:y+mx+1).every(([a,b])=>libre(a,b)))mx++;
  if(i===0&&x+mx===T19.W-l)mx+=.6;// la de la argolla puede meterse en el cajón de popa
  return[mn,mx]}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.tablas19||busy||tool!=='mano'||d19().abierto)return;if(!st.contains(e.target)&&e.target!==st)return;
  const[px,py]=rel(e),cx=Math.floor((px-T19.X)/T19.C),cy=Math.floor((py-T19.Y)/T19.C),p=tab19Pos();
  const i=p.findIndex(([x,y],j)=>tab19Celdas(j,x,y).some(([a,b])=>a===cx&&b===cy));if(i<0)return;
  tab19Drag={i,px,py,lim:tab19Libre(i),d:0};e.stopPropagation()},true);
document.addEventListener('pointermove',e=>{if(!tab19Drag)return;const[px,py]=rel(e),h=TAB19[tab19Drag.i][3];
  const d=((h?px-tab19Drag.px:py-tab19Drag.py)/T19.C);tab19Drag.d=Math.max(tab19Drag.lim[0],Math.min(tab19Drag.lim[1],d));tab19Pinta(tab19Drag)});
['pointerup','pointercancel'].forEach(t=>document.addEventListener(t,()=>{if(!tab19Drag)return;const g=tab19Drag;tab19Drag=null;
  const p=tab19Pos(),h=TAB19[g.i][3],[,,l]=TAB19[g.i];
  const tope=Math.floor(g.lim[1]);if(g.i===0&&g.lim[1]%1&&g.d>tope+.3){p[0][0]=T19.W-l;save();tab19Pinta({i:0,d:.6});run(abre19);return}
  const n=Math.round(g.d);if(n){if(h)p[g.i][0]+=n;else p[g.i][1]+=n;d19().mov=(d19().mov||0)+1;save();AU.sfx('arrastre')}tab19Pinta()}));
async function abre19(){const f=d19();f.abierto=1;save();AU.sfx('clic');
  await bubble('La tabla de la argolla entra hasta el fondo del cajón de popa… y algo hace «clac». Debajo del banco de popa se abre una trampilla.',4600);
  goScene(5)}

DAYS[19]=[
// ===== Periódico =====
{svg:SVG.periodico19,dark:0,tools:['mano','linterna','lupa'],cartel:'LUNES<br>19 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p19barcas',tool:'lupa',x:243,y:250,w:280,h:110,act:async()=>{await bubble('Varadas «por orden de Capitanía». La Gaviota también, seguro. Y con prisa.',4000)}},
  {id:'p19ecos',tool:'lupa',x:600,y:420,w:300,h:80,act:async()=>{await bubble('Olaso, muy temprano en el club, dando órdenes. Qué casualidad.',3600)}},
 ],
 enter:async()=>{nar('Lunes. Ibarra da por cerrado lo de Anselmo: «el farero se quitó la vida». Y el periódico dice que han sacado del agua las barcas del club.<br><br><i>La Gaviota no es de nadie, según Olaso. Algo será de alguien.</i>');
   narBtn('Ir al club náutico',async()=>{narPaso('El club náutico es una caseta de madera junto a la grada, con olor a brea y a barniz.');await sleep(4200);goScene(1)})}},

// ===== El club náutico =====
{svg:SVG.club19,salida:{btn:['Salir a la grada'],need:['llave19','socios19','cabos19']},dark:.04,tools:['mano','linterna','lupa','laika','eki'],cartel:'ALTAMAR<br>CLUB NÁUTICO',laikaHome:220,ekiHome:420,
 ekiSpots:[
  {who:'Fermín, el conserje',x:690,y:350,act:async()=>{await bubble('Eki se mete debajo de la mesa del conserje. Fermín, sin dejar el periódico, le da una corteza de pan. Se nota que no es la primera vez.',4600);ekiLog('Fermín, el conserje del club','le da cortezas de pan (no es la primera vez).')}},
 ],
 spots:[
  {id:'fermin19',tool:'mano',x:690,y:350,r:60,once:false,act:async()=>{const f=d19();
    if(f.fermin){await talk('Fermín, el conserje','Yo aquí no veo nada, señorita. Abro, cierro y apunto. Lo que pase en el agua, pregúntele a Capitanía.');endTalk();return}
    await talk('Fermín, el conserje','(Baja el periódico.) Buenos días. Si vienen por las regatas, la inscripción cierra el viernes.');
    await talk('Candela','Venimos por la Gaviota. ¿De quién es?');
    await talk('Fermín, el conserje','De nadie y de todos: es del club. La usan los socios que la piden. Bueno… los que la piden a quien tiene la llave.');
    await talk('Candela','¿Y quién tiene la llave?');
    await talk('Fermín, el conserje','(Señala el tablero.) Capitanía. Don Ernesto se la llevó hace un año, «por si hay que moverla en un temporal». Desde entonces, si quiere la Gaviota, se la pide a él.');
    await talk('Fermín, el conserje','Y el sábado vino él mismo a mandarla sacar del agua. Que le pintaran el fondo. Con una prisa…');endTalk();
    f.fermin=1;save();
    persona('Olaso','Guarda la llave de la Gaviota (la barca del club) en Capitanía desde hace un año. El sábado mandó sacarla del agua y pintarle el fondo, con prisa.');
    await pista('llave19','La llave de la Gaviota','La Gaviota no es de ningún particular: es del club náutico y la usan los socios. Pero la llave la tiene Olaso en Capitanía desde hace un año. El sábado mandó sacarla del agua y pintarle el fondo.')}},
  {id:'llaves19',tool:'lupa',x:155,y:175,w:170,h:130,act:async()=>{await bubble('El tablero de llaves del club. Todas en su gancho… menos la de la Gaviota. En su sitio, una etiqueta: «EN CAPITANÍA».',4600)}},
  {id:'registro19p',tool:'mano',x:460,y:300,r:44,once:false,act:async()=>{goScene(2)}},
 ],
 enter:async()=>{const f=d19();nar('La caseta del club: trofeos, una foto de regata y un tablero de llaves. Detrás de su mesa, el conserje lee el periódico. Por la ventana se ve la grada, con una barca blanca subida a la cuna.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Salir a la grada';
   b.onclick=()=>run(async()=>{if(!(hasP('llave19')&&hasP('socios19')&&hasP('cabos19'))){await bubble('(Todavía no. Quiero saber de quién es esa barca… y qué dicen las cuentas del club.)',3800);return}
     narPaso('Fuera huele a pintura fresca. La Gaviota está subida a la cuna, con la quilla al aire.');await sleep(4200);goScene(3)});a.appendChild(b)}},

// ===== El registro del club =====
{svg:SVG.registro19,dark:0,tools:['mano','lupa'],
 spots:[
  {id:'socios19',tool:'lupa',x:232,y:250,w:320,h:320,act:async()=>{await bubble('Los socios del club: Olaso, Don Julián (con su cruz), Íñigo, el doctor Salazar, Iriondo el de las cuadras, Ugalde el impresor, Zurutuza el de las pinturas, el notario Echániz, Patxi Goñi (sin cuota este año) y un tal Amézaga.',7000);
    await pista('socios19','Los socios del club','Pueden usar la Gaviota los socios del club: Olaso, Don Julián, Íñigo Arrieta, el doctor Salazar, Iriondo, Ugalde, Zurutuza, el notario Echániz, Patxi Goñi y Amézaga. Pero tienen que pedirle la llave a Olaso.')}},
  {id:'cabos19',tool:'lupa',x:568,y:190,w:300,h:220,act:async()=>{await bubble('Los gastos del club. Cabos alquitranados con hilo rojo para la Gaviota… el 14 de abril. Desde entonces, ningún cabo más. Y el 17 de diciembre: «pintura de fondo, verde; varar la Gaviota, orden del Cap. Olaso».',7000);
    await talk('Candela','(Baja la voz.) Olaso nos dijo que el club había cambiado los cabos de los socios «el sábado». Aquí no consta ningún cabo desde abril.');
    await talk('Aitor','Mintió. Y el mismo sábado manda pintar la barca.');endTalk();
    await pista('cabos19','Olaso mintió','Según las cuentas del club, no se ha comprado ningún cabo desde abril: Olaso mintió con lo de que «el club cambió los cabos el sábado». Y el 17 de diciembre mandó varar la Gaviota y pintarle el fondo de verde.')}},
 ],
 enter:async()=>{nar('El registro del club: a la izquierda, los socios y sus cuotas; a la derecha, los gastos.');narBtn('Dejar el registro',()=>goScene(1))}},

// ===== La grada: la Gaviota en seco =====
{svg:SVG.varadero19,dark:0,tools:['mano','linterna','lupa','laika','eki'],cartel:'ALTAMAR<br>LA GRADA DEL CLUB',laikaHome:300,ekiHome:720,
 laika:()=>({x:600,act:async()=>{await bubble('Laika olfatea el bote de pintura y estornuda. Pintura fresca: de esta mañana, como mucho.',4000)}}),
 spots:[
  {id:'casco19',tool:'lupa',x:415,y:350,w:300,h:50,act:async()=>{await bubble('Por encima, la Gaviota es blanca. Por debajo de la línea del agua… verde. En el agua no se ve. En seco, es blanca y verde: como la raya de pintura de las rocas del faro.',6000);
    await pista('casco19','El casco de la Gaviota','La Gaviota es blanca por encima y verde por debajo de la línea de flotación: en el agua parece blanca, pero es blanca y verde, como la raya de pintura de las rocas del faro.')}},
  {id:'roce19',tool:'lupa',x:545,y:320,w:60,h:40,act:async()=>{await bubble('En la proa, una rozadura larga, de roca… a medio tapar con un brochazo de pintura verde todavía fresca.',4600);
    await pista('roce19','La rozadura de la proa','La proa de la Gaviota tiene una rozadura de roca, y alguien ha empezado a taparla con pintura verde fresca. Pintar el fondo «con prisa» era para esto.')}},
  {id:'subir19',tool:'mano',x:415,y:300,r:60,once:false,act:async()=>{if(!(hasP('casco19')&&hasP('roce19'))){await bubble('(Antes de subir, quiero ver bien el casco por fuera.)',3200);return}
    if(d19().abierto){goScene(5);return}
    if(!d19().subio){d19().subio=1;save();await talk('Aitor','(Le da la mano para subir.) Rápido, que no nos vea el conserje.');endTalk()}goScene(4)}},
 ],
 enter:async()=>{nar('La Gaviota, en seco sobre la cuna. Al lado, un bote de pintura y una brocha. En el mástil, el gancho vacío donde iba el farol.')}},

// ===== El suelo de la Gaviota (puzle) =====
{svg:SVG.tablas19,pre:()=>tab19Pinta(),dark:0,tools:['mano'],
 enter:async()=>{tab19Pinta();
   nar('El suelo de la Gaviota, visto desde arriba: tablas sueltas que solo se deslizan a lo largo. Una lleva una argolla de latón. Al fondo, bajo el banco de popa, un cajón con un hueco justo de su ancho.<br><br><i>Arrastra las tablas con el dedo.</i>');
   const a=$('#acts');a.innerHTML='';
   [['Volver a colocarlas',()=>{d19().tab=null;save();tab19Pinta();AU.sfx('arrastre')}],['Bajar de la barca',()=>goScene(3)]].forEach(([t,fn])=>{const b=document.createElement('button');b.className='go';b.textContent=t;b.onclick=fn;a.appendChild(b)})}},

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
     await talk('Aitor','Si nos lo llevamos, quien lo guardó aquí sabrá que lo sabemos. Lo dejamos todo como estaba. (Coloca las tablas una a una.)');endTalk();
     narPaso('Bajamos de la barca sin hacer ruido. El conserje sigue con su periódico.');await sleep(4200);goScene(6)});a.appendChild(b)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón. Aitor repasa la libreta a la luz del quinqué.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===19).length}.<br>La Gaviota es la barca del farol verde, la del contrabando. La llave la tiene Olaso. Olaso mintió con los cabos y mandó pintar la rozadura de la proa. Y en el escondite, un chaquetón con botones de Capitanía.`);
   await sleep(5000);narAdd('Todo apunta al capitán del puerto.<br><br>Fuera, el viento ha cambiado. Huele a humo… será alguna chimenea.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 19 resuelto. Todo apunta a Olaso.')})}},
];
FACES['Fermín, el conserje']=FACE_FERMIN;
