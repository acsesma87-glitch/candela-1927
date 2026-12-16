// ---------- Día 17: lo que no dijo el muerto ----------
function abrirBtn17(){if([...document.querySelectorAll('#acts button')].some(b=>b.textContent==='Abrir el nicho'))return;
  narBtn('Abrir el nicho',()=>run(async()=>{const f=d17();
    for(let k=0;k<3;k++){AU.sfx('golpe',.5);shake();await sleep(650)}
    AU.sfx('arrastre');allSel('.lap17',g=>g.style.display='none');allSel('.hueco17',g=>g.style.display='');f.abierto=1;save();
    await bubble('La lápida cede. Juanito la apoya en el suelo, con cuidado, como si pesara más de lo que pesa.',3600);
    narPaso('Entre Aitor y Juanito sacan el ataúd y lo dejan en el suelo. Juanito le quita la tapa, nos deja una vela y se va hacia la puerta: «Yo no he visto nada».');await sleep(5200);goScene(1)}))}
const d17=()=>D(17).flags;
async function cuerpo17(){if(!(hasP('pinchazo17')&&hasP('unas17')))return;
  await sleep(600);
  await talk('Aitor','(En voz muy baja.) Un muerto no sangra, Candela. Cuando cayó a las rocas… ya estaba muerto.');
  await talk('Candela','Un pinchazo detrás de la oreja. Las uñas azules. Esto es una aguja. ¿Y cómo no lo vio el doctor?');
  await talk('Aitor','De noche, con lluvia, con medio puerto mirando… Un pinchazo detrás de la oreja, bajo el pelo. Yo tampoco lo habría visto.');endTalk();
  await pista('antes17','Murió antes de caer','En el cuerpo de Julián: un pinchazo de aguja detrás de la oreja, heridas de la caída sin una gota de sangre y las uñas azuladas. Murió antes de caer a las rocas. Lo pincharon.')}

// --- el interrogatorio: el doctor va poniendo excusas y Candela le contradice con lo que tiene en la libreta ---
const OPS17=['El frasquito de la despensa','La ficha médica de Don Julián','El registro de morfina: la entrada del 29','El impermeable del doctor','El reloj parado a las 4:45','No decir nada… todavía'];
const PASOS17=[
 {dice:'(Mira el registro sin tocarlo.) ¿La hoja del 30? La arranqué yo. Se me cayó el tintero encima y quedó hecha un asco. Nada más.',ok:0,
  bien:'En la despensa del palacete había un frasquito suyo: «Sr. Arrieta. Una cucharada si hay dolor. R. S.». Usted le llevaba medicinas a casa.'},
 {dice:'(Deja de secarse las manos.) Le llevaba lo que se le lleva a un paciente. Jarabe para la tos, nada más.',ok:1,
  bien:'En su cajón secreto estaba la ficha de Don Julián: un tumor de estómago, meses de vida. Para eso no se da jarabe, doctor.'},
 {dice:'(Alza la barbilla.) ¿Morfina? A Don Julián, jamás. Soy médico, no boticario de contrabandistas.',ok:2,
  bien:'Aquí está, de su puño y letra: «29-XI · 1 ampolla · J. A. · dolor». El día antes de morir.'},
];
const MAL17=['Un frasquito… ¿Y qué? Ahora no hablábamos de eso, señorita.','No sé qué tiene que ver eso con lo que le digo.','Eso no viene a cuento ahora.','¿Mi impermeable? Llovía, señorita. Como todas las noches de este invierno.','¿Un reloj parado? Será que nadie le dio cuerda.'];
async function interroga17(){const f=d17();f.paso=f.paso||0;
  if(!f.inter){f.inter=1;save();await talk('Candela','Al registro de la morfina le falta una hoja, doctor. La del 30.')}
  while(f.paso<PASOS17.length){const P=PASOS17[f.paso];await talk('Dr. Salazar',P.dice);
    const c=await choose('Candela','(¿Con qué le contradigo?)',OPS17);
    if(c===5){await talk('Candela','(Mejor no apretarle todavía.)');endTalk();return}
    if(c!==P.ok){await talk('Dr. Salazar',MAL17[c]);await talk('Candela','(Con eso no le he pillado. Tendré que pensarlo mejor.)');endTalk();return}
    await talk('Candela',P.bien);f.paso++;save()}
  f.enfermo=1;save();
  await talk('Dr. Salazar','(Se sienta despacio. Se quita las gafas.) …Está bien. Sí. El 29, una. El 30, dos. Me las pidió él: el dolor no le dejaba ni respirar.');
  await talk('Dr. Salazar','Tenía un tumor. Le quedaban meses, y no quería que su familia lo supiera. Arranqué la hoja porque un médico que le da morfina a un amigo para que aguante… no queda bien en ningún registro. (Baja la voz.) Usted haría lo mismo.');endTalk();
  persona('Dr. Salazar','Acaba confesando que Julián tenía un tumor y que le daba morfina para el dolor, en secreto: una ampolla el 29 y dos el 30. Arrancó la hoja del 30 del registro «porque no queda bien».');
  persona('Don Julián Arrieta','Según el doctor, estaba muy enfermo (un tumor) y tomaba morfina para el dolor. La noche del 30 recibió dos ampollas.');
  await pista('enfermo17','Julián estaba enfermo','El doctor Salazar acaba confesando que Julián tenía un tumor y le quedaban meses: le daba morfina para el dolor, en secreto. Una ampolla el 29 y dos el 30. Arrancó la hoja del registro «porque no queda bien».')}

DAYS[17]=[
// ===== Periódico =====
{svg:SVG.periodico17,dark:0,tools:['mano','linterna','lupa'],cartel:'SÁBADO<br>17 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p17robo',tool:'lupa',x:243,y:250,w:280,h:110,act:async()=>{await bubble('Guirnaldas y bailes de Nochebuena. En el muelle, con la huelga, pocas ganas de fiesta.',4000)}},
 ],
 enter:async()=>{nar('Sábado. Esta madrugada, Juanito nos espera en el cementerio. Ayer Juanito me lo dijo: a Julián lo amortajó él, y no le cuadraba. «Si el comisario no quiere mirar, que mire la señorita».<br><br><i>Nadie ha mirado de verdad el cuerpo de Julián.</i>');
   narBtn('Ir al cementerio',async()=>{narPaso('A las cinco, todavía de noche, subimos al cementerio. Juanito nos espera en la puerta con su farol, y nos lleva sin decir nada hasta la pared de los nichos.');await sleep(4600);goScene(6)})}},

// ===== El nicho, a la luz de la vela =====
{svg:SVG.nicho17,salida:{btn:['Dejarlo descansar'],need:['pinchazo17','unas17','antes17']},dark:0,tools:['linterna'],cartel:'ALTAMAR<br>EL NICHO DE DON JULIÁN',
 spots:[
  {id:'pinchazo17',tool:'linterna',x:154,y:368,w:44,h:56,act:async()=>{await bubble('Detrás de la oreja, bajo el pelo: un puntito oscuro. Un pinchazo de aguja. Y la herida de la frente, de la caída… está limpia, ni una gota de sangre. Igual que el arañazo de la mano.',5600);
    await pista('pinchazo17','El pinchazo y las heridas sin sangre','Detrás de la oreja izquierda de Julián, bajo el pelo, un pinchazo de aguja. Y las heridas de la caída, en la frente y en la mano, no sangraron: los muertos no sangran.');await cuerpo17()}},
  {id:'unas17',tool:'linterna',x:450,y:356,w:30,h:26,act:async()=>{await bubble('Las uñas… azuladas. Como los labios de quien se ahoga. Pero Julián no se ahogó.',4200);
    await pista('unas17','Las uñas azules','Las uñas de Julián están azuladas, como de alguien que se quedó sin aire.');await cuerpo17()}},
 ],
 enter:async()=>{setTool('linterna',1);nar('Oscuridad. Solo la llama de la vela. En el suelo, la lápida: «Julián Arrieta». En el ataúd, él, con su traje de los domingos y las manos cruzadas sobre el pecho. Huele a cera y a tierra.<br><br><i>Acerca la vela y mira con calma.</i>');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Dejarlo descansar';
   b.onclick=()=>run(async()=>{if(!hasP('antes17')){await bubble('(Todavía no. Este cuerpo tiene algo que contar.)',3000);return}
     narPaso('Juanito vuelve a cerrar el nicho sin preguntar. Amanece. Desde el cementerio se ve, abajo, el dispensario del puerto con la luz encendida.');await sleep(5000);goScene(2)});a.appendChild(b)}},

// ===== El dispensario =====
{svg:SVG.dispensario17,salida:{btn:['Volver a casa'],need:['enfermo17','libro17']},
 ekiSpots:[
  {who:'Dr. Salazar',x:430,y:360,act:async()=>{await bubble('Eki da dos pasos hacia el doctor, olfatea el aire… y se vuelve a mis pies. Como la otra vez.',4200);ekiLog('Dr. Salazar','NO se acerca. Huele a éter (es médico).')}},
 ],dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>EL DISPENSARIO DEL PUERTO',
 spots:[
  {id:'salazar17',tool:'mano',x:430,y:360,r:70,once:false,act:async()=>{const f=d17();
    if(!f.doc){f.doc=1;save();
      await talk('Dr. Salazar','(Se seca las manos con calma.) Señorita. Qué madrugadora. ¿Le duele algo, o viene a hacerme preguntas otra vez?');
      await talk('Candela','¿Lleva usted un registro de la morfina?');
      await talk('Dr. Salazar','Por supuesto, señorita. Ahí lo tiene, en el mostrador. Ya verá que está todo en orden.');endTalk();return}
    if(hasP('libro17')&&!f.enfermo){await interroga17();return}
    await talk('Dr. Salazar','Si me disculpa, tengo consulta. Los vivos también se ponen malos.');endTalk()}},
  {id:'libro17p',tool:'mano',x:277,y:444,r:30,once:false,act:async()=>{if(!d17().doc){await bubble('(Primero hablaré con el doctor.)',2600);return}goScene(3)}},
 ],
 enter:async()=>{nar('El dispensario del puerto, como el primer día: azulejos blancos, frascos y olor a alcohol. El doctor Salazar se lava las manos en la pila.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!hasP('enfermo17')){await bubble(hasP('libro17')?'(Antes, que el doctor me explique por qué falta la hoja del 30.)':'(Ese registro de la morfina… quiero verlo.)',3000);return}
     narPaso('Volvemos a casa sin hablar. Aitor pone agua a calentar. Hoy toca pensar en voz alta.');await sleep(4500);goScene(4)});a.appendChild(b)}},

// ===== El registro de la morfina (frotar con el lápiz) =====
{svg:SVG.libro17,dark:0,tools:['mano'],
 enter:async()=>{nar('El registro de la morfina. Se lee bien hasta el 29. La hoja del 30 está arrancada: solo queda el borde roto junto al lomo.');
   if(!hasP('libro17')){await sleep(700);await bubble('«29-XI · 1 ampolla · J. A. · dolor». J. A.: Julián Arrieta. El día antes de morir. Y la hoja siguiente, la del 30, arrancada.',5200);
     await pista('libro17','La hoja arrancada','En el registro de morfina del dispensario falta la hoja del 30, arrancada. En la anterior: «29-XI · 1 ampolla · J. A. · dolor». J. A.: Julián Arrieta.')}
   narBtn('Devolver el registro',()=>goScene(2))}},

// ===== En casa: atar cabos =====
{svg:SVG.cocinaMesa,dark:.05,laikaHome:560,ekiHome:150,cartel:'ALTAMAR<br>CASA DEL SERENO',
 enter:async()=>{const f=d17();
   if(!f.cabos){await sleep(800);
     await talk('Aitor','A ver si lo entiendo. A Julián le pincharon detrás de la oreja. Y la noche que murió le dieron dos ampollas de morfina.');
     for(;;){const c=await choose(null,null,['Se la puso él, para acabar antes','Se la pusieron para matarle','Fue el doctor, por error']);
       if(c===1){await talk('Aitor','Detrás de la oreja, bajo el pelo, donde nadie mira. Uno no se pincha ahí solo. Y luego lo tiraron a las rocas para que pareciera una caída. Eso no es un error ni una pena: es un plan.');break}
       await talk('Aitor',c===0?'¿Y luego se tiró él solo a las rocas, ya muerto? No, Candela.':'¿Y el doctor lo tira luego a las rocas? Si fuera un error, habría avisado.');await talk('Aitor','Piénsalo otra vez.')}
     await talk('Aitor','Y en el libro de envíos de la conservera, la noche del 30: «entrega de M.». ¿M. de qué… o de quién?');
     await talk('Candela','¿De Mateo? Él cargaba las cajas de Julián. Y le amenazó. Y el nudo…');
     await talk('Aitor','(Se queda callado.) Puede. O puede que M. no sea quien pensamos.');endTalk();
     f.cabos=1;save();await pista('cabos17','Atando cabos con Aitor','A Julián lo mataron con una inyección detrás de la oreja y lo tiraron a las rocas para que pareciera una caída: un plan. ¿Y la «entrega de M.» de la noche del 30? ¿M. de Mateo, el que cargaba las cajas de Julián? Puede… o puede que no.')}
   nar('La noche cae sobre Altamar. Aitor no sale de ronda: dice que hoy no tiene cuerpo.');narBtn('Irse a dormir',()=>goScene(5))}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón. Aitor, despierto, mira el techo.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===17).length}.<br>Julián no se cayó ni se tiró: lo pincharon y lo dejaron en las rocas. Y estaba enfermo. Iba a morir de todas formas.`);
   await sleep(5000);narAdd('¿Por qué matar a un hombre al que le quedaban meses? Solo si esos meses eran demasiados para alguien.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 17 resuelto. No fue una caída.')})}},

// ===== Los nichos, con Juanito, antes de abrir =====
{svg:SVG.nichos17,pre:()=>{if(d17().abierto){allSel('.lap17',g=>g.style.display='none');allSel('.hueco17',g=>g.style.display='')}},dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>LOS NICHOS DEL CEMENTERIO',
 spots:[
  {id:'junta17',tool:'lupa',x:519,y:223,w:110,h:96,when:()=>!d17().abierto,act:async()=>{await bubble('La junta de la lápida de Julián: el cemento todavía está claro, sin coger color. Las de al lado están negras de años.',4200)}},
  {id:'juanito17',tool:'mano',x:610,y:360,r:60,once:false,act:async()=>{const f=d17();
    if(f.juanito){await talk('Juanito','Cuando usted diga, señorita.');endTalk();return}
    await talk('Juanito','(Levanta el farol hacia la lápida.) Aquí lo tienen. Fíjese en la junta: el cemento aún está tierno, que no hace ni tres semanas. Lo saco sin romper nada y lo vuelvo a cerrar, y nadie se entera.');
    await talk('Candela','Juanito… ¿por qué se arriesga? Si le pillan, se queda sin trabajo. O algo peor.');
    await talk('Juanito','(Se queda un rato callado.) Cuando el mar se me llevó al chico, en la galerna del diecinueve, nadie en este pueblo me dio un duro. Don Julián me pagó el entierro, y la caja buena. Sin decírselo a nadie. Eso no se olvida, señorita.');
    await talk('Juanito','Y a este hombre no lo mató el mar. Cuarenta años sacando ahogados de esas rocas: llegan hinchados, con arena en la boca y las uñas rotas de agarrarse a algo. Don Julián llegó entero, sin una gota de agua dentro y con las uñas limpias. Ahogarse, no se ahogó.');
    await talk('Aitor','Y si no se ahogó…');
    await talk('Juanito','…alguien lo dejó en las rocas. Eso es lo que quiero saber. Y como el comisario no quiere saberlo… (Coge el cincel y el mazo.) Apártense un poco.');endTalk();
    f.juanito=1;save();
    persona('Juanito','El sepulturero. Don Julián le pagó el entierro de su hijo, ahogado en la galerna de 1919. Está seguro de que Julián no se ahogó: llegó sin agua dentro y con las uñas limpias.');
    abrirBtn17()}},
 ],
 enter:async()=>{const f=d17();
   if(f.abierto){narBtn('Mirar el cuerpo',()=>goScene(1));return}
   nar('La pared de los nichos, a la luz de dos faroles. Huele a tierra mojada y a flores viejas. Juanito se para delante de una lápida con el nombre de Julián.');
   if(f.juanito)abrirBtn17()}},
];

