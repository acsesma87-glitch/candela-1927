const SOL14=7,mat14XY=i=>[46+(i%4)*128,62+Math.floor(i/4)*134];
// ---------- Día 14: la casa de empeños ----------
const d14=()=>D(14).flags;
const tieneEspejo14=()=>!!S.objetos.find(o=>o.id==='espejito');
function cajaPinta14(){const c=!!d14().cajaCerrada;allSel('.cajaAb',g=>g.style.display=c?'none':'');allSel('.cajaCe',g=>g.style.display=c?'':'none')}
function devolver14(sumar){const a=$('#acts');const v=document.createElement('button');v.className='go';v.textContent='Devolver el libro';v.onclick=()=>goScene(1);a.appendChild(v)}
let esp14={x:718,y:420},espDrag=null;const leido14={};const EW=60,EH=88;
// el espejo de pie: su borde izquierdo (x) es la línea del espejo; dentro se ve, dado la vuelta, lo que tiene a su izquierda
function espMueve14(x,y){esp14.x=Math.max(110,Math.min(700,x));esp14.y=Math.max(70,Math.min(410,y));const X=esp14.x,Y=esp14.y-EH/2;
  allSel('.espClip',e=>{e.setAttribute('cx',X+EW/2);e.setAttribute('cy',esp14.y)});allSel('.espMarco',e=>e.setAttribute('transform',`translate(${X+EW/2} ${esp14.y})`));
  allSel('.espBrillo',e=>e.setAttribute('d',`M${X+44} ${Y+12} l-18 40`));
  allSel('.espRef',e=>e.setAttribute('transform',`translate(${2*X-800} 0)`));lee14()}
// un renglón se ha leído cuando, moviendo el espejo, se ha reflejado casi entero
function lee14(){if(SC.svg!==SVG.libro14)return;const X=esp14.x;base.querySelectorAll('.r14').forEach(g=>{const k=+g.dataset.k,bb=g.getBBox();
  const yc=bb.y+bb.height/2;if(Math.abs(esp14.y-yc)>12)return;const x0=800-(bb.x+bb.width),x1=800-bb.x; // dónde está escrito (en letra de espejo)
  const c=leido14[k]=leido14[k]||new Set();for(let x=Math.ceil(x0/8)*8;x<=x1;x+=8)if(x<=X&&x>=X-EW)c.add(x);
  const tot=Math.floor((x1-x0)/8)+1;if(c.size>=tot*.85&&!c.ok){c.ok=1;run(()=>renglon14(k))}})}
async function renglon14(k){
  if(k===4){await bubble('«30-XI · 2:10 · I. Arrieta · collar de perlas y pendientes · resguardo nº 417.» Íñigo dijo la verdad.',5000);
    await pista('resguardo14','El libro de Zubeldia','En el libro de la casa de empeños, escrito al revés y leído con un espejito: «30-XI · 2:10 · I. Arrieta · collar de perlas y pendientes · resguardo nº 417 · 4.000 pts».')}
  else if(k===1){await bubble('«28-XI · 18:15 · E. Olaso · gemelos de oro.» El capitán del puerto también empeña. Dos días antes de la muerte.',4800);
    persona('Olaso','Empeñó unos gemelos de oro en la casa de Zubeldia el 28 de noviembre, dos días antes de la muerte de Don Julián.');
    await pista('olasoLib14','Olaso también empeña','En el libro de Zubeldia: «28-XI · 18:15 · E. Olaso · gemelos de oro · 150 pts». Olaso andaba mal de dinero dos días antes de la muerte.')}
  else if(k===3)await bubble('«29-XI · 21:00 · DEPÓSITO · D. J. Arrieta · sobre lacrado · no entregar sino a quien él diga.» La víspera. Don Julián sabía algo.',5200)}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.libro14||!d14().reflejo||busy||tool!=='mano')return;if(!st.contains(e.target)&&e.target!==st)return;
  const[x,y]=rel(e);espDrag=[x-esp14.x,y-esp14.y];if(Math.hypot(espDrag[0]-EW/2,espDrag[1])>120){espDrag=[EW/2,0];espMueve14(x-EW/2,y)}e.stopPropagation()},true);
document.addEventListener('pointermove',e=>{if(!espDrag)return;const[x,y]=rel(e);espMueve14(x-espDrag[0],y-espDrag[1])});
['pointerup','pointercancel'].forEach(t=>document.addEventListener(t,()=>{espDrag=null}));
function espejoPinta14(){if(tieneEspejo14())allSel('.espejoEst',g=>g.style.display='none');
  const f=d14();allSel('.reflejo',g=>g.style.display=f.reflejo?'':'none');if(f.reflejo&&SC&&SC.svg===SVG.libro14)espMueve14(esp14.x,esp14.y)}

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
{svg:SVG.tienda14,salida:{btn:['Volver a casa'],need:['matriz14','resguardo14','olasoLib14','inigo14','sobre14']},
 ekiSpots:[
  {who:'Zubeldia',x:650,y:310,act:async()=>{await bubble('Eki estornuda tres veces con el polvo de la tienda. Zubeldia saca una galleta de un cajón: «Para la señorita».',4400);ekiLog('Zubeldia, el prestamista','le da una galleta.')}},
 ],pre:()=>{espejoPinta14();cajaPinta14()},dark:.05,tools:['mano','linterna','lupa','laika','eki'],cartel:'EL MONTE<br>CASA ZUBELDIA, PRÉSTAMOS',
 laika:()=>({x:400,act:async()=>{await bubble('Laika, atada en la puerta, le ladra muy seria al loro disecado. El loro no se inmuta.',4000)}}),
 spots:[
  {id:'zubeldia14',tool:'mano',x:650,y:310,r:60,once:false,act:async()=>{const f=d14();
    if(!f.hablo){f.hablo=1;save();
      await talk('Zubeldia','(Sin levantar la vista del libro.) Buenos días. Si vienen a empeñar, pongan la prenda en el mostrador. Si vienen a preguntar, la puerta está donde la dejaron.');
      await talk('Candela','Queremos saber si un cliente vino la noche del 30 de noviembre.');
      await talk('Zubeldia','Aquí no se pregunta quién empeña qué, señorita. Esa es toda la gracia de la casa.');
      await talk('Aitor','(Desde las estanterías.) ¡Mira, Candela! ¡Un reloj automático de doble precarga de cuerda! Es un básico. Además, es suizo.');
      await talk('Candela','(Saca el resguardo que se guardó del abrigo de Íñigo.) Íñigo Arrieta es cliente suyo. Aquí está su resguardo.');
      await talk('Zubeldia','(Lo mira por encima de las gafas.) Un resguardo sin la esquina de la fecha. Cualquiera arranca una esquina, señorita, y cualquiera imprime un papel. (Deja un talonario gordo en el mostrador.)');
      await talk('Zubeldia','Ahí están las matrices. La gotera del invierno pasado les borró los números, pero el papel no miente. Dígame de cuál se arrancó ese resguardo y le enseño lo que quiera. Si no, la puerta.');endTalk();return}
    if(!f.zub){await talk('Zubeldia','El talonario está en el mostrador, señorita. Usted dirá de qué matriz salió ese papel.');endTalk();return}
    if(hasP('resguardo14')&&!f.confirma){f.confirma=1;save();
      await talk('Candela','Aquí lo pone: el 30, a las dos y diez, I. Arrieta. Un collar de perlas y unos pendientes.');
      await talk('Zubeldia','(Se le cae la pluma. Mira el espejito, luego a mí.) Vaya. Pocos lo leen. (Suspira.) Sí: el joven Arrieta. Las dos y diez, lo apunté yo mismo. Llovía a mares y venía sin paraguas, con el coche de su padre en la puerta. Las joyas de la abuela, me dijo. Que no se enterara su madre.');endTalk();
      persona('Íñigo Arrieta','El prestamista Zubeldia confirma que estaba en El Monte la noche del 30, a las 2:10, empeñando las joyas de su madre. A esa hora no podía estar en la barca: queda descartado.');
      await pista('inigo14','Íñigo, descartado','Zubeldia confirma que Íñigo estaba en su casa de empeños de El Monte la noche del 30 a las 2:10. La barca del farol verde volvió a las 2:15: Íñigo no podía estar en las dos cosas. No fue él.');return}
    if(hasP('sobre14')&&!f.sobre){f.sobre=1;save();
      await talk('Candela','¿Y ese sobre de la caja fuerte, con el sello de los Arrieta?');
      endTalk();d14().cajaCerrada=1;save();cajaPinta14();AU.sfx('golpe');await sleep(900);
      await talk('Zubeldia','(Cierra la caja fuerte.) Eso no está empeñado, señorita: está en depósito. Me lo trajo Don Julián en persona la víspera, que en paz descanse. Y no se entrega más que a quien él dijo. Ni a usted, ni a Ibarra, ni al obispo.');endTalk();
      persona('Zubeldia','El prestamista de El Monte. Escribe su libro al revés. Guarda en depósito un sobre lacrado que le dejó Don Julián la víspera de morir, y solo lo entregará a quien él dijo.');return}
    await talk('Zubeldia','¿Algo más? Que el negocio no se atiende solo.');endTalk()}},
  {id:'espejito14',tool:'mano',x:88,y:352,r:26,act:async()=>{objeto({id:'espejito',i:'🪞',t:'Espejito de mano',d:'De la casa de empeños de Zubeldia. «Llévelo, señorita, que está empeñado desde la guerra de Cuba.»'});espejoPinta14();
    await bubble('Un espejito de mano, con el marco de latón. Me lo guardo en la gabardina; Zubeldia ni levanta la vista.',4200)}},
  {id:'sobre14',tool:'lupa',x:712,y:251,w:50,h:36,when:()=>!d14().cajaCerrada,act:async()=>{await bubble('En la caja fuerte, un sobre lacrado. El sello del lacre… es el de los Arrieta, el mismo del testamento de la caja de Don Julián.',5200);
    await pista('sobre14','El sobre de la caja fuerte','En la caja fuerte de Zubeldia hay un sobre lacrado con el sello de los Arrieta. Según el libro, Don Julián lo dejó en depósito la víspera de su muerte: «no entregar sino a quien él diga».')}},
  {id:'talonario14p',tool:'mano',x:478,y:358,r:28,once:false,act:async()=>{const f=d14();if(!f.hablo){await bubble('(Primero tendré que hablar con el prestamista.)',3000);return}
    if(f.zub){await bubble('(El talonario de Zubeldia. Lo de Íñigo ya está claro: matriz del 6 de noviembre.)',3400);return}goScene(4)}},
  {id:'libro14p',tool:'mano',x:574,y:362,r:30,once:false,act:async()=>{if(!d14().zub){await bubble(d14().hablo?'(Zubeldia no me deja ni acercarme al libro hasta que acierte lo del talonario.)':'(Primero tendré que hablar con el prestamista.)',3400);return}if(!tieneEspejo14()){await bubble('(Todavía no.)',2200);return}goScene(2)}},
 ],
 enter:async()=>{espejoPinta14();nar('Casa Zubeldia: una tienda estrecha que huele a polvo y a aceite de reloj, llena de cosas que alguien quiso mucho y luego necesitó vender. Detrás del mostrador, un viejo con visera verde escribe en un libro gordo. Al fondo, una caja fuerte entreabierta.<br><br>Las perras se quedan atadas en la puerta.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!(hasP('inigo14')&&hasP('sobre14'))){await bubble(hasP('resguardo14')?'(Antes, que Zubeldia me lo confirme de palabra… y quiero mirar bien esa caja fuerte.)':'(No me voy sin saber si Íñigo estuvo aquí aquella noche.)',4200);return}
     narPaso('Bajamos de El Monte con el temporal de cara. Aitor va callado.');await sleep(5000);goScene(3)});a.appendChild(b)}},

// ===== El libro de Zubeldia =====
{svg:SVG.libro14,pre:()=>espejoPinta14(),dark:0,tools:['mano'],
 enter:async()=>{espejoPinta14();const f=d14();
   nar(f.reflejo?'El espejito, sobre el libro: en él se ve dado la vuelta lo que queda a su izquierda. <i>Muévelo con la mano para ir leyendo.</i>':'El libro de registro de Zubeldia, con su letra diminuta y apretada… escrita al revés.');
   const a=$('#acts');
   if(!f.reflejo){const e=document.createElement('button');e.className='go';e.textContent='Poner el espejito delante';
     e.onclick=()=>run(async()=>{if(!tieneEspejo14()){await bubble('(Si tuviera un espejo… Juraría que he visto uno en las estanterías.)',3800);return}
       f.reflejo=1;save();espejoPinta14();nar('El espejito, sobre el libro: en él se ve dado la vuelta lo que queda a su izquierda. <i>Muévelo con la mano para ir leyendo.</i>');devolver14()});a.appendChild(e)}
   devolver14(true)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Aitor ha salido de ronda. Laika y Eki duermen junto al fogón.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===14).length}.<br>Íñigo, fuera: a las dos y diez estaba en El Monte, empeñando las perlas de su abuela.`);
   await sleep(5000);narAdd('Quedan una barca blanca sin farol, un capitán del puerto que empeña y va armado, un estibador que sabe hacer nudos… y un sobre con el sello de Don Julián que alguien dejó a buen recaudo la víspera de morir.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 14 resuelto. Íñigo, descartado.')})}},

// ===== El talonario de Zubeldia =====
{svg:SVG.talonario14,pre:()=>resg14(),dark:0,tools:['mano','lupa'],
 spots:Array.from({length:12},(_,i)=>{const[x,y]=mat14XY(i);return{id:'mat14_'+i,tool:'mano',x:x+50,y:y+48,w:100,h:96,once:false,act:async()=>{d14().mat=i;save();resg14();AU.sfx('papel')}}}),
 enter:async()=>{resg14();objeto({id:'resguardoI',i:'🎫',t:'El resguardo de Íñigo',d:'Del bolsillo de su abrigo: casa de empeños El Monte, n.º 1187, un reloj de bolsillo de oro. Le falta la esquina de la fecha y la hora.'});
   nar('El talonario de Zubeldia: doce matrices, con los números borrados por la gotera. Y en mi mano, el resguardo de Íñigo.<br><br><i>Toca una matriz para arrimarle el resguardo.</i>');
   const a=$('#acts');a.innerHTML='';
   [['Es esta matriz',()=>run(matriz14)],['Dejar el talonario',()=>goScene(1)]].forEach(([t,fn])=>{const b=document.createElement('button');b.className='go';b.textContent=t;b.onclick=fn;a.appendChild(b)})}},
];
FACES['Zubeldia']=FACE_ZUBELDIA;
// --- el talonario: arrimar el resguardo a una matriz y decir si encaja ---
function resg14(){const m=d14().mat;const[x,y]=m==null?[640,200]:(([a,b])=>[a+103,b])(mat14XY(m));allSel('.resg14',g=>g.style.transform=`translate(${x}px,${y}px)`)}
async function matriz14(){const f=d14();
  if(f.mat==null){await bubble('(Primero tendré que arrimar el resguardo a alguna matriz.)',3000);return}
  if(f.mat!==SOL14){f.fallos14=(f.fallos14||0)+1;save();await bubble(['«No, señorita.» Zubeldia ni levanta la vista.','«Tampoco.» Zubeldia sigue escribiendo.','«Mire mejor. El papel no miente.»'][(f.fallos14-1)%3],3000);return}
  f.zub=1;save();AU.sfx('clic');
  await talk('Candela','Esta. La rotura encaja diente por diente, el rayado sigue de un papel al otro, el sello morado se cierra… y la mancha de café también.');
  await talk('Zubeldia','(Se levanta, mira la matriz y el resguardo juntos con la lupa. Tarda.) Mil ciento ochenta y siete. Seis de noviembre, un reloj de bolsillo de oro: el del abuelo Arrieta. Buen ojo, señorita.');
  await talk('Zubeldia','(Le da la vuelta a su libro gordo.) Mire, mire lo que quiera. Total, no lo va a entender.');endTalk();
  await pista('matriz14','La matriz del resguardo','El resguardo de Íñigo encaja con una matriz del talonario de Zubeldia: el 6 de noviembre empeñó allí el reloj de oro de su abuelo. Zubeldia me deja mirar su libro.');
  narBtn('Volver a la tienda',()=>goScene(1))}
