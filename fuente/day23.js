// ---------- Día 23: caen las coartadas ----------
const d23=()=>D(23).flags;

// --- el costurero de Doña Leonor: bordado (orden), carretes (números) y cinta («dos de más») ---
const COL23=[['blanco','#e8e0d0',0],['verde','#3f7a4a',7],['negro','#222',0],['azul','#35589a',4],['amarillo','#c9a23a',0],['rojo','#a8342c',2]];
const SOL23=[6,4,9]; // azul 4, rojo 2, verde 7, y dos de más
const c23=()=>{const f=d23();if(!f.c)f.c=[0,0,0];return f.c};
const flor23=(x,col)=>`<g transform="translate(${x} 92)">`+[0,72,144,216,288].map(a=>`<ellipse cy="-13" rx="8" ry="13" fill="${col}" transform="rotate(${a})"/>`).join('')+'<circle r="6" fill="#d8c080"/></g>';
SVG['costurero23']='<svg viewBox="0 0 800 500"><rect width="800" height="500" fill="#2a1a16"/><rect x="90" y="30" width="620" height="440" rx="18" fill="#5a3424" stroke="#2a140c" stroke-width="8"/><rect x="180" y="50" width="440" height="84" rx="8" fill="#d8ccb0"/>'+flor23(270,'#35589a')+flor23(400,'#a8342c')+flor23(530,'#3f7a4a')
 +COL23.map((c,k)=>`<g><rect x="${140+k*94}" y="175" width="50" height="78" fill="${c[1]}" stroke="#1a100a" stroke-width="3"/><rect x="${132+k*94}" y="165" width="66" height="12" fill="#a8865a"/><rect x="${132+k*94}" y="251" width="66" height="12" fill="#a8865a"/></g>`).join('')
 +'<rect x="140" y="290" width="520" height="38" fill="#e0d090"/>'+[...Array(27)].map((_,k)=>`<path d="M${150+k*19} 290v${k%2?9:16}" stroke="#3a2a10" stroke-width="2"/>`).join('')
 +[0,1,2].map(k=>`<circle cx="${280+k*120}" cy="390" r="36" fill="#b89a5a" stroke="#3a2410" stroke-width="5"/><text class="dial${k}" x="${280+k*120}" y="403" font-size="36" text-anchor="middle" font-family="serif" fill="#1a100a">0</text>`).join('')
 +'<rect x="612" y="370" width="56" height="42" rx="8" fill="#8a7040"/></svg>';
const pinta23=()=>c23().forEach((v,k)=>allSel('.dial'+k,g=>g.textContent=v));
const spots23=[
 {id:'bordado23',tool:'mano',x:400,y:92,w:440,h:84,once:false,act:async()=>{await bubble('En la tapa, un bordado a medio hacer. Tres flores, de izquierda a derecha: azul, roja y verde.',3800)}},
 ...COL23.map((c,k)=>({id:'carrete23'+k,tool:'mano',x:165+k*94,y:214,r:40,once:false,act:async()=>{AU.sfx('tic');await bubble(c[2]?`Giro el carrete ${c[0]}. En la base, a punta de alfiler: un ${c[2]}.`:`Giro el carrete ${c[0]}. En la base no hay nada.`,2800)}})),
 {id:'cinta23',tool:'mano',x:400,y:309,w:520,h:40,once:false,act:async()=>{await bubble('La cinta métrica. Por detrás, con la letra de Leonor: «Para Clara: al cortar, siempre dos dedos de más».',4400)}},
 ...[0,1,2].map(k=>({id:'dial23'+k,tool:'mano',x:280+k*120,y:390,r:40,once:false,act:async()=>{if(d23().abierto)return;c23()[k]=(c23()[k]+1)%10;AU.sfx('tic');save();pinta23()}})),
 {id:'cierre23',tool:'mano',x:640,y:391,r:36,once:false,act:async()=>{const f=d23();
   if(!f.abierto){if(!c23().every((v,k)=>v===SOL23[k])){AU.sfx('toc');f.c=[0,0,0];save();pinta23();await bubble('Un chasquido seco, y las tres ruedas vuelven a cero. Así no.',3000);return}f.abierto=1;save();AU.sfx('clic')}
   await talk('Candela','El doble fondo. Hay una nota, con la letra de Clara, del 1 de diciembre: «Mamá, no me preguntes dónde estuve esa noche».');
   await talk('Aitor','(Bajito.) «No me preguntes dónde estuve esa noche.» Clara nos dijo que de una a cuatro estuvo sola en la imprenta, sin nadie que la viera. ¿Y si no estaba allí?');endTalk();
   await pista('notaClara23','La nota de Clara','En el doble fondo del costurero de Doña Leonor, una nota de Clara del 1 de diciembre: «Mamá, no me preguntes dónde estuve esa noche». La noche del 30, Clara estuvo sola de una a cuatro, y no quiere que su madre sepa dónde.')}},
];
async function ibarraPanuelo23(){AU.sfx('paso',.4);allSel('.ib23f',g=>g.style.transform='scaleX(-1)');await sleep(350);
  allSel('.ib23',g=>g.style.transform='translateX(45px)');for(let k=0;k<4;k++){AU.sfx('paso',.3);await sleep(400)}
  allSel('.panuelo23',g=>g.style.display='');AU.sfx('papel',.4);await sleep(700);
  allSel('.ib23f',g=>g.style.transform='');await sleep(600)}
async function confiesa23(){const f=d23();if(f.conf)return;
  await ibarraPanuelo23();
  await talk('Comisario Ibarra','(Deja el pañuelo sobre el velador y se vuelve hacia Leonor.) En el camerino de la cupletista, señora. Con su «A».');
  await talk('Doña Leonor','(No lo toca. Tarda en hablar.) Fui yo. Yo maté a mi marido. Lo empujé desde las rocas del faro.');
  await talk('Candela','El 30 de noviembre usted va a la tumba de su hijo, señora. El sepulturero la ha visto.');
  await bubble('(Doña Leonor no mira a Ibarra. Mira la butaca, donde está su costurero.)',3400);
  await talk('Doña Leonor','Este año fui menos rato. (Se levanta.) Mañana es Nochebuena, comisario. Desde hace treinta años, mi marido sentaba esa noche a su mesa a las personalidades de Altamar: el doctor, el capitán del puerto… y a usted. Siempre a usted.');
  await talk('Doña Leonor','Este año la cena la daré yo, por él. Déjeme presidirla. Después del postre, haga conmigo lo que quiera.');
  await talk('Comisario Ibarra','(Mira el pañuelo un rato largo.) Treinta Nochebuenas en esa mesa, señora… (Suspira.) Está bien. Por la memoria de Don Julián. Pero yo estaré en esa mesa, y en la puerta habrá un guardia toda la noche.');
  allSel('.panuelo23',g=>g.style.display='none');AU.sfx('papel',.3);
  await talk('Comisario Ibarra','(Recoge el pañuelo y se lo guarda.) Después del postre. Caso cerrado, señorita. Otra vez.');
  await talk('Doña Leonor','Si me disculpan, subo a descansar.');endTalk();
  allSel('.leo23',g=>{g.style.transform='translateX(-90px)';g.style.opacity=0});AU.sfx('paso',.4);await sleep(900);AU.sfx('paso',.3);await sleep(1800);AU.sfx('cerradura',.3);
  await talk('Aitor','(Bajito.) Se ha dejado el costurero.');
  await talk('Candela','Mientras confesaba no ha mirado ni una vez a Ibarra. Miraba eso.');endTalk();
  f.conf=1;save();
  persona('Doña Leonor','El 23 de diciembre confiesa que empujó a Julián. Ibarra la detendrá después de la cena. Algo no encaja.');
  await pista('confiesa23','Doña Leonor confiesa','Ante el pañuelo con la «A», Doña Leonor dice que ella empujó a Julián. Ibarra la detendrá después de la cena de Nochebuena.')}
DAYS[23]=[
// ===== Periódico =====
{svg:SVG.periodico23,dark:0,tools:['mano','linterna','lupa'],cartel:'VIERNES<br>23 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p23mar',tool:'lupa',x:540,y:250,w:280,h:110,act:async()=>{await bubble('«A la Punta se llega andando por las rocas, si uno sabe dónde pisar y no se entretiene con la marea.»',4400)}},
  {id:'p23ecos',tool:'lupa',x:600,y:420,w:300,h:80,act:async()=>{await bubble('Koldo. El de la guardia de amarras de una a tres, en la pizarra del muelle. Duerme mal…',3800)}},
 ],
 enter:async()=>{nar('Viernes. Mañana es Nochebuena: el plazo de Ibarra.<br><br><i>La noche del 30, minuto a minuto. Alguien tiene que haber mentido.</i>');
   narBtn('Ir a El Ancla',async()=>{narPaso('El Ancla, a mediodía. Paco seca vasos. En la barra, solo, Koldo, con la sidra de la mañana.');await sleep(4200);goScene(1)})}},

// ===== El Ancla: Koldo =====
{svg:SVG.ancla23,salida:{btn:['Ir a la Punta'],need:['koldo23']},dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>EL ANCLA',
 spots:[
  {id:'koldo23',tool:'mano',x:600,y:380,r:60,once:false,act:async()=>{const f=d23();
    if(f.koldo){await talk('Koldo','Ya se lo he dicho todo, señorita. Y ahora, si me deja, me bebo esto en paz.');endTalk();return}
    await talk('Candela','La noche del 30 usted tenía la guardia de amarras de una a tres, Koldo. Está en la pizarra.');
    await talk('Koldo','(Mira la sidra mucho rato.) …Hacia la una y media salió la Gaviota. Con el farol verde encendido. Volvió a las dos y cuarto.');
    await talk('Aitor','¿Y no dijo nada?');
    await talk('Koldo','Olaso me da un duro cada vez que sale de noche, para que no vea. Yo no vi. Como siempre. (Baja la voz.) Pero esa vez no era Olaso.');
    await talk('Koldo','Olaso rema como un buey. Ese remaba como un señorito, a trompicones, con el chaquetón grande. Y además, Olaso se había ido a la una con el Rubio, a pie, camino de la Punta. A lo de siempre.');endTalk();
    f.koldo=1;save();
    persona('Koldo','Tenía la guardia de amarras de 1 a 3 la noche del 30. Vio salir la Gaviota hacia la 1:30 con el farol encendido y volver a las 2:15. Olaso le paga por no ver. Pero el que remaba no era Olaso: «remaba como un señorito». Olaso y Mateo se habían ido a pie a la Punta a la una.');
    await pista('koldo23','El que remaba no era Olaso','Koldo, el de la guardia de amarras de 1 a 3, vio salir la Gaviota la noche del 30 hacia la 1:30, con el farol encendido, y volver a las 2:15. Olaso le paga para que no vea. Pero el que remaba no era Olaso («remaba como un señorito, con el chaquetón grande»): Olaso y Mateo se habían ido a pie a la Punta a la una.')}},
  {id:'paco23',tool:'mano',x:560,y:240,r:44,once:false,act:async()=>{await talk('Paco','Koldo lleva tres días aquí desde que abro. Algo le come por dentro, argentina.');endTalk()}},
 ],
 enter:async()=>{nar('El Ancla, medio vacía. Koldo, de pie en la barra, no levanta la vista de la sidra.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Ir a la Punta';
   b.onclick=()=>run(async()=>{if(!hasP('koldo23')){await bubble('(Primero, Koldo.)',2200);return}narPaso('A la Punta, con la bajamar. Desde la orilla, la cueva de los contrabandistas se ve al otro lado de las rocas.');await sleep(4200);goScene(2)});a.appendChild(b)}},

// ===== La cueva: el carabinero =====
{svg:SVG.cueva23,salida:{btn:['Ir a la cofradía'],need:['carabinero23']},dark:.05,tools:['mano','linterna','lupa'],cartel:'LA PUNTA<br>LA CUEVA',
 spots:[
  {id:'carabinero23',tool:'mano',x:330,y:370,r:60,once:false,act:async()=>{const f=d23();
    if(f.cara){await talk('El carabinero','Ya lo sabe todo. Haga con ello lo que quiera… pero yo pierdo el uniforme.');endTalk();return}
    await talk('El carabinero','(Se levanta de golpe, con el farol.) ¡Aquí no se puede estar! (Ve a Aitor.) …Ah. El sereno.');
    await talk('Candela','La noche del 30, Olaso y Mateo estuvieron aquí. Y usted con ellos, mirando para otro lado.');
    await talk('El carabinero','(Se sienta. Tarda.) De la una a las dos y media. Vino la lancha francesa, sin luces. Descargaron, cargaron, pagaron. Ni Olaso ni el Rubio se movieron de aquí: yo estaba delante. (Se encoge.) Esa vez ni siquiera era tabaco: cajitas pequeñas, que manejaban con mucho cuidado.');
    await talk('Aitor','Por eso Olaso se calló al detenerlo. Si dice dónde estaba, confiesa el contrabando.');
    await talk('Candela','Y Mateo: «si lo digo, otro lo paga». Usted.');endTalk();
    f.cara=1;save();
    persona('Olaso','La noche del 30, de 1:00 a 2:30, estuvo en la cueva de la Punta recibiendo la lancha francesa, con Mateo y el carabinero. No pudo matar a Julián.');
    persona('Mateo «el Rubio»','La noche del 30, de 1:00 a 2:30, estuvo en la cueva de la Punta con Olaso y el carabinero, recibiendo la lancha. No pudo matar a Julián.');
    await pista('carabinero23','La coartada de la Punta','El carabinero de la Punta confiesa: la noche del 30, de la una a las dos y media, Olaso y Mateo estuvieron con él en la cueva, recibiendo la lancha francesa. No se movieron de allí. Esa vez no era tabaco: «cajitas pequeñas, que manejaban con mucho cuidado».')}},
  {id:'cajas23',tool:'lupa',x:505,y:395,w:180,h:90,act:async()=>{await bubble('«Envases vacíos · Conservas Arrieta». Estas sí están vacías de verdad.',3400)}},
 ],
 enter:async()=>{nar('La cueva de la Punta. Huele a algas y a petróleo de farol. Al fondo, una caseta de tablas con luz: el puesto del carabinero.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Ir a la cofradía';
   b.onclick=()=>run(async()=>{if(!hasP('carabinero23')){await bubble('(Primero, el carabinero.)',2200);return}narPaso('Dejamos al carabinero con su farol. Si Olaso y Mateo estaban aquí… el del farol verde era otro. En la cofradía apuntan todo lo que sale del puerto. A la cofradía.');await sleep(5600);goScene(3)});a.appendChild(b)}},

// ===== La cofradía de pescadores =====
{svg:SVG.cofradia23,salida:{btn:['Seguir'],need:['cofradia23']},dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>LA COFRADÍA DE PESCADORES',
 spots:[
  {id:'secretario23',tool:'mano',x:450,y:380,r:50,once:false,act:async()=>{await talk('El secretario de la cofradía','Aquí se apunta todo, señorita: quién sale, quién vuelve y quién se hace daño. Por el seguro de la cofradía. Mírelo usted misma, que está abierto.');endTalk()}},
  {id:'cofradia23',tool:'lupa',x:320,y:344,w:90,h:30,act:async()=>{await bubble('«30-XI · Niebla cerrada. No sale ni una trainera. Sin heridos.»',3800);
    await talk('Candela','Esa noche no salió nadie, y nadie se hizo daño.');endTalk();
    await pista('cofradia23','El libro de la cofradía','En el libro de la cofradía de pescadores: «30-XI · Niebla cerrada. No sale ni una trainera. Sin heridos». Esa noche nadie del puerto salió a faenar ni se hizo daño.')}},
 ],
 enter:async()=>{nar('La cofradía de pescadores, junto a la lonja. En el atril, el libro grande, abierto.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Seguir';
   b.onclick=()=>run(async()=>{if(!hasP('cofradia23')){await bubble('(Antes, el libro.)',2200);return}narPaso('Txomin nos corta el paso: Ibarra ha ido al palacete con el pañuelo. Vamos.');await sleep(3600);goScene(4)});a.appendChild(b)}},

// ===== El palacete: la confesión =====
{svg:SVG.salon23,pre:()=>{if(d23().conf){allSel('.ib23',g=>{g.style.transition='none';g.style.transform='translateX(45px)'});allSel('.leo23',g=>{g.style.transition='none';g.style.opacity=0})}},dark:0,tools:['mano','linterna','lupa'],cartel:'EL PALACETE<br>ARRIETA',
 enter:async()=>{nar('El salón de los Arrieta. Ibarra ha venido con el pañuelo en el bolsillo. Doña Leonor nos recibe de pie.');
   const sigue=()=>narBtn('Mirar su costurero',()=>run(async()=>{narPaso('Ibarra sale al vestíbulo a dar órdenes al guardia. Me siento en la butaca y cojo el costurero. Nadie confiesa así sin un motivo.');await sleep(4200);goScene(5)}));
   if(d23().conf){sigue();return}
   narBtn('Escuchar',()=>run(async()=>{await confiesa23();sigue()}))}},

// ===== El costurero =====
{svg:SVG.costurero23,pre:()=>pinta23(),salida:{btn:['Volver a casa'],need:['notaClara23']},dark:0,tools:['mano','lupa'],cartel:'EL COSTURERO<br>DE DOÑA LEONOR',spots:spots23,
 enter:async()=>{pinta23();nar('El costurero tiene tres ruedas y un cierre. Todo lo que hace falta está aquí dentro.');
   const a=$('#acts');a.innerHTML='';const b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!hasP('notaClara23')){await bubble('(Antes, el costurero.)',2200);return}narPaso('Volvemos a casa sin hablar. Ya es de noche.');await sleep(3400);goScene(7)});a.appendChild(b)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón. Yo no.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===23).length}.<br>Olaso y Mateo estaban en la Punta con el carabinero. El que remaba en la Gaviota no era Olaso. Y esa noche no salió ni una trainera ni hubo heridos.<br><br>Doña Leonor dice que fue ella. ¿Por proteger a Clara… o porque es verdad?`);
   await sleep(5200);narAdd('Mañana es Nochebuena. Se acaba el plazo de Ibarra.<br><br>Mañana tengo que decirlo yo.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 23 resuelto. Mañana, Nochebuena.')})}},

// ===== En casa, a la mesa: las dudas =====
{svg:SVG.cocinaMesa,dark:.05,tools:['mano'],cartel:'ALTAMAR<br>CASA DEL SERENO',
 enter:async()=>{const f=d23();
   if(f.mesa){narBtn('Irse a dormir',()=>goScene(6));return}
   nar('La cocina. Aitor pone dos tazas de caldo en la mesa y se sienta enfrente. Ninguno de los dos tiene hambre.');
   await sleep(2600);
   await talk('Aitor','Leonor ha confesado. Ibarra ya está contento. ¿Y tú?');
   await talk('Candela','Dice que lo empujó. A Julián no lo empujaron: lo pincharon detrás de la oreja.');
   await talk('Aitor','Una aguja… En ese costurero había agujas de sobra. Y a la una estaba en el camposanto, a cinco minutos de las rocas, con el sepulturero dormido. «Este año fui menos rato», ha dicho.');
   await talk('Candela','¿Y por qué iba a confesar lo que no ha hecho?');
   await talk('Aitor','Por Clara. O porque lo hizo. (Remueve el caldo.) Clara odiaba a su padre; lo dejó escrito en sus hojas. El matarratas era suyo. Esa noche, sola de una a cuatro. Y le pide a su madre que no pregunte.');
   await talk('Candela','…O las dos. Una se queda en el camposanto para que la vean, y la otra…');
   await talk('Aitor','Las dos mujeres de la casa, la misma noche en que Julián iba a irse a la Guardia Civil. (Se queda callado un rato.) No sé, Candela. Ya no sé nada.');
   await talk('Candela','(Mañana estarán todos en la misma mesa. Si me equivoco, no habrá otra.)');endTalk();
   f.mesa=1;save();
   narBtn('Irse a dormir',()=>run(async()=>{narPaso('Aitor recoge las tazas. Yo me quedo un rato más, mirando la libreta.');await sleep(3400);goScene(6)}))}},
];
FACES['Koldo']=FACE_EST;FACES['El carabinero']=FACE_GUARDIA;FACES['El secretario de la cofradía']=FACE_VECINO;
