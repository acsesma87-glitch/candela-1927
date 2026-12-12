// ---------- Día 20: fuego en casa de los Goñi ----------
const d20=()=>D(20).flags;

// --- el puzle de la polea: dos cestas colgadas de la misma cuerda; cuando una baja, la otra sube.
// La que baja no puede pesar más de 12 kilos que la que sube (si no, se estrella); en cada cesta caben dos.
// Arriba, en la ventana: la madre, la abuela, la niña, un saco de sal y un cesto de ropa. Hay que bajar a las tres personas.
const P20={kg:{madre:64,amona:52,nina:24,saco:36,cesto:12},nom:{madre:'Josefa',amona:'la amona',nina:'Miren',saco:'el saco de sal',cesto:'el cesto de ropa'},
  x:{madre:86,amona:140,nina:190,saco:240,cesto:292},cx:{L:400,R:492},yT:212,yB:455,max:12,cabe:2,gente:['madre','amona','nina']};
let pol20Anim=null;// {t0,dur,ok}
function pol20(){const f=d20();if(!f.pol)f.pol={p:{madre:'T',amona:'T',nina:'T',saco:'T',cesto:'T'},top:'L'};return f.pol}
function pol20Peso(donde){const s=pol20();return Object.keys(s.p).filter(k=>s.p[k]===donde).reduce((a,k)=>a+P20.kg[k],0)}
function pol20Y(t){// t: 0..1 del viaje; devuelve la altura (fondo de la cesta) de la cesta de arriba y la de abajo
  const e=t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;return[P20.yT+(P20.yB-P20.yT)*e,P20.yB-(P20.yB-P20.yT)*e]}
function pol20Pinta(t=0,choque=0){const s=pol20(),[yA,yB0]=pol20Y(t);let yTop=yA,yBot=yB0;
  if(choque){yTop=P20.yT+choque*70;yBot=P20.yB-choque*70}
  const cTop=s.top,cBot=s.top==='L'?'R':'L',Y={[cTop]:yTop,[cBot]:yBot};let h='';
  // cuerdas desde la polea
  h+=`<path d="M429 38 L${P20.cx.L} ${Y.L-52}" stroke="#a8946a" stroke-width="2.4"/><path d="M461 38 L${P20.cx.R} ${Y.R-52}" stroke="#a8946a" stroke-width="2.4"/>`;
  const item=(k,x,y,enCesta)=>{h+=`<use href="#p20${k}" x="${x}" y="${y}"/>`;
    h+=`<g transform="translate(${x} ${enCesta?y-118:y+3})"><rect x="-17" y="0" width="34" height="13" rx="2" fill="#efe6d0" stroke="#5a4a2a" stroke-width="1"/><text x="0" y="10" text-anchor="middle" font-family="Georgia" font-size="9.5" fill="#2a1d10">${P20.kg[k]} kg</text></g>`};
  // la gente y las cosas que están en la ventana o en la calle
  Object.keys(s.p).forEach(k=>{if(s.p[k]==='T')item(k,P20.x[k],P20.yT-2,false);else if(s.p[k]==='B')item(k,P20.x[k],P20.yB-6,false)});
  // las cestas, con lo que llevan dentro
  ['L','R'].forEach(c=>{const y=Y[c],x=P20.cx[c],dentro=Object.keys(s.p).filter(k=>s.p[k]===(c===cTop?'cT':'cB'));
    dentro.forEach((k,i)=>item(k,x+(dentro.length===1?0:(i?22:-22)),y-10,true));
    h+=`<path d="M${x-36} ${y-34} Q${x} ${y-70} ${x+36} ${y-34}" stroke="#a8946a" stroke-width="2.4" fill="none"/>`;
    h+=`<path d="M${x-40} ${y-36} h80 l-6 36 h-68z" fill="#8a6a3a"/>`+[0,1,2,3].map(j=>`<path d="M${x-38+j} ${y-28+j*8}h${76-2*j}" stroke="#5a4426" stroke-width="2.4"/>`).join('');
    const kg=dentro.reduce((a,k)=>a+P20.kg[k],0);h+=`<g transform="translate(${x+52} ${y-26})"><rect x="-4" y="-12" width="46" height="18" rx="3" fill="#1e140e" opacity=".75"/><text x="19" y="2" text-anchor="middle" font-family="Georgia" font-size="11" fill="#efe6d0">${kg} kg</text></g>`});
  allSel('.polea20',g=>g.innerHTML=h)}
function pol20Toca(x,y){const s=pol20();if(pol20Anim)return;
  // ¿qué hay más cerca del dedo?
  let best=null;const mira=(k,px,py)=>{const d=Math.hypot(px-x,(py-30)-y);if(d<44&&(!best||d<best[0]))best=[d,k]};
  const cTop=s.top,Y={[cTop]:P20.yT,[cTop==='L'?'R':'L']:P20.yB};
  Object.keys(s.p).forEach(k=>{const w=s.p[k];if(w==='T')mira(k,P20.x[k],P20.yT);else if(w==='B')mira(k,P20.x[k],P20.yB);
    else{const c=w==='cT'?cTop:(cTop==='L'?'R':'L'),dentro=Object.keys(s.p).filter(q=>s.p[q]===w),i=dentro.indexOf(k);mira(k,P20.cx[c]+(dentro.length===1?0:(i?22:-22)),Y[c]-10)}});
  if(!best)return;const k=best[1],w=s.p[k];
  if(w==='T'||w==='B'){const c=w==='T'?'cT':'cB';if(Object.values(s.p).filter(v=>v===c).length>=P20.cabe){bubble('(En la cesta no caben más de dos.)',2200);return}s.p[k]=c}
  else s.p[k]=w==='cT'?'T':'B';
  AU.sfx('tic');save();pol20Pinta()}
async function pol20Suelta(){const s=pol20();if(pol20Anim)return;const wd=pol20Peso('cT'),wu=pol20Peso('cB');
  if(!wd){await bubble('(La cesta de arriba está vacía: así no baja nada.)',2600);return}
  if(wd<=wu){AU.sfx('arrastre');await bubble(`(La cesta de arriba pesa ${wd} kilos y la de abajo ${wu}: la de arriba no pesa más, no baja.)`,3400);return}
  if(wd-wu>P20.max){pol20Anim=1;AU.sfx('arrastre');const t0=performance.now();
    await new Promise(r=>{const f=n=>{const t=Math.min(1,(n-t0)/260);pol20Pinta(0,Math.sin(Math.PI*t)*.9);if(t<1)requestAnimationFrame(f);else r()};requestAnimationFrame(f)});
    pol20Anim=null;pol20Pinta();AU.sfx('golpe');
    await talk('Aitor',`(Frena la cuerda con todo su peso.) ¡Quieto! ${wd} contra ${wu}… son ${wd-wu} kilos de diferencia. Así se estrella contra el suelo.`);endTalk();return}
  pol20Anim=1;AU.sfx('arrastre');const t0=performance.now(),dur=2000;
  await new Promise(r=>{const f=n=>{const t=Math.min(1,(n-t0)/dur);pol20Pinta(t);if(t<1)requestAnimationFrame(f);else r()};requestAnimationFrame(f)});
  Object.keys(s.p).forEach(k=>{if(s.p[k]==='cT')s.p[k]='B';else if(s.p[k]==='cB')s.p[k]='T'});s.top=s.top==='L'?'R':'L';
  pol20Anim=null;save();pol20Pinta();AU.sfx('golpe',.4);
  if(P20.gente.every(k=>s.p[k]==='B'))await baja20()}
async function baja20(){const f=d20();if(f.rescate)return;f.rescate=1;save();
  await bubble('Las tres están en la calle. Los vecinos las envuelven en mantas. Un momento después, el suelo de la habitación de arriba se hunde con un estruendo.',5200);
  await talk('Josefa Goñi','(Abraza a la niña, temblando.) Gracias… gracias. Si no llegan ustedes…');endTalk();
  narPaso('Los vecinos siguen con los cubos hasta que amanece. Al final, el fuego se apaga solo: ya no le queda nada que quemar.');await sleep(4600);goScene(3)}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.polea20||busy||tool!=='mano'||d20().rescate)return;if(!st.contains(e.target)&&e.target!==st)return;
  const[x,y]=rel(e);if(x>620)return;pol20Toca(x,y)},true);

DAYS[20]=[
// ===== De madrugada, en casa =====
{svg:SVG.casa20,dark:.3,tools:['mano','linterna','lupa'],laikaHome:300,ekiHome:380,cartel:'MARTES<br>20 DE DICIEMBRE DE 1927<br><small>DE MADRUGADA</small>',
 spots:[
  {id:'ventana20',tool:'mano',x:633,y:145,w:160,h:160,once:false,act:async()=>{const f=d20();
    if(!f.visto){f.visto=1;save();AU.sfx('campanas');
      await talk('Aitor','(Se asoma a la ventana, en camiseta.) Eso es en el muelle. En la calle del Puerto…');
      await talk('Candela','¿Qué casa es?');
      await talk('Aitor','La de los Goñi. (Ya se está poniendo las botas.) La del chaval de la máquina.');endTalk()}
    narBtn('Correr al muelle',()=>run(async()=>{narPaso('Bajamos corriendo. Las campanas de Santa María siguen tocando a fuego. Huele a humo y a petróleo.');await sleep(4200);goScene(1)}))}},
 ],
 enter:async()=>{AU.sfx('guau');nar('Laika ladra a la ventana. Son más de las tres. Por los cristales entra una luz naranja que no es la del faro… y a lo lejos tocan las campanas.')}},

// ===== La casa ardiendo =====
{svg:SVG.fuego20,pre:()=>{if(d20().puerta){allSel('.remo20',g=>g.style.display='none');allSel('.remoS20',g=>g.style.display='inline')}},dark:.05,tools:['mano','linterna','lupa','laika','eki'],cartel:'ALTAMAR<br>LA CALLE DEL PUERTO',laikaHome:470,ekiHome:640,
 laika:()=>({x:420,act:async()=>{await bubble('Laika ladra a la ventana de arriba sin parar, como si pudiera apagar el fuego a ladridos.',3600)}}),
 ekiSpots:[
  {who:'La puerta',x:241,y:400,act:async()=>{await bubble('Eki olfatea la puerta y estornuda. Huele a petróleo. Luego tira de mí hacia el muelle chico… y se para en el borde, donde ya solo hay agua.',5200);ekiLog('La puerta de los Goñi','petróleo; el rastro acaba en el agua del muelle chico')}},
 ],
 spots:[
  {id:'ventana20f',tool:'lupa',x:342,y:216,w:90,h:100,act:async()=>{await bubble('En la ventana de arriba: Josefa, la de Goñi, con la niña agarrada a la falda, y la amona. Gritan, pero el fuego no deja oír.',4600)}},
  {id:'vecinos20',tool:'mano',x:670,y:400,r:50,act:async()=>{await talk('Un vecino','(Pasando un cubo.) ¡No llega el agua! ¡La escalera está ardiendo por dentro!');endTalk()}},
  {id:'puerta20',tool:'mano',x:241,y:390,r:46,once:false,act:async()=>{const f=d20();
    if(f.puerta){await bubble('Por la puerta sale una bocanada de fuego. La escalera arde. Por aquí no se sube.',3400);return}
    f.puerta=1;save();
    await talk('Aitor','(Corre a la puerta. Hay un remo metido en las argollas, atrancándola.) ¡La han atrancado por fuera!');
    AU.sfx('arrastre');allSel('.remo20',g=>g.style.display='none');allSel('.remoS20',g=>g.style.display='inline');await sleep(500);
    await talk('Aitor','(Saca el remo de un tirón y abre. Una bocanada de fuego le echa atrás.) ¡La escalera arde! ¡Por aquí no se puede!');
    await talk('Candela','(Señala arriba.) ¡Aitor! ¡La polea de las redes!');endTalk()}},
  {id:'polea20s',tool:'mano',x:478,y:330,r:60,once:false,act:async()=>{if(!d20().puerta){await bubble('(Primero, la puerta: a lo mejor se puede entrar.)',2800);return}
    if(d20().rescate){await bubble('Ya están abajo, gracias a Dios.',2400);return}goScene(2)}},
 ],
 enter:async()=>{AU.sfx('fuego');nar('La calle del Puerto, iluminada como de día. La planta baja de los Goñi arde. Arriba, en la ventana, la madre, la abuela y la niña. Los vecinos hacen cadena con cubos desde el muelle, pero no da abasto.')}},

// ===== La polea (puzle) =====
{svg:SVG.polea20,pre:()=>pol20Pinta(),dark:0,tools:['mano'],
 enter:async()=>{pol20Pinta();AU.sfx('fuego');
   nar('Dos cestas cuelgan de la misma cuerda: cuando una baja, la otra sube. En cada una caben dos.<br><br>Si la que baja pesa más de 12 kilos que la que sube, se estrella contra el suelo.<br><br><i>Toca a una persona o una cosa para meterla en la cesta o sacarla. Luego, «Soltar la cuerda».</i>');
   const a=$('#acts');a.innerHTML='';
   [['Soltar la cuerda',()=>run(pol20Suelta)],['Volver a empezar',()=>{if(pol20Anim)return;d20().pol=null;save();pol20Pinta();AU.sfx('arrastre')}]].forEach(([t,fn])=>{const b=document.createElement('button');b.className='go';b.textContent=t;b.onclick=fn;a.appendChild(b)})}},

// ===== Al amanecer =====
{svg:SVG.despues20,pre:()=>{if(d20().doctor)allSel('.doc20',g=>g.style.display='inline')},salida:{btn:['Volver a casa'],need:['testigo20','remo20','boton20']},dark:0,tools:['mano','linterna','lupa','laika','eki'],cartel:'ALTAMAR<br>AL AMANECER',laikaHome:520,ekiHome:740,
 laika:()=>({x:360,act:async()=>{await bubble('Laika se tumba a los pies de la amona, encima de la manta. La amona le rasca las orejas sin dejar de toser.',4200)}}),
 ekiSpots:[
  {who:'Josefa Goñi',x:470,y:380,act:async()=>{await bubble('Eki le lame la mano a Josefa. Ella se agacha y le da un beso en la cabeza.',3400);ekiLog('Josefa Goñi','se deja acariciar')}},
  {who:'Dr. Salazar',x:376,y:400,when:()=>!!d20().doctor,act:async()=>{await bubble('Eki da un rodeo para no pasar junto al doctor y se queda pegada a mis piernas.',3800);ekiLog('Dr. Salazar','NO se acerca. Huele a éter (es médico).')}},
 ],
 spots:[
  {id:'josefa20',tool:'mano',x:470,y:380,r:44,once:false,act:async()=>{const f=d20();
    if(f.josefa){await talk('Josefa Goñi','Ahora ya lo sabe. Haga lo que tenga que hacer, señorita. Pero que no le pase nada a la niña.');endTalk();return}
    await talk('Josefa Goñi','(Envuelta en una manta, con la cara negra de humo.) Yo no dormía. Olí el petróleo y bajé… y la puerta no abría. Alguien la había atrancado por fuera. Ya ardía todo.');
    await talk('Candela','¿Quién querría hacerles esto, Josefa?');
    await talk('Josefa Goñi','(Mira a la niña. Baja la voz.) La noche que murió Don Julián, Miren tenía fiebre y yo estaba en vela, con ella en brazos, junto a esa ventana. Da al muelle chico y a las rocas.');
    await talk('Josefa Goñi','Hacia la una vi llegar una barca a las rocas, con un farol verde. Bajó un hombre con chaquetón y gorra de marino… cargando un bulto grande. Pesaba. Lo arrastraba.');
    await talk('Josefa Goñi','Yo encendí el quinqué para ver mejor. Y el hombre se paró… y miró hacia mi ventana. Apagué enseguida.');
    await talk('Candela','¿Le vio la cara?');
    await talk('Josefa Goñi','La cara no. Pero era la barca del farol verde, y el chaquetón… (Traga saliva.) Era Olaso. Tenía que ser Olaso.');
    await talk('Aitor','¿Y por qué no lo dijo cuando apareció Don Julián en las rocas?');
    await talk('Josefa Goñi','¿A quién? Olaso manda en el puerto. Patxi trabaja en el muelle porque él lo deja. Y Don Julián… (Aprieta los labios.) A Don Julián, en esta casa, no lo lloró nadie. Mi hijo tenía dieciséis años.');endTalk();
    f.josefa=1;save();
    persona('Josefa Goñi','La madre de los Goñi. La noche del 30, hacia la una, vio desde su ventana llegar a las rocas una barca con farol verde y a un hombre con chaquetón y gorra de marino arrastrar un bulto. Encendió el quinqué y el hombre miró hacia su ventana. Cree que era Olaso. No dijo nada por miedo.');
    persona('Olaso','Josefa Goñi cree que el hombre de la barca del farol verde que arrastró un bulto a las rocas la noche del 30 era él.');
    await pista('testigo20','La testigo de la ventana','Josefa Goñi vio la noche del 30, hacia la una, llegar a las rocas una barca con farol verde y a un hombre con chaquetón y gorra de marino arrastrar un bulto pesado. Encendió el quinqué y el hombre miró a su ventana. Cree que era Olaso. Veinte días después, alguien les atranca la puerta y prende fuego a la casa.');
    if(!f.doctor){f.doctor=1;save();await sleep(600);allSel('.doc20',g=>g.style.display='inline');AU.sfx('paso');
      await talk('Dr. Salazar','(Llega con el maletín, sin aliento, y se arrodilla junto a la amona.) Me han avisado los de la cadena. A ver, amona, respire despacio… así.');
      await talk('Dr. Salazar','Humo, nada más. Aire limpio, leche caliente y que no hable mucho. (Le da unas palmaditas.) Esta mujer es de hierro.');endTalk()}}},
  {id:'amona20',tool:'mano',x:318,y:400,r:40,once:false,act:async()=>{await talk('La abuela','(Tose.) Ochenta años en esta casa… Y ahora, a la calle, en camisón. (Tose otra vez.) Que no se libre el que haya sido, señorita.');endTalk()}},
  {id:'nina20',tool:'mano',x:506,y:420,r:26,once:false,act:async()=>{await bubble('Miren aprieta contra el pecho un gato de trapo con una oreja chamuscada. No dice nada.',3400)}},
  {id:'doctor20',tool:'mano',x:376,y:400,r:36,when:()=>!!d20().doctor,once:false,act:async()=>{await talk('Dr. Salazar','(Cierra el maletín.) Señorita, váyase a dormir un poco, que lleva usted una cara… Ya me quedo yo con ellas.');endTalk()}},
  {id:'remo20',tool:'lupa',x:150,y:462,w:190,h:40,act:async()=>{await bubble('El remo con el que atrancaron la puerta. En la pala, marcado a fuego: «C.N.A.». Club Náutico de Altamar. Como los de la Gaviota.',5000);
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
 enter:async()=>{const f=d20();nar('Amanece. De la casa de los Goñi solo queda la fachada, negra de hollín. Los vecinos se van a sus casas. La familia, en la calle, envuelta en mantas.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!(hasP('testigo20')&&hasP('remo20')&&hasP('boton20'))){await bubble('(Todavía no. Quiero hablar con Josefa… y mirar bien esa puerta.)',3400);return}
     narPaso('Volvemos a casa con el olor a humo metido en la ropa.');await sleep(3600);goScene(4)});a.appendChild(b)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón. Aitor no ha querido salir de ronda.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===20).length}.<br>Josefa Goñi vio la noche del 30 la barca del farol verde en las rocas y a un hombre con chaquetón y gorra arrastrando un bulto. Él la vio a ella. Ayer preguntamos por la Gaviota en el club… y esta madrugada alguien atrancó su puerta con un remo del club y prendió fuego a la casa. En el umbral, un botón con un ancla.`);
   await sleep(5200);narAdd('Todo apunta a Olaso. Otra vez.<br><br>Llaman a la puerta. Es Txomin, con un papel doblado: «De parte de Zubeldia, el de El Monte. Que dice que Don Julián dejó dicho que el sobre se lo diera a quien viniera preguntando por la Gaviota. Que pasen mañana».');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 20 resuelto. Alguien quiere callar a los testigos.')})}},
];
FACES['Josefa Goñi']=FACE_JOSEFA;FACES['La abuela']=FACE_AMONA;FACES['Un vecino']=FACE_VECINO;
