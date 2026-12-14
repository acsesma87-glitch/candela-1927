// ---------- Día 20: fuego en casa de los Goñi ----------
const d20=()=>D(20).flags;

// --- el puzle de la polea (como el de Los Justicieros): dos plataformas colgadas de una cuerda que pasa por dos poleas.
// En cuanto la plataforma de arriba pesa más que la de abajo, baja sola por su peso (y la otra sube). Si pesa demasiado más, se estrella:
// Aitor frena la cuerda y lo último que se ha metido vuelve a su sitio. No se dice ningún peso: hay que probar.
// Arriba, en la ventana: el padre, la madre, el crío y el perro. Hay que bajarlos a todos.
const P20={kg:{padre:110,madre:55,nino:30,perro:15},x:{padre:76,madre:150,nino:222,perro:290},cx:{L:403,R:543},yT:212,yB:455,max:15,cabe:3,todos:['padre','madre','nino','perro']};
let pol20Anim=null;
function pol20(){const f=d20();if(!f.pol||!f.pol.p.padre)f.pol={p:{padre:'T',madre:'T',nino:'T',perro:'T'},top:'L'};return f.pol}
function pol20Peso(donde){const s=pol20();return Object.keys(s.p).filter(k=>s.p[k]===donde).reduce((a,k)=>a+P20.kg[k],0)}
function pol20Y(t){const e=t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;return[P20.yT+(P20.yB-P20.yT)*e,P20.yB-(P20.yB-P20.yT)*e]}
// en la plataforma: el que más pesa, detrás; el otro, delante y un poco a la derecha
function pol20En(c,donde,y){const s=pol20(),dentro=Object.keys(s.p).filter(k=>s.p[k]===donde).sort((a,b)=>P20.kg[b]-P20.kg[a]),x=P20.cx[c];
  const n=dentro.length;return dentro.map((k,i)=>[k,n===1?x:x-(n-1)*13+i*26,y-6+i*4])}
function pol20Pinta(t=0,choque=0,muertos=null){const s=pol20(),[yA,yB0]=pol20Y(t);let yTop=yA,yBot=yB0;
  if(choque){yTop=P20.yT+choque*70;yBot=P20.yB-choque*70}
  const cTop=s.top,cBot=s.top==='L'?'R':'L',Y={[cTop]:yTop,[cBot]:yBot};let h='';
  const item=(k,x,y)=>{h+=`<use href="#p20${k}" x="${x}" y="${y}"/>`};
  Object.keys(s.p).forEach(k=>{if(s.p[k]==='T')item(k,P20.x[k],P20.yT-2);else if(s.p[k]==='B')item(k,P20.x[k],P20.yB-6)});
  ['L','R'].forEach(c=>{const y=Y[c],x=P20.cx[c],ry=y-168,cuerda='stroke="#a8946a" stroke-width="2.2" fill="none"';
    h+=`<path d="M${x} 44 V${ry}" ${cuerda}/><circle cx="${x}" cy="${ry+4}" r="5" fill="none" stroke="#6a5a44" stroke-width="2.4"/>`;
    h+=`<path d="M${x-48} ${y-6} L${x} ${ry+8} L${x+48} ${y-6}" ${cuerda}/>`;// cuerdas de las esquinas de atrás
    h+=`<path d="M${x-52} ${y-8} H${x+50} L${x+58} ${y+4} H${x-44}Z" fill="#9a7a4a"/><path d="M${x-44} ${y+4} H${x+58} V${y+12} H${x-44}Z" fill="#5a4426"/>`+[-30,-6,18,42].map(d=>`<path d="M${x+d} ${y-8} l4 12" stroke="#6a5030" stroke-width="1.4"/>`).join('');
    pol20En(c,c===cTop?'cT':'cB',y).forEach(([k,px,py])=>item(k,px,py));
    h+=`<path d="M${x-42} ${y+2} L${x} ${ry+8} L${x+56} ${y+2}" ${cuerda} opacity=".8"/>`});// cuerdas de las esquinas de delante
  if(muertos)muertos.forEach(([k,x,y])=>{h+=`<use href="#p20X${k}" x="${x}" y="${y}"/>`});
  allSel('.polea20',g=>g.innerHTML=h)}
// ¿se mueve? se mira cada vez que se mete o se saca algo de una plataforma
async function pol20Mira(k,antes){const s=pol20(),wd=pol20Peso('cT'),wu=pol20Peso('cB');if(wd<=wu)return;
  if(wd-wu>P20.max){// se estrella: la plataforma cae de golpe, quedan tirados un momento y vuelta a empezar
    pol20Anim=1;AU.sfx('arrastre');const t0=performance.now(),dentro=Object.keys(s.p).filter(q=>s.p[q]==='cT');
    await new Promise(r=>{const f=n=>{const t=Math.min(1,(n-t0)/420);pol20Pinta(t*t*.999);if(t<1)requestAnimationFrame(f);else r()};requestAnimationFrame(f)});
    AU.sfx('golpe');AU.sfx('cristales');
    dentro.forEach(q=>s.p[q]='X');
    const cx=P20.cx[s.top],muertos=dentro.sort((a,b)=>P20.kg[b]-P20.kg[a]).map((q,i)=>[q,cx-30+i*44,P20.yB+4]);
    pol20Pinta(.999,0,muertos);st.classList.add('shake');setTimeout(()=>st.classList.remove('shake'),500);
    await sleep(1400);d20().pol=null;save();pol20Anim=null;pol20Pinta();AU.sfx('arrastre');
    await bubble('(Así no: pesaba demasiado más que la otra. Otra vez, desde el principio.)',3000);return}
  pol20Anim=1;AU.sfx('arrastre');const t0=performance.now(),dur=2000;
  await new Promise(r=>{const f=n=>{const t=Math.min(1,(n-t0)/dur);pol20Pinta(t);if(t<1)requestAnimationFrame(f);else r()};requestAnimationFrame(f)});
  Object.keys(s.p).forEach(q=>{if(s.p[q]==='cT')s.p[q]='B';else if(s.p[q]==='cB')s.p[q]='T'});s.top=s.top==='L'?'R':'L';
  save();pol20Pinta();AU.sfx('golpe',.4);
  if(P20.todos.every(q=>s.p[q]==='B')){pol20Anim=null;await baja20();return}
  if(s.top==='R'){await sleep(500);AU.sfx('arrastre');const t1=performance.now();// Aitor tira de la cuerda: la de la izquierda vuelve arriba, junto al balcón
    await new Promise(r=>{const f=n=>{const t=Math.min(1,(n-t1)/1300);pol20Pinta(t);if(t<1)requestAnimationFrame(f);else r()};requestAnimationFrame(f)});
    s.top='L';save();pol20Pinta()}
  pol20Anim=null}
async function pol20Toca(x,y){const s=pol20();if(pol20Anim)return;
  let best=null;const mira=(k,px,py)=>{const d=Math.hypot(px-x,(py-(k==='perro'?20:60))-y);if(d<(k==='perro'?36:58)&&(!best||d<best[0]))best=[d,k]};
  const cTop=s.top,cBot=cTop==='L'?'R':'L';
  Object.keys(s.p).forEach(k=>{const w=s.p[k];if(w==='T')mira(k,P20.x[k],P20.yT);else if(w==='B')mira(k,P20.x[k],P20.yB)});
  pol20En(cTop,'cT',P20.yT).concat(pol20En(cBot,'cB',P20.yB)).forEach(([k,px,py])=>mira(k,px,py));
  if(!best)return;const k=best[1],w=s.p[k];
  if(w==='T'||w==='B'){const c=w==='T'?'cT':'cB';if(Object.values(s.p).filter(v=>v===c).length>=P20.cabe){bubble('(En la plataforma no cabe nadie más.)',2200);return}s.p[k]=c}
  else s.p[k]=w==='cT'?'T':'B';
  AU.sfx('tic');save();pol20Pinta();await pol20Mira(k,w)}
async function baja20(){const f=d20();if(f.rescate)return;f.rescate=1;save();
  await bubble('Están todos en la calle, hasta el perro. Los vecinos los envuelven en mantas. Un momento después, el suelo de la habitación de arriba se hunde con un estruendo.',5200);
  await talk('Josefa Goñi','(Abraza al crío, temblando.) Gracias… gracias. Si no llegan ustedes…');endTalk();
  narPaso('Los vecinos siguen con los cubos hasta que amanece. Al final, el fuego se apaga solo: ya no le queda nada que quemar.');await sleep(4600);goScene(3)}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.polea20||busy||tool!=='mano'||d20().rescate)return;if(!st.contains(e.target)&&e.target!==st)return;
  const[x,y]=rel(e);if(x>640)return;run(()=>pol20Toca(x,y))},true);

// --- ¿qué será «Z. 29»? ---
const Z20=['El número de una mesa del Casino: la mesa Z, la 29.','Zubeldia, el de El Monte. El 29 de noviembre Julián le dejó un sobre.','Una casilla de la ruleta: el 29, en la columna Z.','Un cuarto del Hotel Zurriola: la habitación 29.'];
const Z20mal=['¿Mesa Z? En el Casino las mesas van con número, de la 1 a la 12. No hay ninguna Z.','','La ruleta no tiene columna Z, Candela: rojo, negro y treinta y seis números.','¿Hotel Zurriola? En Altamar no hay más hotel que la fonda de Doña Puri.'];
async function pensar20(){const k=await choose('Candela','«Z. 29»… ¿Qué querrá decir?',Z20);
  if(k!==1){await talk('Aitor',Z20mal[k]);await talk('Candela','(No. Lo pienso otra vez.)');endTalk();
    if(!document.querySelector('#acts .go'))narBtn('Pensar en «Z. 29»',()=>run(pensar20));return}
  await talk('Candela','Zubeldia. En su libro, el que leí con el espejito: «29-XI · depósito · D. J. Arrieta · sobre lacrado · no entregar sino a quien él diga».');
  await talk('Aitor','(Se incorpora en la cama.) …Y la ficha la tenías tú desde el primer día.');endTalk();
  await pista('muesca20','La muesca de la ficha','La ficha del Casino que Julián apretaba en la mano tiene una muesca en el canto y, rayado, «Z. 29». Z. de Zubeldia: el 29 de noviembre Julián le dejó en depósito un sobre lacrado, «no entregar sino a quien él diga».');
  narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 20 resuelto. Alguien quiere callar a los testigos.')})}
DAYS[20]=[
// ===== De madrugada, en casa =====
{svg:SVG.casa20,dark:.3,tools:[],laikaHome:300,ekiHome:380,cartel:'MARTES<br>20 DE DICIEMBRE DE 1927<br><small>DE MADRUGADA</small>',
 enter:async()=>{nar('Laika ladra como loca. A lo lejos, las campanas tocan a fuego.');
   AU.sfx('guau');AU.sfx('campanas');await sleep(1600);AU.sfx('guau');await sleep(1700);AU.sfx('campanas');await sleep(1700);
   await talk('Aitor','(Vuelve de la ventana, poniéndose el chaquetón.) Me he asomado: se está quemando una casa en el puerto. ¡Tengo que ir corriendo!');
   await talk('Candela','(Ya está cogiendo el abrigo.) Voy contigo. Cuatro manos ayudan más que dos.');endTalk();
   narPaso('Bajamos corriendo hacia el puerto. Las campanas siguen tocando a fuego.');await sleep(3600);goScene(1)}},

// ===== La casa ardiendo =====
{svg:SVG.fuego20,pre:()=>{if(d20().puerta){allSel('.remo20',g=>g.style.display='none');allSel('.remoS20,.puertaA20',g=>g.style.display='inline')}},dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>LA CALLE DEL PUERTO',
 spots:[
  {id:'ventana20f',tool:'lupa',x:342,y:216,w:90,h:100,act:async()=>{await bubble('En la ventana de arriba: Patxi Goñi, Josefa y el crío, Joxe. El perro ladra entre sus piernas. Gritan, pero el fuego no deja oír.',4600)}},
  {id:'vecinos20',tool:'mano',x:670,y:400,r:50,act:async()=>{await talk('Un vecino','(Pasando un cubo.) ¡No llega el agua! ¡La escalera está ardiendo por dentro!');endTalk()}},
  {id:'puerta20',tool:'mano',x:241,y:390,r:46,once:false,act:async()=>{const f=d20();
    if(f.puerta){await bubble('Por la puerta sale una bocanada de fuego. La escalera arde. Por aquí no se sube.',3400);return}
    f.puerta=1;save();
    await talk('Aitor','(Corre a la puerta. Hay un remo metido en las argollas, atrancándola.) ¡La han atrancado por fuera!');
    AU.sfx('arrastre');allSel('.remo20',g=>g.style.display='none');allSel('.remoS20',g=>g.style.display='inline');await sleep(500);
    AU.sfx('golpe');AU.sfx('fuego');allSel('.puertaA20',g=>g.style.display='inline');await sleep(700);
    await talk('Aitor','(Saca el remo de un tirón y abre. Una bocanada de fuego le echa atrás.) ¡La escalera arde! ¡Por aquí no se puede!');
    await talk('Candela','(Señala arriba.) ¡Aitor! ¡La polea de las redes!');endTalk();
    narPaso('Corremos debajo de la polea.');await sleep(2200);goScene(2)}},
  {id:'polea20s',tool:'mano',x:478,y:260,w:120,h:360,once:false,act:async()=>{if(!d20().puerta){await bubble('(Primero, la puerta: a lo mejor se puede entrar.)',2800);return}
    if(d20().rescate){await bubble('Ya están abajo, gracias a Dios.',2400);return}goScene(2)}},
 ],
 enter:async()=>{AU.sfx('fuego');nar('La calle del Puerto, iluminada como de día. La planta baja de los Goñi arde. Arriba, en la ventana, Patxi, Josefa y el crío… y el perro, ladrando. Los vecinos hacen cadena con cubos desde el muelle, pero no da abasto.')}},

// ===== La polea (puzle) =====
{svg:SVG.polea20,pre:()=>pol20Pinta(),dark:0,tools:['mano'],
 enter:async()=>{pol20Pinta();AU.sfx('fuego');
   nar('Dos plataformas cuelgan de una cuerda que pasa por dos poleas: cuando una baja, la otra sube. En cuanto la de arriba pesa más que la de abajo, baja sola.<br><br>Pero si pesa demasiado más, se estrella contra el suelo.<br><br><i>Toca a alguien para subirlo a la plataforma o bajarlo. Hay que bajarlos a todos.</i>');
   const a=$('#acts');a.innerHTML='';
   [['Volver a empezar',()=>{if(pol20Anim)return;d20().pol=null;save();pol20Pinta();AU.sfx('arrastre')}]].forEach(([t,fn])=>{const b=document.createElement('button');b.className='go';b.textContent=t;b.onclick=fn;a.appendChild(b)})}},

// ===== Al amanecer =====
{svg:SVG.despues20,pre:()=>{if(d20().doctor)allSel('.doc20',g=>g.style.display='inline')},salida:{btn:['Volver a casa'],need:['testigo20','remo20','boton20']},dark:0,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>AL AMANECER',
 spots:[
  {id:'josefa20',tool:'mano',x:470,y:380,r:44,once:false,act:async()=>{const f=d20();
    if(f.josefa){await talk('Josefa Goñi','Ahora ya lo sabe. Haga lo que tenga que hacer, señorita. Pero que no le pase nada al crío.');endTalk();return}
    await talk('Josefa Goñi','(Envuelta en una manta, con la cara negra de humo.) Yo no dormía. Olí el petróleo y bajé… y la puerta no abría. Alguien la había atrancado por fuera. Ya ardía todo.');
    await talk('Candela','¿Quién querría hacerles esto, Josefa?');
    await talk('Josefa Goñi','(Mira al crío. Baja la voz.) La noche que murió Don Julián, Joxe tenía fiebre y yo estaba en vela, con ella en brazos, junto a esa ventana. Da al muelle chico y a las rocas.');
    await talk('Josefa Goñi','Pasadas las dos menos cuarto, casi a las dos, vi llegar a las rocas una barca a remo, con un farol verde. Bajó un hombre con chaquetón y gorra de marino… cargando un bulto grande. Pesaba. Lo arrastraba.');
    await talk('Josefa Goñi','Yo encendí el quinqué para ver mejor. Y el hombre se paró… y miró hacia mi ventana. Apagué enseguida.');
    await talk('Candela','¿Le vio la cara?');
    await talk('Josefa Goñi','La cara no. Pero era la barca del farol verde, y el chaquetón… (Traga saliva.) Era Olaso. Tenía que ser Olaso.');
    await talk('Aitor','¿Y por qué no lo dijo cuando apareció Don Julián en las rocas?');
    await talk('Josefa Goñi','¿A quién? (Mira a su marido.) Olaso manda en el puerto. Patxi trabaja en el muelle porque él lo deja. Y Don Julián… (Aprieta los labios.) A Don Julián, en esta casa, no lo lloró nadie. Mi hijo tenía dieciséis años.');endTalk();
    f.josefa=1;save();
    persona('Josefa Goñi','La madre de los Goñi. La noche del 30, casi a las dos, vio desde su ventana llegar a las rocas una barca a remo con farol verde y a un hombre con chaquetón y gorra de marino arrastrar un bulto. Encendió el quinqué y el hombre miró hacia su ventana. Cree que era Olaso. No dijo nada por miedo.');
    persona('Olaso','Josefa Goñi cree que el hombre de la barca del farol verde que arrastró un bulto a las rocas la noche del 30 era él.');
    await pista('testigo20','La testigo de la ventana','Josefa Goñi vio la noche del 30, casi a las dos, llegar a las rocas una barca a remo con farol verde y a un hombre con chaquetón y gorra de marino arrastrar un bulto pesado. Encendió el quinqué y el hombre miró a su ventana. Cree que era Olaso. Veinte días después, alguien les atranca la puerta y prende fuego a la casa.');
    if(!f.doctor){f.doctor=1;save();await sleep(600);
      // el doctor entra por la izquierda andando y se arrodilla junto a Patxi
      allSel('.docW20',g=>{g.style.transition='none';g.style.transform='translate(-460px,0px)';g.style.display='inline'});await sleep(50);
      allSel('.docW20',g=>{g.style.transition='transform 2.6s linear';g.style.transform='translate(0px,0px)';g.animate([{translate:'0 0'},{translate:'0 -3px'},{translate:'0 0'}],{duration:430,iterations:6})});
      for(let k=0;k<5;k++){AU.sfx('paso',.3);await sleep(520)}
      allSel('.docW20',g=>g.style.display='none');allSel('.doc20',g=>g.style.display='inline');
      await talk('Dr. Salazar','(Llega con el maletín, sin aliento, y se arrodilla junto a Patxi.) Me han avisado los de la cadena. A ver, Patxi, respire despacio… así.');
      await talk('Dr. Salazar','Humo, nada más. Aire limpio, leche caliente y que no hable mucho. (Le da unas palmaditas.) Es usted de hierro, Patxi.');endTalk()}}},
  {id:'patxi20',tool:'mano',x:318,y:400,r:40,once:false,act:async()=>{await talk('Patxi Goñi','(Tose.) Me levanté a por agua y ya estaba la escalera ardiendo… (Tose otra vez.) Al que haya sido, señorita, que no se libre.');endTalk()}},
  {id:'nino20',tool:'mano',x:506,y:420,r:26,once:false,act:async()=>{await bubble('Joxe no suelta al perro. Está tiznado de pies a cabeza y no dice nada.',3400)}},
  {id:'doctor20',tool:'mano',x:376,y:400,r:36,when:()=>!!d20().doctor,once:false,act:async()=>{await talk('Dr. Salazar','(Cierra el maletín.) Señorita, váyase a dormir un poco, que lleva usted una cara… Ya me quedo yo con ellas.');endTalk()}},
  {id:'remo20',tool:'lupa',x:50,y:468,w:170,h:36,act:async()=>{await bubble('El remo con el que atrancaron la puerta. En la pala, marcado a fuego: «C.N.A.». Club Náutico de Altamar. Como los de la Gaviota.',5000);
    await talk('Aitor','Un remo del club… ¿Quién se pasea de noche por el muelle con un remo al hombro sin que nadie se fije?');
    await talk('Candela','Quien viene en barca.');endTalk();
    await pista('remo20','La puerta atrancada','Atrancaron la puerta de los Goñi por fuera con un remo del Club Náutico de Altamar («C.N.A.» en la pala), como los de la Gaviota. Y junto a la pared, una lata de petróleo de faro vacía.')}},
  {id:'lata20',tool:'lupa',x:52,y:420,w:50,h:50,act:async()=>{await bubble('Una lata de petróleo de faro, vacía. Así ardió tan deprisa la planta baja.',3600)}},
  {id:'boton20',tool:'lupa',x:266,y:444,w:40,h:30,act:async()=>{await bubble('Pisado en el barro del umbral, un botón dorado. Lleva un ancla grabada.',3600);
    await talk('Aitor','(Lo coge y lo limpia con el pulgar.) Un ancla. Como los botones del chaquetón de la Gaviota…');
    await talk('Candela','… y como los del chaquetón de Olaso.');endTalk();
    objeto({id:'boton20',t:'Un botón con un ancla',d:'Dorado, con un ancla grabada. Estaba en el barro del umbral de los Goñi.'});
    await pista('boton20','El botón del ancla','En el umbral de los Goñi, pisado en el barro, un botón dorado con un ancla grabada: como los del chaquetón que hay escondido en la Gaviota, y como los del chaquetón de Olaso.')}},
 ],
 enter:async()=>{const f=d20();nar('Amanece. De la casa de los Goñi solo queda la fachada, negra de hollín. Los vecinos se van a sus casas. Los Goñi, en la calle, envueltos en mantas.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!(hasP('testigo20')&&hasP('remo20')&&hasP('boton20'))){await bubble('(Todavía no. Quiero hablar con Josefa… y mirar bien esa puerta.)',3400);return}
     narPaso('Volvemos a casa con el olor a humo metido en la ropa.');await sleep(3600);goScene(4)});a.appendChild(b)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón. Aitor no ha querido salir de ronda.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===20).length}.<br>Josefa Goñi vio la noche del 30 la barca del farol verde en las rocas y a un hombre con chaquetón y gorra arrastrando un bulto. Él la vio a ella. Ayer preguntamos por la Gaviota en el club… y esta madrugada alguien atrancó su puerta con un remo del club y prendió fuego a la casa. En el umbral, un botón con un ancla.`);
   await sleep(5200);narAdd('Todo apunta a Olaso. Otra vez.<br><br>No puedo dormir. Saco del bolsillo la ficha roja del Casino, la que Julián apretaba en la mano, y enciendo el quinqué.');
   narBtn('Mirar la ficha',()=>goScene(5))}},

// ===== La ficha, al trasluz del quinqué =====
{svg:SVG.ficha20,dark:0,tools:['lupa'],
 spots:[
  {id:'muesca20',tool:'lupa',x:444,y:384,w:60,h:34,act:async()=>{AU.sfx('clic');await bubble('En el canto, una muesca hecha con lima. Y al lado, rayado con una punta, muy pequeño: «Z. 29».',4400);
    d20().muescaVista=1;save();await pensar20()}},
  {id:'caraC20',tool:'lupa',x:400,y:354,w:100,h:50,act:async()=>{await bubble('La «C» del Casino de Altamar. Nada más. Le doy la vuelta, despacio, contra la luz…',3400)}},
 ],
 enter:async()=>{nar('La ficha roja, en la palma de mi mano, delante de la llama del quinqué.<br><br><i>Mírala bien con la lupa.</i>')}},
];
FACES['Josefa Goñi']=FACE_JOSEFA;FACES['Patxi Goñi']=FACE_PATXI;FACES['Un vecino']=FACE_VECINO;
