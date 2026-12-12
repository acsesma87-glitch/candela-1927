// ---------- Día 17: lo que no dijo el muerto ----------
const d17=()=>D(17).flags;
async function cuerpo17(){if(!(hasP('pinchazo17')&&hasP('unas17')))return;
  await sleep(600);
  await talk('Aitor','(En voz muy baja.) Un muerto no sangra, Candela. Cuando cayó a las rocas… ya estaba muerto.');
  await talk('Candela','Un pinchazo detrás de la oreja. Las uñas azules. Esto es una aguja. ¿Y cómo no lo vio el doctor?');
  await talk('Aitor','De noche, con lluvia, con medio puerto mirando… Un pinchazo detrás de la oreja, bajo el pelo. Yo tampoco lo habría visto.');endTalk();
  await pista('antes17','Murió antes de caer','En el cuerpo de Julián: un pinchazo de aguja detrás de la oreja, heridas de la caída sin una gota de sangre y las uñas azuladas. Murió antes de caer a las rocas. Lo pincharon.')}

DAYS[17]=[
// ===== Periódico =====
{svg:SVG.periodico17,dark:0,tools:['mano','linterna','lupa'],cartel:'SÁBADO<br>17 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p17robo',tool:'lupa',x:243,y:250,w:280,h:110,act:async()=>{await bubble('Un robo en el dispensario del doctor Salazar. Y él no le da importancia…',4000)}},
 ],
 enter:async()=>{nar('Sábado. Esta madrugada, Juanito nos espera en el cementerio. Ayer Juanito me lo dijo: a Julián lo amortajó él, y no le cuadraba. «Si el comisario no quiere mirar, que mire la señorita».<br><br><i>Nadie ha mirado de verdad el cuerpo de Julián.</i>');
   narBtn('Ir al cementerio',async()=>{narPaso('A las cinco, en el cementerio de nichos, a oscuras. Juanito saca el ataúd de Julián, le quita la tapa, nos deja una vela y se va a la puerta: «Yo no he visto nada».');await sleep(5200);goScene(1)})}},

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
      await talk('Dr. Salazar','(Se seca las manos con calma.) Señorita. Qué madrugadora. ¿Viene por el robo? Medio Altamar ha venido a preguntar.');
      await talk('Dr. Salazar','(Señala la ventana con la cabeza.) Forzaron el cierre y se llevaron cuatro cajas de morfina. Ya se lo dije a Ibarra. Contrabandistas: en los muelles se vende a precio de oro.');
      await talk('Candela','¿Lleva usted un registro de la morfina?');
      await talk('Dr. Salazar','Por supuesto, señorita. Ahí lo tiene, en el mostrador. Ya verá que está todo en orden.');endTalk();return}
    if(hasP('libro17')&&!f.enfermo){f.enfermo=1;save();
      await talk('Candela','Dos ampollas, el 30. «J. A.» Y alguien arrancó la página.');
      await talk('Dr. Salazar','(Se le endurece la cara un instante. Luego suspira.) Ay, señorita… Está bien. Don Julián estaba enfermo. Muy enfermo: un tumor. Le quedaban meses.');
      await talk('Dr. Salazar','Yo le ponía la morfina para el dolor. Nadie debía saberlo, ni su familia: así me lo pidió. La página la arranqué yo, por respeto a un muerto. (Baja la voz.) Usted haría lo mismo.');endTalk();
      persona('Dr. Salazar','Dice que Julián tenía un tumor y le quedaban meses; él le ponía morfina para el dolor, en secreto. Admite que arrancó la página del 30 del registro, «por respeto». Le robaron cuatro cajas de morfina.');
      persona('Don Julián Arrieta','Según el doctor, estaba muy enfermo (un tumor) y tomaba morfina para el dolor. La noche del 30 recibió dos ampollas.');
      await pista('enfermo17','Julián estaba enfermo','El doctor Salazar confiesa que Julián tenía un tumor y le quedaban meses: le ponía morfina para el dolor, en secreto. Dice que arrancó la página del registro «por respeto a un muerto». Y que a él le robaron cuatro cajas de morfina.');return}
    await talk('Dr. Salazar','Si me disculpa, tengo consulta. Los vivos también se ponen malos.');endTalk()}},
  {id:'libro17p',tool:'mano',x:277,y:444,r:30,once:false,act:async()=>{if(!d17().doc){await bubble('(Primero hablaré con el doctor.)',2600);return}goScene(3)}},
 ],
 enter:async()=>{nar('El dispensario del puerto, como el primer día: azulejos blancos, frascos y olor a alcohol. El doctor Salazar se lava las manos en la pila.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!hasP('enfermo17')){await bubble(hasP('libro17')?'(Antes, que el doctor me explique esas dos ampollas del día 30.)':'(Ese registro de la morfina… quiero verlo.)',3000);return}
     narPaso('Volvemos a casa sin hablar. Aitor pone agua a calentar. Hoy toca pensar en voz alta.');await sleep(4500);goScene(4)});a.appendChild(b)}},

// ===== El registro de la morfina (frotar con el lápiz) =====
{svg:SVG.libro17,dark:0,tools:['mano'],
 spots:[
  {id:'libro17',tool:'pencil',el:'lapiz',x:610,y:285,r:90,tip:[646,338],area:[190,200,360,100],zona:[204,210,330,80],need:.5,act:async()=>{
    await pista('libro17','La página arrancada','En el registro de morfina del dispensario falta la página del 30. Calcada con lápiz en la hoja de debajo: «29-XI · 1 ampolla · J. A. · dolor» y «30-XI · 2 ampollas · J. A. · dolor». J. A.: Julián Arrieta.');
    if(D(17).scene===3){nar('«J. A.» Julián Arrieta. Dos ampollas la noche que murió. Habrá que preguntarle al doctor.');narBtn('Devolver el registro',()=>goScene(2))}}},
 ],
 enter:async()=>{if(found('libro17')){rubSet(1);nar('«30-XI · 2 ampollas · J. A. · dolor».')}else nar('El registro de la morfina. La página del 30 está arrancada, pero el que escribió apretaba la pluma.<br><br><i>Coge el lápiz y frota la hoja.</i>');
   narBtn('Devolver el registro',()=>goScene(2))}},

// ===== En casa: atar cabos =====
{svg:SVG.cocinaMesa,dark:.05,laikaHome:560,ekiHome:150,cartel:'ALTAMAR<br>CASA DEL SERENO',
 enter:async()=>{const f=d17();
   if(!f.cabos){await sleep(800);
     await talk('Aitor','A ver si lo entiendo. A Julián le pincharon detrás de la oreja. Y la noche que murió le dieron dos ampollas de morfina.');
     for(;;){const c=await choose(null,null,['Se la puso él, para acabar antes','Se la pusieron para matarle','Fue el doctor, por error']);
       if(c===1){await talk('Aitor','Detrás de la oreja, bajo el pelo, donde nadie mira. Uno no se pincha ahí solo. Y luego lo tiraron a las rocas para que pareciera una caída. Eso no es un error ni una pena: es un plan.');break}
       await talk('Aitor',c===0?'¿Y luego se tiró él solo a las rocas, ya muerto? No, Candela.':'¿Y el doctor lo tira luego a las rocas? Si fuera un error, habría avisado.');await talk('Aitor','Piénsalo otra vez.')}
     await talk('Aitor','Y en el libro de envíos de Julián, la noche del 30: «entrega de M.». ¿M. de qué… o de quién?');
     await talk('Candela','¿De Mateo? Él cargaba las cajas de Julián. Y le amenazó. Y el nudo…');
     await talk('Aitor','(Se queda callado.) Puede. O puede que M. no sea quien pensamos.');endTalk();
     f.cabos=1;save();await pista('cabos17','Atando cabos con Aitor','A Julián lo mataron con una inyección detrás de la oreja y lo tiraron a las rocas para que pareciera una caída: un plan. ¿Y la «entrega de M.» de la noche del 30? ¿M. de Mateo, el que cargaba las cajas de Julián? Puede… o puede que no.')}
   nar('La noche cae sobre Altamar. Aitor no sale de ronda: dice que hoy no tiene cuerpo.');narBtn('Irse a dormir',()=>goScene(5))}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón. Aitor, despierto, mira el techo.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===17).length}.<br>Julián no se cayó ni se tiró: lo pincharon y lo dejaron en las rocas. Y estaba enfermo. Iba a morir de todas formas.`);
   await sleep(5000);narAdd('¿Por qué matar a un hombre al que le quedaban meses? Solo si esos meses eran demasiados para alguien.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 17 resuelto. No fue una caída.')})}},
];

