// ---------- Día 13: el muelle chico y el reservado ----------
const d13=()=>D(13).flags;
const BARCAS13=[['Itsaso','blanco y verde','rojo',1],['Mari Carmen','blanco y verde','azul',0],['Esperanza','blanco y verde','rojo',1],['San Telmo','gris y azul','azul',0],['Gaviota','blanco entero','rojo',1],['Arantzazu','marrón','rojo',0]];
async function barca13(i){const[n,col,hilo,nuevo]=BARCAS13[i];
  const f=d13();f.vistas=f.vistas||[];if(!f.vistas.includes(i)){f.vistas.push(i);save()}
  if(f.vistas.length<6||hasP('barcas13')){bubble(`La «${n}»: casco ${col}. Su cabo lleva un hilo ${hilo} trenzado${nuevo?'. Y está nuevo, sin una mancha de sal':''}${n==='Gaviota'?'. Y sigue sin farol: solo el gancho, como el día de los estibadores':''}.`);return}
  await bubble(`La «${n}»: casco ${col}. Su cabo lleva un hilo ${hilo} trenzado${nuevo?'. Y está nuevo, sin una mancha de sal':''}${n==='Gaviota'?'. Y sigue sin farol: solo el gancho, como el día de los estibadores':''}.`,4400);
  await barcasFin13()}
// el botón de volver a casa solo sale cuando ya se ha hablado con Íñigo, se ha jugado la partida con Olaso y se ha visto su pistola
function casa13(){if(!(hasP('inigo13')&&hasP('duenos13')&&hasP('pistola13'))||$('#btnCasa13'))return;const a=$('#acts'),b=document.createElement('button');b.id='btnCasa13';b.className='go';b.textContent='Volver a casa';
  b.onclick=()=>run(async()=>{narPaso('Salimos al aire frío. Desde el puerto llega el chapoteo de las barcas contra el muelle.');await sleep(4500);goScene(3)});a.appendChild(b)}
async function barcasFin13(){if(hasP('barcas13'))return;{await sleep(400);
    await bubble('Blancas y verdes, con hilo rojo en el cabo: solo dos. La «Itsaso» y la «Esperanza». La «Gaviota» también lleva hilo rojo y el cabo nuevo… pero es blanca entera. Y no tiene farol.',6400);
    await pista('barcas13','Las barcas del muelle chico','De todas las barcas del muelle chico, solo dos son blancas y verdes y llevan hilo rojo en los cabos: la «Itsaso» y la «Esperanza». La «Gaviota» también lleva hilo rojo y el cabo nuevo, pero es blanca entera, y no tiene farol: solo el gancho. El club náutico cambió los cabos de los socios el sábado.')}}

// --- Candela se acerca a Olaso y él se gira hacia ella; al acabar, vuelve a las barcas ---
function vista13(sel,m){allSel(sel,g=>g.style.display=g.dataset.m===m?'':'none')}
async function conOlaso13(fn){vista13('.cm13','izq');allSel('.cand13',g=>g.style.transform='translate(-300px,-100px) scale(.9)');await sleep(2300);vista13('.om13','der');
  try{await fn()}finally{endTalk();vista13('.om13','izq');vista13('.cm13','der');allSel('.cand13',g=>g.style.transform='none');await sleep(2300)}}
// --- el juego de las cartas: recordar qué carta esconde cada uno ---
const NAIPES13=['Rey de copas','Rey de oros','Rey de espadas','Caballo de copas','Caballo de oros','Sota de copas','Sota de oros','Sota de bastos'];
const PALO13={oros:'#c9a24a',copas:'#a02a20',espadas:'#2a4a8a',bastos:'#3a6a2a'};
function cartaHTML(n,boca){const p=n.split(' de ')[1],c=PALO13[p];
  return `<div style="width:96px;height:140px;border-radius:8px;border:2px solid #5a4024;background:${boca?`#f2ead6`:`repeating-linear-gradient(45deg,#6a1a14 0 6px,#4a120e 6px 12px)`};display:flex;flex-direction:column;align-items:center;justify-content:center;box-shadow:0 3px 8px #0008">${boca?`<div style="width:40px;height:40px;border-radius:${p==='oros'?'50%':p==='copas'?'0 0 50% 50%':'4px'};background:${c};margin-bottom:10px"></div><div style="font-size:14px;color:#2a1a0c;padding:0 6px;font-family:Georgia">${n}</div>`:''}</div>`}
// cuatro cartas que se parecen; Olaso, además, cambia la suya con la del caballero por debajo de la mesa
async function cartas13(){const quien=['Olaso','El caballero','Íñigo','El crupier'],W=116;
  for(let ronda=0;;ronda++){const m=[...NAIPES13].sort(()=>Math.random()-.5).slice(0,4);
    const ov=document.createElement('div');ov.id='cartas13';ov.style.cssText='position:fixed;inset:0;background:#000c;z-index:60;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:Georgia';
    const msg=t=>`<div style="color:#e8dcc0;font-style:italic;font-size:18px;margin-bottom:18px;height:24px">${t}</div>`;
    const mesa=boca=>`<div style="position:relative;width:${W*4}px;height:170px">${m.map((n,i)=>`<div class="c13" data-i="${i}" style="position:absolute;left:${i*W+10}px;top:0;transition:left .7s ease-in-out,top .7s ease-in-out">${cartaHTML(n,boca)}</div>`).join('')}${quien.map((q,i)=>`<div style="position:absolute;left:${i*W}px;top:146px;width:${W}px;text-align:center;color:#e8dcc0;font-size:15px">${q}</div>`).join('')}</div>`;
    ov.innerHTML=msg('El crupier enseña las cartas un momento…')+mesa(1);document.body.appendChild(ov);
    await sleep(ronda?3200:2600);ov.innerHTML=msg('…y cada uno se guarda la suya.')+mesa(0);await sleep(1300);
    // la trampa: las cartas de Olaso y del caballero se cruzan por debajo de la mesa
    const a=ov.querySelector('.c13[data-i="0"]'),b=ov.querySelector('.c13[data-i="1"]');
    a.style.top='16px';b.style.top='16px';a.style.left=(W+10)+'px';b.style.left='10px';await sleep(800);a.style.top='0';b.style.top='0';await sleep(1100);ov.remove();
    const tiene=[m[1],m[0],m[2],m[3]];let bien=true;
    for(let i=0;i<4&&bien;i++){const ops=[tiene[i],...NAIPES13.filter(n=>n!==tiene[i]).sort(()=>Math.random()-.5).slice(0,3)].sort(()=>Math.random()-.5);
      const c=await choose('Olaso',`¿Y qué carta tiene ${['un servidor','el caballero','el joven Arrieta','el crupier'][i]}?`,ops);if(ops[c]!==tiene[i])bien=false}
    if(bien){await talk('Candela','Y que conste, Don Ernesto: usted le ha cambiado la carta al caballero por debajo de la mesa.');
      await talk('Olaso','(Se le borra la sonrisa. El caballero le mira con muy mala cara.) Tiene usted buen ojo, señorita. Demasiado bueno.');return}
    await talk('Olaso','(Se ríe y recoge las cartas.) ¡Fallo! Otra vez, señorita, que la noche es larga.')}}

DAYS[13]=[
// ===== Periódico =====
{svg:SVG.periodico13,dark:0,tools:['mano','linterna','lupa'],cartel:'MARTES<br>13 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p13club',tool:'lupa',x:539,y:250,w:280,h:110,act:async()=>{await bubble('El sábado. Cambiaron los cabos de los socios el sábado… una semana después de la noche del 30.',4600)}},
  {id:'p13breve',tool:'lupa',x:539,y:432,w:280,h:44,act:async()=>{await bubble('El capitán del puerto juega fuerte y pierde más fuerte. Y es quien lleva el libro de salidas.',4400)}},
 ],
 enter:async()=>{nar('Martes. Ayer enterraron a Anselmo; fuimos casi los únicos. Hoy el periódico ya habla de otra cosa.<br><br><i>Blanca y verde. El muelle chico. Hilo rojo.</i>');
   narBtn('Ir al muelle chico',async()=>{narPaso('El muelle chico está al otro lado del puerto, donde amarran las barcas de recreo de los señores. Huele a alquitrán nuevo.');await sleep(5000);goScene(1)})}},

// ===== El muelle chico =====
{svg:SVG.muelleChico,
 ekiSpots:[
  {who:'Olaso',x:62,y:300,act:async()=>{await bubble('Eki se acerca a Olaso moviendo el rabo y le olfatea las botas. «Fuera, chucho», gruñe él… pero le rasca la cabeza sin mirarla. Eki se sienta a su lado, tan contenta.',4800);ekiLog('Olaso','la saluda: gruñe, pero le rasca la cabeza.')}},
 ],dark:0,tools:['mano','linterna','lupa','laika','eki'],laikaHome:300,ekiHome:390,perra:.85,cartel:'ALTAMAR<br>EL MUELLE CHICO',
 laika:()=>({x:560,act:async()=>{await bubble('Laika olfatea los cabos uno a uno y acaba sentándose, aburrida: todos huelen igual, a alquitrán recién puesto.',4600)}}),
 spots:[
  ...[0,1,2,3,4,5].map(i=>({id:'barca13_'+i,tool:'lupa',x:232+i*100,y:312+(i%2)*14,w:96,h:44,once:false,act:()=>barca13(i)})),
  {id:'olaso13',tool:'mano',x:62,y:300,r:50,once:false,act:()=>conOlaso13(async()=>{const f=d13();
    if(!f.olaso||!hasP('olaso13')){f.olaso=1;save();
      await talk('Olaso','(Sale de la caseta abrochándose el chaquetón.) ¿Se le ha perdido algo, señorita? Esto es el muelle de los socios.');
      await talk('Candela','¿De quién son estas barcas?');
      await talk('Olaso','De quien paga el amarre. Y quién paga y quién sale lo apunta un servidor en el libro de la Comandancia, que no es para enseñárselo a las señoritas.');
      if(hasP('barcas13')){await talk('Candela','¿Y por qué tienen el cabo nuevo?');await talk('Olaso','El club cambió los cabos de los socios el sábado. Seguridad. ¿Algún problema?')}
      await talk('Un chaval','(Llega corriendo.) ¡Don Ernesto! Que dice el del casino que esta noche le guarda la silla en el reservado… ¡y que traiga lo que debe!');
      await talk('Olaso','(Se pone rojo hasta las orejas.) ¡Largo de aquí, mocoso! (A nosotros.) Y ustedes también. Buenos días.');
      persona('Olaso','Don Ernesto Olaso, capitán del puerto. Lleva el libro de salidas de la Comandancia y no lo enseña. Juega en el reservado del casino y debe dinero.');
      await pista('olaso13','El capitán del puerto','Don Ernesto Olaso, capitán del puerto, apunta en el libro de la Comandancia quién sale y quién entra. No lo enseña. Esta noche juega en el reservado del casino, y debe dinero.');return}
    await talk('Olaso','Buenos días, he dicho.')})},
 ],
 enter:async()=>{nar('Seis barcas amarradas en fila, cada una con su farol y su cabo hasta el noray. En la caseta de la capitanía hay luz.<br><br><i>Con la lupa se ven el casco, el nombre y el cabo de cada barca.</i>');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Esperar a la noche';
   b.onclick=()=>run(async()=>{const f=d13(),v=f.vistas||[];
     if(!hasP('barcas13')&&v.length>=6){await barcasFin13()}
     if(!hasP('barcas13')){const faltan=BARCAS13.filter((x,i)=>!v.includes(i)).map(x=>'la «'+x[0]+'»');
       await bubble('(Todavía no. Me faltan por mirar con la lupa: '+faltan.join(', ').replace(/, ([^,]*)$/,' y $1')+'.)',4600);return}
     if(!hasP('olaso13')){await bubble('(Antes quiero hablar con el de la caseta.)');return}
     narPaso('Por la noche, el casino. El crupier de la otra vez nos reconoce y, por una propina de Aitor, nos abre la puerta del reservado.');await sleep(5000);goScene(2)});a.appendChild(b)}},

// ===== El reservado del casino =====
{svg:SVG.reservado13,dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>EL RESERVADO DEL CASINO',
 spots:[
  {id:'inigo13',tool:'mano',x:56,y:360,r:60,once:false,act:async()=>{const f=d13();
    if(f.inigo){await talk('Íñigo Arrieta','Ya se lo he dicho. Vaya a El Monte y pregunte.');endTalk();return}
    await talk('Íñigo Arrieta','(Apoyado en la pared, con un pitillo.) Vaya. La argentina. ¿Viene a meterme otra vez en el calabozo? Ibarra ya tiene a su farero.');
    await talk('Candela','Usted se llevó el coche de su padre la noche del 30, solo, de una a cuatro.');
    await talk('Íñigo Arrieta','¿Y qué? ¿Tiene algo que lo demuestre?');
    for(;;){const c=await choose('Candela','(¿Qué le enseño?)',['La camisa ensangrentada','La libreta de Tomás y el mapa','La nota de Anselmo']);
      if(c===1){await talk('Íñigo Arrieta','(Mira los kilómetros. Se le cae la ceniza del pitillo.) Trece… (Baja la voz.) Está bien. Fui a El Monte. A la casa de empeños de Zubeldia.');
        await talk('Íñigo Arrieta','Empeñé las joyas de mi madre. Las de la abuela. Para pagarle a ese (señala a Olaso con la barbilla). Serían las dos y pico. Pregúntele al prestamista. Y ni una palabra a mi madre.');break}
      await talk('Íñigo Arrieta',c===0?'La camisa es de la pelea de El Ancla, eso ya lo sabe hasta Ibarra.':'¿Y qué tengo yo que ver con el farero?');await talk('Candela','(Piensa. Lo que le delata es el coche.)')}
    endTalk();f.inigo=1;save();
    persona('Íñigo Arrieta','Confiesa que la noche del 30 fue con el coche a El Monte: empeñó las joyas de su madre en la casa de empeños de Zubeldia, hacia las dos, para pagar a Olaso.');
    await pista('inigo13','Lo que confiesa Íñigo','Íñigo confiesa que la noche del 30 fue con el coche a El Monte, a la casa de empeños de Zubeldia, y empeñó las joyas de su madre hacia las dos, para pagar una deuda a Olaso. Hay que comprobarlo con el prestamista.')}},
  {id:'olasoJ13',tool:'mano',x:236,y:380,r:60,once:false,act:async()=>{const f=d13();
    if(f.cartas){await talk('Olaso','Ya le he dicho lo que le iba a decir. Ni una palabra más.');endTalk();return}
    await talk('Olaso','(Sin levantar la vista de las cartas.) La señorita del muelle. Esta noche voy perdiendo, así que no me dé la lata.');
    await talk('Candela','Le propongo un juego. Si acierto, me contesta una pregunta.');
    await talk('Olaso','(Le brillan los ojos.) ¿Una apuesta? Eso es otra cosa. El crupier nos enseña cuatro cartas, una para cada uno, y nos las guardamos. Usted me dice cuál tiene cada uno. Si falla, me paga una ronda. Si acierta… pregunte.');endTalk();
    await cartas13();
    await talk('Olaso','(Tira las cartas sobre el tapete.) Tiene usted memoria de usurero. Pregunte, venga.');
    await talk('Candela','¿De quién son la «Itsaso», la «Esperanza» y la «Gaviota»?');
    await talk('Olaso','(Se echa hacia atrás. El chaquetón se le abre un poco.) La «Itsaso» es mía. La «Esperanza» era de Don Julián, que en paz descanse. ¿Y la «Gaviota»?… Eso ya son dos preguntas, señorita. Un capitán del puerto no canta.');
    endTalk();f.cartas=1;save();
    persona('Olaso','La «Itsaso» es suya. La «Esperanza» era de Don Julián. No quiere decir de quién es la «Gaviota».');
    await pista('duenos13','Los dueños de las barcas','Según Olaso: la «Itsaso» es suya y la «Esperanza» era de Don Julián. De quién es la «Gaviota», no lo quiere decir.')}},
  {id:'pistola13',tool:'lupa',x:244,y:390,w:50,h:40,when:()=>!!d13().cartas,act:async()=>{
    await bubble('Bajo el chaquetón abierto de Olaso asoma la culata de una pistola. Un capitán del puerto armado… en una partida de cartas.',5200);
    await pista('pistola13','La pistola de Olaso','Olaso lleva una pistola bajo el chaquetón, incluso jugando a las cartas.')}},
 ],
 enter:async()=>{nar('El reservado: humo, tapete verde y una lámpara baja. Olaso juega contra un caballero con puro; el crupier reparte. Apoyado junto a la puerta, fumando y mirando a nadie, Íñigo Arrieta.<br><br>Aitor se queda cerca de él, sin quitarle ojo.');
   casa13()},
 check:()=>casa13()},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Aitor ha salido de ronda. Laika y Eki duermen junto al fogón.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===13).length}.<br>Dos barcas blancas y verdes con hilo rojo: una de Olaso y otra de Don Julián. Y la «Gaviota», blanca, sin farol, de alguien a quien Olaso no quiere nombrar.`);
   await sleep(5000);narAdd('Y Olaso juega, debe y lleva pistola.<br><br>Íñigo dice que a las dos estaba empeñando las joyas de su madre en El Monte. Mañana, a la casa de empeños.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 13 resuelto. Dos barcas con dueño… y una sin farol.')})}},
];
FACES['Olaso']=FACE_OLASO;
