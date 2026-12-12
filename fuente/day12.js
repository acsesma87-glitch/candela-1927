// ---------- Día 12: caso cerrado ----------
const d12=()=>D(12).flags;
// Candela mira al cadáver; cuando habla con la policía se gira hacia ellos
function mira12(m){allSel('.cMira',g=>g.style.display=g.dataset.m===m?'':'none')}
async function conPolicia12(fn){mira12('izq');try{await fn()}finally{endTalk();mira12('der')}}

// --- la leñera: apartar troncos hasta dar con la lata ---
const LENA12=[[250,250,34],[318,246,32],[384,250,34],[452,246,33],[520,250,34],[282,306,33],[350,306,34],[418,304,33],[486,306,34],[554,304,32],[250,362,34],[318,362,33],[386,364,34],[454,362,33],[522,364,34],[590,360,32]];
const TAPA12=[2,3,6,7,8,12,13]; // los troncos que tapan la lata
function lenaPinta(){const q=d12().quitados||[];q.forEach(i=>allSel(`.tronco[data-i="${i}"]`,g=>{g.style.opacity=0;g.style.pointerEvents='none'}))}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.lenera12||busy||tool!=='mano')return;const f=d12();f.quitados=f.quitados||[];const[x,y]=rel(e);
  for(let i=LENA12.length-1;i>=0;i--){const[cx,cy,r]=LENA12[i];if(f.quitados.includes(i))continue;if(Math.hypot(x-cx,y-cy)<r){
    f.quitados.push(i);save();AU.sfx('arrastre');allSel(`.tronco[data-i="${i}"]`,g=>{g.style.transform=`translateY(14px)`});lenaPinta();e.stopPropagation();
    if(TAPA12.every(k=>f.quitados.includes(k))&&!f.lataVista){f.lataVista=1;save();bubble('Detrás de la leña… una lata de tabaco. Escondida a conciencia.')}
    return}}},true);
async function lata12(){const f=d12();if(!TAPA12.every(k=>(f.quitados||[]).includes(k))){await bubble('Hay demasiada leña delante. Tendré que apartar troncos.');return}
  AU.sfx('papel');
  await docShow('<div style="font-family:Georgia;font-style:italic;font-size:19px;line-height:1.6;color:#2a2a4a;text-align:left">Si me pasa algo, que no se lo crean.<br><br>La barca del farol verde amarra en el muelle chico. Casco blanco y verde. La vi volver la noche del 30, a las dos y cuarto.<br><br>Mañana bajo a las rocas.<br><br><span style="float:right">Anselmo</span></div>');
  await pista('lenera12','La nota escondida de Anselmo','En una lata de tabaco, escondida detrás de la leña, de puño y letra de Anselmo: «Si me pasa algo, que no se lo crean. La barca del farol verde amarra en el muelle chico. Casco blanco y verde. La vi volver la noche del 30, a las dos y cuarto. Mañana bajo a las rocas».');
  persona('Anselmo','Apareció ahorcado en el faro, con una nota a máquina. Antes había escondido otra, a mano: la barca del farol verde amarra en el muelle chico, casco blanco y verde; volvió la noche del 30 a las 2:15.')}

function faroBtn12(){nar('Ibarra da vueltas al sombrero entre las manos, con prisa por irse. Aitor no aparta los ojos de la escalera.<br><br><i>Esta tarde, a las 14:50, bajamar.</i>');
  const a=$('#acts');a.innerHTML='';const b=document.createElement('button');b.className='go';b.textContent='Bajar a las rocas con la bajamar';
  b.onclick=()=>run(async()=>{if(!(hasP('nota12')&&hasP('nudo12')&&hasP('lenera12'))){await bubble('(Todavía no. Aquí hay algo que no encaja y aún no sé qué es.)');return}
    narPaso('A las tres menos diez el mar se ha retirado. Bajamos por las rocas resbaladizas, justo donde Anselmo quería bajar esta mañana.');await sleep(5000);goScene(4)});a.appendChild(b)}

DAYS[12]=[
// ===== Periódico =====
{svg:SVG.periodico12,dark:0,tools:['mano','linterna','lupa'],cartel:'LUNES<br>12 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p12nota',tool:'lupa',x:243,y:250,w:280,h:110,act:async()=>{await bubble('«No puedo vivir con esta culpa.» Ayer, Anselmo quería bajar a las rocas a buscar una prueba. Los culpables no buscan pruebas.',5200)}},
  {id:'p12breve',tool:'lupa',x:539,y:432,w:280,h:44,act:async()=>{await bubble('Doña Puri cambia de opinión con la marea. Ibarra, con la prensa.',3600)}},
 ],
 enter:async()=>{nar('Lunes. Aitor ha vuelto de la ronda con el periódico en la mano y la cara blanca. No dice nada: me lo deja abierto encima de la mesa.<br><br>ME VIGILAN.');
   narBtn('Ir al faro',async()=>{narPaso('Corremos por el camino del faro. En la puerta hay un guardia, y dentro, la voz de Ibarra.');await sleep(5000);goScene(1)})}},

// ===== El faro, esa mañana =====
{svg:SVG.faro12,salida:{btn:['Bajar a las rocas con la bajamar'],need:['lenera12','nota12','nudo12','pagina12']},
 ekiSpots:[
  {who:'Comisario Ibarra',x:190,y:380,act:async()=>{await bubble('Eki va hacia Ibarra moviendo el rabo. Ibarra da un paso atrás: «¡Quite ese chucho de mi escena!». Eki vuelve muy digna.',4400);ekiLog('Comisario Ibarra','no le gustan los perros: «¡Quite ese chucho!».')}},
 ],dark:.05,tools:['mano','linterna','lupa','laika','eki'],cartel:'ALTAMAR<br>EL FARO, AL ALBA',
 laika:()=>({x:548,act:async()=>{await bubble('Laika se va derecha a la puertecilla de la leñera y rasca la madera, gimiendo.',4200);d12().olfato=1;save()}}),
 spots:[
  {id:'ibarra12',tool:'mano',x:190,y:380,r:70,once:false,act:()=>conPolicia12(async()=>{const f=d12();
    if(!f.ibarra){f.ibarra=1;save();
      await talk('Comisario Ibarra','Señorita. Cómo no. ¿Viene a ver el final de su novela? Pues aquí lo tiene.');
      await talk('Comisario Ibarra','(Lee un papel en voz alta.) «No puedo vivir con esta culpa. Yo empujé a Don Julián.» Firmado: Anselmo. Lo empujó, le remordió la conciencia y se colgó. Caso cerrado. El chico de los Arrieta ya está en su casa.');
      await talk('Candela','¿Y por qué iba a empujarle?');
      await talk('Comisario Ibarra','Viejo, solo, medio loco… Un pleito por las rocas, vaya usted a saber. Los muertos no dan explicaciones, señorita. Ni las piden.');return}
    if(hasP('nudo12')&&!f.mateo){f.mateo=1;save();
      await talk('Candela','El nudo de la soga es un as de guía. Un nudo de marinero.');
      await talk('El guardia','(Desde la puerta.) Como los que hace el Rubio, mi comisario. Mateo, el estibador. Los hace con los ojos cerrados.');
      await talk('Comisario Ibarra','Mateo, el que amenazó a Don Julián delante de medio puerto… (Se lo piensa un segundo.) No. El farero era hombre de mar: sabía hacer ese nudo como todos aquí. Caso cerrado. No me líe usted, señorita.');
      persona('Mateo «el Rubio»','La soga de Anselmo tenía un as de guía. El guardia dice que Mateo hace esos nudos con los ojos cerrados.');return}
    await talk('Comisario Ibarra','Caso cerrado, señorita. Vaya usted a casa.')})},
  {id:'nota12',tool:'lupa',x:434,y:365,w:24,h:16,act:async()=>{await bubble('La nota de la culpa… está escrita a máquina. Anselmo lo apuntaba todo a mano, hasta el viento. ¿Y de dónde iba a sacar un farero una máquina de escribir? (Me la guardo en el bolsillo. Ibarra ni se va a enterar.)',6400);
    objeto({id:'notaFaro',i:'📄',t:'La nota del faro',d:'La nota «de culpa» que apareció junto a Anselmo, escrita a máquina. Me la guardé sin que Ibarra se diera cuenta.'});
    await pista('nota12','La nota de «culpa»','La nota que dejó Anselmo («No puedo vivir con esta culpa. Yo empujé a Don Julián») está escrita a máquina. Anselmo lo escribía todo a mano, y en el faro no hay máquina de escribir.')}},
  {id:'nudo12',tool:'lupa',x:742,y:90,w:40,h:70,act:async()=>{await bubble('El nudo de la soga: un as de guía. Un nudo de marinero, de los que no se sueltan.',4200);
    await pista('nudo12','El nudo de la soga','Anselmo apareció colgado con una soga atada con un as de guía, un nudo de marinero.')}},
  {id:'diarioF12',tool:'mano',x:368,y:362,r:34,once:false,act:async()=>goScene(3)},
  {id:'lenera12p',tool:'mano',x:547,y:354,w:70,h:106,once:false,act:async()=>goScene(2)},
 ],
 enter:async()=>{if(d12().ibarra){mira12('der');faroBtn12();return}
   nar('La sala del faro está fría. La estufa sigue encendida, y su resplandor alcanza la escalera de caracol.<br><br>Anselmo cuelga de ella.<br><br>Ibarra lee un papel junto a la mesa. El guardia guarda la puerta. Aitor se queda quieto, mirándolo, sin decir nada.');
   faroBtn12()}},

// ===== La leñera =====
{svg:SVG.lenera12,pre:()=>lenaPinta(),dark:.05,tools:['mano','linterna','lupa'],
 spots:[{id:'lata12',tool:'mano',x:407,y:314,w:70,h:48,once:false,act:lata12}],
 enter:async()=>{lenaPinta();nar('La leñera: un cuarto estrecho que huele a resina y a humedad, con la leña apilada hasta la altura del pecho.<br><br><i>Toca un tronco para apartarlo.</i>');narBtn('Volver a la sala',()=>goScene(1))}},

// ===== El diario, sin la página =====
{svg:SVG.diario12,dark:0,tools:['mano','linterna','lupa'],
 spots:[{id:'pagina12',tool:'lupa',x:410,y:260,w:40,h:340,act:async()=>{await bubble('La página del 30, arrancada. Un tirón seco, con prisa. Quien colgó a Anselmo sabía lo que había escrito… aunque yo lo leí antes.',5400);
   await pista('pagina12','La página arrancada','Del diario del faro han arrancado la página del 30, la que Anselmo escribió con limón. Quien lo mató sabía lo que había apuntado.')}}],
 enter:async()=>{nar('El diario del faro. El 28, el 29… y después, nada. Solo un borde rasgado junto al lomo.');narBtn('Dejar el diario',()=>goScene(1))}},

// ===== Las rocas, con la bajamar =====
{svg:SVG.rocas12,dark:0,tools:['mano','linterna','lupa','laika','eki'],cartel:'ALTAMAR<br>LAS ROCAS DEL FARO, CON LA BAJAMAR',
 laika:()=>({x:640,act:async()=>{await bubble('Laika olfatea el cabo de la roca del fondo y estornuda. Huele a alquitrán… y a pescado.',4200)}}),
 spots:[
  {id:'pintura12',tool:'lupa',x:386,y:346,w:130,h:30,act:async()=>{await bubble('Pintura en la roca: una raya blanca y, debajo, otra verde. Un casco rozando con la marea alta, como dijo Anselmo.',5000);
    await pista('pintura12','La roca rozada','En las rocas del faro, a la altura de la marea alta, una raya de pintura blanca y verde: el casco de una barca rozó allí la noche del 30.')}},
  {id:'cabo12',tool:'lupa',x:640,y:276,w:100,h:50,act:async()=>{await bubble('Un cabo dado vuelta a la roca, con un as de guía. Y el extremo, cortado a cuchillo, limpio. Es alquitranado, con un hilo rojo trenzado dentro: cada barca marca así sus cabos.',6000);
    await pista('cabo12','El cabo cortado','En una roca del fondo, junto al agua, un cabo amarrado con un as de guía (el mismo nudo que la soga de Anselmo) y cortado a cuchillo. Es alquitranado, con un hilo rojo trenzado: la marca de su barca. Alguien amarró aquí la noche del 30 y se fue con prisa.')}},
 ],
 enter:async()=>{nar('Las rocas, al descubierto. Huele a algas y a sal. El faro, arriba, parece mirarnos.<br><br>Aquí quería bajar Anselmo.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!(hasP('pintura12')&&hasP('cabo12'))){await bubble('(Anselmo bajó a buscar algo. Tiene que estar aquí.)');return}
     narPaso('Subimos en silencio. Arriba, alguien ha apagado la luz del faro.');await sleep(4500);goScene(5)});a.appendChild(b)}},

// ===== En casa: atar cabos =====
{svg:SVG.cocinaMesa,dark:.05,laikaHome:560,ekiHome:150,cartel:'ALTAMAR<br>CASA DEL SERENO',
 enter:async()=>{const f=d12();
   if(!f.cabos){nar('Aitor pone agua a calentar y se sienta sin quitarse el capote. Ninguno de los dos tiene hambre.');await sleep(1200);
     await talk('Aitor','Ibarra dice que Anselmo empujó a Don Julián y luego se mató. ¿Tú qué crees?');
     for(;;){const c=await choose(null,null,['Se mató por la culpa','Lo mataron y lo colgaron','No se puede saber']);
       if(c===1){await talk('Aitor','La nota, a máquina. La página del diario, arrancada. Y un hombre que ayer quería bajar a buscar pruebas. Sí: alguien lo calló.');break}
       await talk('Aitor',c===0?'¿Un culpable que esconde una nota diciendo «que no se lo crean»?':'Algo sí se puede. Piensa en la nota y en el diario.');
       await talk('Aitor','Piénsalo otra vez.')}
     await talk('Aitor','¿Y quién? El nudo es de marinero. El guardia lo dijo claro: Mateo los hace con los ojos cerrados.');
     for(;;){const c=await choose(null,null,['Mateo, seguro','Cualquiera que sepa de barcos','Ibarra']);
       if(c===1){await talk('Aitor','Medio puerto sabe hacer un as de guía. Pero sí sabemos una cosa: tiene barca. Blanca y verde, en el muelle chico, con hilo rojo en los cabos. Y volvió a las dos y cuarto.');break}
       await talk('Aitor',c===0?'Mateo amenazó a Don Julián, eso es verdad. Pero un nudo no es una firma.':'¿Ibarra? Ibarra quiere irse a casa, no colgar fareros.');
       await talk('Aitor','Otra vez.')}
     await talk('Candela','Pues mañana, al muelle chico. A contar barcas.');
     await talk('Aitor','Hay veinte barcas blancas y verdes en ese muelle… (Me coge la mano.) Y tú vas a mirarlas todas, ¿verdad? Esta vez voy contigo. Y las perras también.');endTalk();
     f.cabos=1;save();await pista('cabos12','Atando cabos con Aitor','A Anselmo lo mataron y lo colgaron para que pareciera culpa: la nota está a máquina y le arrancaron la página del diario. El nudo es de marinero, pero eso no señala a nadie. Lo que sí sabemos: la barca es blanca y verde, amarra en el muelle chico, lleva hilo rojo en los cabos y volvió a las 2:15.')}
   nar('Fuera llueve. Desde la ventana, el faro está apagado por primera vez en cuarenta años.');narBtn('Irse a dormir',()=>goScene(6))}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Aitor no ha salido de ronda: dice que esta noche no me deja sola. Laika y Eki duermen junto al fogón.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===12).length}.<br>Ibarra tiene otro culpable. Uno que ya no puede defenderse.`);
   await sleep(5000);narAdd('Anselmo quiso bajar a las rocas y no le dejaron.<br><br>Yo sí he bajado.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 12 resuelto. Caso cerrado… para Ibarra.')})}},
];
