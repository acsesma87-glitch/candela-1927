// ---------- Día 14: la casa de empeños ----------
const d14=()=>D(14).flags;
const tieneEspejo14=()=>!!S.objetos.find(o=>o.id==='espejito');
function espejoPinta14(){if(tieneEspejo14())allSel('.espejoEst',g=>g.style.display='none');
  const f=d14();allSel('.reflejo',g=>g.style.opacity=f.reflejo?1:0)}

DAYS[14]=[
// ===== Periódico =====
{svg:SVG.periodico14,dark:0,tools:['mano','linterna','lupa'],cartel:'MIÉRCOLES<br>14 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p14club',tool:'lupa',x:539,y:250,w:280,h:110,act:async()=>{await bubble('Con este temporal no sale ni una barca. Ni la «Gaviota».',3600)}},
  {id:'p14zub',tool:'lupa',x:243,y:420,w:240,h:60,act:async()=>{await bubble('Casa Zubeldia, en El Monte. La casa de empeños de la que habló Íñigo.',3600)}},
 ],
 enter:async()=>{nar('Miércoles. El temporal golpea los cristales toda la noche. Aitor ha vuelto de la ronda calado hasta los huesos.<br><br><i>Íñigo dice que a las dos y pico estaba empeñando las joyas de su madre en El Monte. Hoy se comprueba.</i>');
   narBtn('Ir a El Monte',async()=>{narPaso('Subimos a El Monte por la carretera de la costa: los trece kilómetros del mapa de Tomás. Si Íñigo dice la verdad, el coche pasó por aquí aquella noche.');await sleep(5000);goScene(1)})}},

// ===== La casa de empeños =====
{svg:SVG.tienda14,pre:()=>espejoPinta14(),dark:.05,tools:['mano','linterna','lupa','laika','eki'],cartel:'EL MONTE<br>CASA ZUBELDIA, PRÉSTAMOS',
 laika:()=>({x:400,act:async()=>{await bubble('Laika, atada en la puerta, le ladra muy seria al loro disecado. El loro no se inmuta.',4000)}}),
 spots:[
  {id:'zubeldia14',tool:'mano',x:650,y:310,r:60,once:false,act:async()=>{const f=d14();
    if(!f.zub){f.zub=1;save();
      await talk('Zubeldia','(Sin levantar la vista del libro.) Buenos días. Si vienen a empeñar, pongan la prenda en el mostrador. Si vienen a preguntar, la puerta está donde la dejaron.');
      await talk('Candela','Queremos saber si un cliente vino la noche del 30 de noviembre.');
      await talk('Zubeldia','Aquí no se pregunta quién empeña qué, señorita. Esa es toda la gracia de la casa.');
      await talk('Candela','¿Y si lo miro yo misma en el libro?');
      await talk('Zubeldia','(Se ríe y le da la vuelta al libro.) Mire, mire lo que quiera. Total, no lo va a entender.');endTalk();return}
    if(hasP('resguardo14')&&!f.confirma){f.confirma=1;save();
      await talk('Candela','Aquí lo pone: el 30, a las dos y diez, I. Arrieta. Un collar de perlas y unos pendientes.');
      await talk('Zubeldia','(Se le cae la pluma. Mira el espejito, luego a mí.) Vaya. Pocos lo leen. (Suspira.) Sí: el joven Arrieta. Las dos y diez, lo apunté yo mismo. Llovía a mares y venía sin paraguas, con el coche de su padre en la puerta. Las joyas de la abuela, me dijo. Que no se enterara su madre.');endTalk();
      persona('Íñigo Arrieta','El prestamista Zubeldia confirma que estaba en El Monte la noche del 30, a las 2:10, empeñando las joyas de su madre. A esa hora no podía estar en la barca: queda descartado.');
      await pista('inigo14','Íñigo, descartado','Zubeldia confirma que Íñigo estaba en su casa de empeños de El Monte la noche del 30 a las 2:10. La barca del farol verde volvió a las 2:15: Íñigo no podía estar en las dos cosas. No fue él.');return}
    if(hasP('sobre14')&&!f.sobre){f.sobre=1;save();
      await talk('Candela','¿Y ese sobre de la caja fuerte, con el sello de los Arrieta?');
      await talk('Zubeldia','(Cierra la caja fuerte con el pie, sin levantarse.) Eso no está empeñado, señorita: está en depósito. Me lo trajo Don Julián en persona la víspera, que en paz descanse. Y no se entrega más que a quien él dijo. Ni a usted, ni a Ibarra, ni al obispo.');endTalk();
      persona('Zubeldia','El prestamista de El Monte. Escribe su libro al revés. Guarda en depósito un sobre lacrado que le dejó Don Julián la víspera de morir, y solo lo entregará a quien él dijo.');return}
    await talk('Zubeldia','¿Algo más? Que el negocio no se atiende solo.');endTalk()}},
  {id:'espejito14',tool:'mano',x:90,y:368,r:26,act:async()=>{objeto({id:'espejito',i:'🪞',t:'Espejito de mano',d:'De la casa de empeños de Zubeldia. «Llévelo, señorita, que está empeñado desde la guerra de Cuba.»'});espejoPinta14();
    await bubble('Un espejito de mano, con el marco de latón. Me lo guardo en la gabardina; Zubeldia ni levanta la vista.',4200)}},
  {id:'reloj14',tool:'mano',x:150,y:368,r:22,once:false,act:async()=>{const f=d14();
    if(!f.reloj){f.reloj=1;save();
      await talk('Aitor','(Lo coge con dos dedos, como si fuera a romperse.) Madre mía. Un Longines de bolsillo, de los de antes de la guerra. Esfera de esmalte, segundero a las seis… y mira la tapa: cronógrafo, con su pulsador en la corona.');
      await talk('Aitor','(Lo abre por detrás.) Máquina de áncora, quince rubíes, todo ajustado a mano. Y aquí está, en un cajón de empeños, parado a las tres y cuarto. Esto es un crimen, Candela. Otro.');
      await talk('Candela','Aitor…');
      await talk('Aitor','Vale, vale. Ya lo dejo. (No lo deja.)');endTalk();return}
    await talk('Aitor','(Le da cuerda con cariño.) Si Zubeldia me lo deja a buen precio, este vuelve a andar. Palabra de sereno.');endTalk()}},
  {id:'sobre14',tool:'lupa',x:712,y:251,w:50,h:36,act:async()=>{await bubble('En la caja fuerte, un sobre lacrado. El sello del lacre… es el de los Arrieta, el mismo del testamento de la caja de Don Julián.',5200);
    await pista('sobre14','El sobre de la caja fuerte','En la caja fuerte de Zubeldia hay un sobre lacrado con el sello de los Arrieta. Según el libro, Don Julián lo dejó en depósito la víspera de su muerte: «no entregar sino a quien él diga».')}},
  {id:'libro14p',tool:'mano',x:574,y:362,r:30,once:false,act:async()=>{if(!d14().zub){await bubble('(Primero tendré que hablar con el prestamista.)',3000);return}goScene(2)}},
 ],
 enter:async()=>{espejoPinta14();nar('Casa Zubeldia: una tienda estrecha que huele a polvo y a aceite de reloj, llena de cosas que alguien quiso mucho y luego necesitó vender. Detrás del mostrador, un viejo con visera verde escribe en un libro gordo. Al fondo, una caja fuerte entreabierta.<br><br>Las perras se quedan atadas en la puerta.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!(hasP('inigo14')&&hasP('sobre14'))){await bubble(hasP('resguardo14')?'(Antes, que Zubeldia me lo confirme de palabra… y quiero mirar bien esa caja fuerte.)':'(No me voy sin saber si Íñigo estuvo aquí aquella noche.)',4200);return}
     narPaso('Bajamos de El Monte con el temporal de cara. Aitor va callado, con un reloj de bolsillo que no estaba en su bolsillo esta mañana.');await sleep(5000);goScene(3)});a.appendChild(b)}},

// ===== El libro de Zubeldia =====
{svg:SVG.libro14,lupaIni:[720,450],pre:()=>espejoPinta14(),dark:0,tools:['mano','linterna','lupa'],
 spots:[
  {id:'alReves14',tool:'lupa',x:400,y:250,w:440,h:300,when:()=>!d14().reflejo,once:false,act:async()=>{await bubble('Las letras van al revés, de derecha a izquierda… como escritas en un espejo. Así no hay quien lo lea.',4200)}},
  {id:'resguardo14',tool:'lupa',x:260,y:325,w:300,h:36,when:()=>!!d14().reflejo,act:async()=>{await bubble('«30-XI · 2:10 · I. Arrieta · collar de perlas y pendientes · resguardo nº 417.» Íñigo dijo la verdad.',5000);
    await pista('resguardo14','El libro de Zubeldia','En el libro de la casa de empeños, escrito al revés y leído con un espejo: «30-XI · 2:10 · I. Arrieta · collar de perlas y pendientes · resguardo nº 417 · 4.000 pts».')}},
  {id:'olasoLib14',tool:'lupa',x:260,y:170,w:300,h:36,when:()=>!!d14().reflejo,act:async()=>{await bubble('«28-XI · 18:15 · E. Olaso · gemelos de oro.» El capitán del puerto también empeña. Dos días antes de la muerte.',4800);
    persona('Olaso','Empeñó unos gemelos de oro en la casa de Zubeldia el 28 de noviembre, dos días antes de la muerte de Don Julián.');
    await pista('olasoLib14','Olaso también empeña','En el libro de Zubeldia: «28-XI · 18:15 · E. Olaso · gemelos de oro · 150 pts». Olaso andaba mal de dinero dos días antes de la muerte.')}},
  {id:'deposito14',tool:'lupa',x:260,y:274,w:300,h:36,when:()=>!!d14().reflejo,act:async()=>{await bubble('«29-XI · 21:00 · DEPÓSITO · D. J. Arrieta · sobre lacrado · no entregar sino a quien él diga.» La víspera. Don Julián sabía algo.',5200)}},
 ],
 enter:async()=>{espejoPinta14();const f=d14();
   nar(f.reflejo?'El libro, reflejado en el espejito. Ahora se lee.':'El libro de registro de Zubeldia, con su letra apretada y elegante… escrita al revés.');
   const a=$('#acts');
   if(!f.reflejo){const e=document.createElement('button');e.className='go';e.textContent='Poner el espejito delante';
     e.onclick=()=>run(async()=>{if(!tieneEspejo14()){await bubble('(Si tuviera un espejo… Juraría que he visto uno en las estanterías.)',3800);return}
       f.reflejo=1;save();espejoPinta14();e.remove();await bubble('En el espejito, las letras se dan la vuelta y se leen solas.',3200)});a.appendChild(e)}
   const v=document.createElement('button');v.className='go';v.textContent='Devolver el libro';v.onclick=()=>goScene(1);a.appendChild(v)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Aitor ha salido de ronda. Sobre la mesa ha dejado el Longines, abierto, con las tripas al aire. Laika y Eki duermen junto al fogón.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===14).length}.<br>Íñigo, fuera: a las dos y diez estaba en El Monte, empeñando las perlas de su abuela.`);
   await sleep(5000);narAdd('Quedan una barca blanca sin farol, un capitán del puerto que empeña y va armado, un estibador que sabe hacer nudos… y un sobre con el sello de Don Julián que alguien dejó a buen recaudo la víspera de morir.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 14 resuelto. Íñigo, descartado.')})}},
];
FACES['Zubeldia']=FACE_ZUBELDIA;
