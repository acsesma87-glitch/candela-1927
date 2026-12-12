// ---------- Día 10: las caballerizas ----------
const d10=()=>D(10).flags;
// --- la paja: se aparta con el dedo, a puñados ---
function pajaPinta(){const f=d10();(f.paja||[]).forEach(i=>allSel(`.brizna[data-i="${i}"]`,e=>{e.style.transition='opacity .35s,transform .35s';e.style.opacity=0;e.style.transform='translate(30px,-12px)'}))}
let pajaOn=false;
function pajaBarre(e){if(!SC||SC.svg!==SVG.paja||busy)return;const f=d10();f.paja=f.paja||[];const[x,y]=rel(e);
  base.querySelectorAll('.brizna').forEach(g=>{const i=+g.dataset.i;if(f.paja.includes(i))return;const el=g.querySelector('ellipse');
    if(Math.hypot(x-+el.getAttribute('cx'),y-+el.getAttribute('cy'))<44){f.paja.push(i);AU.sfx('papel')}});
  pajaPinta();save();if(f.paja.length>=30&&!f.camisaVista){f.camisaVista=1;save();run(async()=>{await bubble('Debajo de la paja… una camisa blanca hecha un gurruño. Manchada de sangre seca.',4400);
    nar('Una camisa de caballero, escondida bajo la paja. <i>Mírala bien.</i>');narBtn('Volver a la cuadra',()=>goScene(1))})}}
document.addEventListener('pointerdown',e=>{if(SC&&SC.svg===SVG.paja){pajaOn=true;pajaBarre(e)}},true);
document.addEventListener('pointermove',e=>{if(pajaOn)pajaBarre(e)},true);
document.addEventListener('pointerup',()=>{pajaOn=false},true);
// --- el mapa: se tocan los tramos para marcar el camino del coche ---
const RUTA_KM={'Cab-Pal':1.5,'Cab-Cas':3,'Pal-Cas':2.5,'Cas-Mon':2,'Mon-Pal':6.5,'Cas-Pue':1.5,'Pue-Far':3,'Far-Pal':4,'Mon-Pue':2.5,'Dis-Pue':1,'Dis-Mon':2,'Far-Cab':4.5};
const RUTA_A=['Cab-Cas','Cas-Mon','Mon-Pal','Cab-Pal'].sort().join(),RUTA_B=['Cab-Cas','Cas-Pue','Pue-Far','Far-Pal','Cab-Pal'].sort().join();
function rutaPinta(){const f=d10(),sel=f.ruta||[];allSel('.tramo',e=>{const on=sel.includes(e.dataset.e);e.style.stroke=on?'#b02010':'';e.style.strokeWidth=on?'6':'';e.style.opacity=on?'1':''})}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.mapa||busy)return;const f=d10();if(f.rutaOk)return;const[x,y]=rel(e);let best=null,bd=16;
  base.querySelectorAll('.tramo').forEach(t=>{const m=t.getAttribute('d').match(/M(\S+) (\S+) L(\S+) (\S+)/).slice(1).map(Number),[x1,y1,x2,y2]=m,dx=x2-x1,dy=y2-y1,u=Math.max(0,Math.min(1,((x-x1)*dx+(y-y1)*dy)/(dx*dx+dy*dy))),d=Math.hypot(x-(x1+u*dx),y-(y1+u*dy));if(d<bd){bd=d;best=t.dataset.e}});
  if(!best)return;f.ruta=f.ruta||[];const k=f.ruta.indexOf(best);if(k<0)f.ruta.push(best);else f.ruta.splice(k,1);AU.sfx('clic');save();rutaPinta()},true);
async function rutaComprueba(){const f=d10(),sel=(f.ruta||[]).slice().sort().join(),km=(f.ruta||[]).reduce((a,e)=>a+RUTA_KM[e],0);
  if(!f.ruta||!f.ruta.length){bubble('Primero tengo que marcar el camino en el mapa.',3000);return}
  if(sel===RUTA_A||sel===RUTA_B){
    const cual=sel===RUTA_A?'monte':'faro';f.rutas=f.rutas||[];if(!f.rutas.includes(cual))f.rutas.push(cual);f.ruta=[];save();rutaPinta();
    if(f.rutas.length===1){bubble((cual==='monte'?'Del Casino a El Monte, de ahí al palacete y a la cuadra. Trece kilómetros justos.':'Del Casino al puerto, al faro, al palacete y a la cuadra. Trece kilómetros justos.')+'<br>Un momento… ¿y si hay otro camino que también dé trece?');return}
    f.rutaOk=1;save();
    await bubble('Por El Monte, trece. Por el faro… también trece. Las dos cuadran.',4200);
    await pista('ruta10','Los kilómetros del coche','Según la libreta de Tomás, la noche del 30 el coche de los Arrieta hizo 13 km (15 menos los 2 de la misa de la señora). Desde el Casino caben dos caminos: por El Monte… o por el faro.');
    nar('El coche salió esa noche. Pudo ir a la casa de empeños… o al faro. Tomás sabe cuál.');narBtn('Volver a la cuadra',()=>goScene(1));return}
  if(Math.abs(km-15)<.01){bubble('Quince… No: a las seis de la mañana llevó a la señora a misa. Esos dos kilómetros no son de esa noche.',5000);return}
  const toca=n=>(f.ruta||[]).filter(e=>e.split('-').includes(n)).length;
  if(!(f.ruta||[]).includes('Cab-Cas')||!(f.ruta||[]).includes('Cab-Pal')){bubble('Hmm… El coche recogió a Íñigo en el Casino a la una, y por la mañana Íñigo estaba en casa y el coche en la cuadra.',5200);return}
  bubble('No me salen las cuentas.',2600)}

DAYS[10]=[
// ===== Periódico =====
{svg:SVG.periodico10,dark:0,tools:['mano','linterna','lupa'],cartel:'SÁBADO<br>10 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p10subasta',tool:'lupa',x:243,y:410,w:240,h:34,act:async()=>{await bubble('¿Subastar la yegua de carreras diez días después del entierro? En el palacete hacen falta duros. Y con prisa.',4600)}},
  {id:'p10monte',tool:'lupa',x:243,y:455,w:240,h:30,act:async()=>{await bubble('«El Monte de Piedad. Préstamos sobre alhajas. Discreción absoluta.» Ahí empeñó Íñigo el reloj de su abuelo.',4600)}},
  {id:'p10breve',tool:'lupa',x:539,y:432,w:280,h:44,act:async()=>{await bubble('Un señorito que paga en duros las rondas de El Ancla. No hace falta decir quién.',4000)}},
 ],
 enter:async()=>{nar('Sábado. Aitor vuelve de la ronda con barro hasta las rodillas y el periódico bajo el capote. Laika salta de la cama al oír la puerta.<br><br><i>Si el coche de los Arrieta salió a la una, alguien tuvo que sacarlo de la cuadra.</i>');
   narBtn('Ir a las caballerizas',async()=>{narPaso('Las Caballerizas Iriondo están en la cuesta, detrás del palacete. Huele a heno, a cuero y a estiércol. Laika tira de la correa como si conociera el sitio de toda la vida.');await sleep(5000);goScene(1)})}},

// ===== Las caballerizas =====
{svg:SVG.caballerizas,salida:{btn:['Volver a casa'],need:['ruta10','tomas10','libreta10','camisa10']},
 ekiSpots:[
  {who:'Tomás',x:520,y:350,act:async()=>{await bubble('Eki olfatea las botas de Tomás, que huelen a caballo, y le da un lametón en la mano. Tomás, por fin, se ríe.',4400);ekiLog('Tomás, el mozo de cuadras','le cae bien: huele a caballo.')}},
 ],perra:.66,ekiHome:310,dark:.06,tools:['mano','linterna','lupa','laika','eki'],laikaHome:230,cartel:'ALTAMAR<br>CABALLERIZAS IRIONDO',
 laika:()=>({x:480,act:async()=>{const f=d10();await bubble(f.camisa?'Laika vuelve a la paja y se tumba encima, muy satisfecha de sí misma.':'Laika se va derecha a las balas de paja. Escarba, gruñe bajito y no hay manera de sacarla de ahí.',4600);f.olfato=1;save()}}),
 spots:[
  {id:'tomas10',tool:'mano',x:520,y:350,r:55,once:false,act:async()=>{const f=d10();
    if(!f.tomas1){f.tomas1=1;save();
      await talk('Tomás','(Sin dejar de echar paja.) Buenos días. Si vienen por la yegua, la subasta es a mediodía.');
      await talk('Candela','Venimos por el coche de los Arrieta. La noche del 30, ¿salió?');
      await talk('Tomás','(Clava la horca en el suelo.) No, señorita. El coche no se movió en toda la noche. Yo duermo aquí al lado, en el altillo. Lo habría oído.');
      await talk('Aitor','(Me susurra.) Ha contestado muy deprisa.');endTalk();
      persona('Tomás','El mozo de cuadras de las Caballerizas Iriondo. Jura que el coche de los Arrieta no salió la noche del 30.');return}
    if(f.confiesa&&!f.ibarra){await llegaIbarra10();return}
    if(f.confiesa){await talk('Tomás','Ya se lo he dicho todo, señorita. Todo.');endTalk();return}
    if(!(hasP('ruta10')||hasP('camisa10'))){await talk('Tomás','Ya le he dicho que el coche no salió. Tengo caballos que atender.');endTalk();return}
    await talk('Tomás','¿Otra vez usted? Ya le he dicho que el coche no salió.');
    const ops=['Enseñarle la camisa ensangrentada','Enseñarle la libreta y el mapa','Enseñarle la ficha del Casino'];
    const c=await choose('Candela','(¿Qué le enseño?)',ops);
    if(c===0){if(!hasP('camisa10')){await talk('Candela','(No tengo ninguna camisa que enseñarle… todavía.)');endTalk();return}
      await talk('Tomás','(Palidece, pero se cruza de brazos.) Esa camisa no sé de quién es. Aquí viene mucha gente.');
      await talk('Candela','(Se ha cerrado en banda. Con esto no basta.)');endTalk();return}
    if(c===2){await talk('Tomás','¿Una ficha? Yo no juego, señorita. No tengo con qué.');endTalk();return}
    if(!hasP('ruta10')){await talk('Candela','(Todavía no he sacado nada en claro de esa libreta.)');endTalk();return}
    if(!hasP('camisa10')){await talk('Candela','(Antes de apretarle, quiero mirar bien toda la cuadra.)');endTalk();return}
    await talk('Candela','Su libreta, Tomás. Trece kilómetros esa noche, quitando la misa de la señora. El coche salió.');
    await talk('Tomás','(Se sienta en una bala de paja. Se quita la boina.) …Sí. Salió.');
    await talk('Tomás','El señorito Íñigo me mandó recado. Le recogí en el Casino a la una. Venía con la ceja abierta y la camisa llena de sangre. Me hizo parar en la cuesta, me mandó para la cuadra a pie y cogió él las riendas.');
    await talk('Tomás','Volvió con el coche pasadas las cuatro. Me dio un duro para que no dijera nada… y la camisa, para que la quemara. No la quemé. Pensé que, si un día venían a por mí, esa camisa diría quién iba lleno de sangre esa noche. Y no era yo.');
    await talk('Candela','¿Adónde fue con el coche, Tomás?');
    await talk('Tomás','Por Dios que no lo sé, señorita. Por Dios.');endTalk();
    f.confiesa=1;save();persona('Tomás','Confiesa: recogió a Íñigo en el Casino a la una, herido y con la camisa ensangrentada. Íñigo cogió el coche solo y volvió pasadas las cuatro. Le pagó un duro por callar.');
    persona('Íñigo Arrieta','Se llevó el coche solo de 1 a 4 de la madrugada. Nadie sabe adónde fue.');
    await pista('tomas10','Tomás confiesa','Tomás recogió a Íñigo en el Casino a la una: herido y con la camisa ensangrentada. Íñigo cogió el coche él solo y volvió pasadas las cuatro. Le pagó un duro por callar y le dio la camisa para que la quemara.');
    await llegaIbarra10()}},
  {id:'paja10',tool:'mano',x:500,y:410,r:65,once:false,act:async()=>{goScene(2)}},
  {id:'libreta10',tool:'mano',x:580,y:228,r:30,once:false,act:async()=>{
    await docShow('<div style="text-align:left;font-family:\'Special Elite\',monospace;font-size:15px;line-height:1.9;color:#2a2a4a"><b>Coche Arrieta</b><br>30-XI · 8 noche · al guardar: 12.408,5<br>1-XII · 6 mañana · la señora a misa, ida y vuelta: 2 km<br>1-XII · 8 mañana · 12.423,5</div>');
    if(!hasP('libreta10'))await pista('libreta10','La libreta de Tomás','Tomás apunta los kilómetros del coche de los Arrieta: 12.408,5 la noche del 30 al guardarlo; 12.423,5 el 1 a las 8 de la mañana. En medio, la misa de la señora: 2 km.')}},
  {id:'mapa10',tool:'mano',x:495,y:205,r:55,once:false,act:async()=>{goScene(3)}},
  {id:'coche10',tool:'lupa',x:650,y:420,w:160,h:60,act:async()=>{await bubble('Barro seco en las ruedas… mezclado con arena. Arena hay en el puerto, en la playa y en el camino del faro. No me dice nada.',5200)}},
  {id:'caballos10',tool:'mano',x:240,y:220,r:90,once:false,act:async()=>{const f=d10();
    if(!f.txiki){f.txiki=1;save();await bubble('Txiki me resopla en la mano. Le rasco la frente… y Aitor da dos pasos atrás.',4000);
      await talk('Aitor','Los caballos y yo nos respetamos. De lejos.');endTalk();return}
    await bubble('Beltza, la yegua de la subasta, mira hacia la puerta. Ni caso me hace.',3600)}},
  {id:'aitor10',tool:'mano',x:120,y:400,r:45,once:false,act:async()=>{await talk('Aitor','(Con la nariz arrugada.) Yo de aquí no me muevo. Aquí huele a… caballo.');endTalk()}},
 ],
 enter:async()=>{const f=d10();if(f.confiesa&&!f.ibarra){await llegaIbarra10();return}if(f.ibarra){swapSvg(SVG.caballerizasI);SC.laikaHome=300;SC.ekiHome=395;laikaHome();ekiHome();nar('Ibarra se ha llevado la camisa. Y a Íñigo.');narBtn('Volver a casa',()=>{narSigue=true;goScene(4)});return}
   nar(f.tomas1?'Tomás echa paja sin mirarnos. Los caballos resoplan en la penumbra.':'Las caballerizas: dos caballos asomados por las medias puertas, balas de paja, el olor a cuero… y al fondo, el coche negro de los Arrieta. Un mozo echa paja con la horca.')}},

// ===== La paja =====
{svg:SVG.paja,lupaIni:[110,440],pre:()=>pajaPinta(),dark:0,tools:['mano','linterna','lupa'],
 spots:[
  {id:'camisaLupa',tool:'lupa',x:487,y:210,w:40,h:30,when:()=>d10().camisaVista,act:async()=>{
    await bubble('Sangre seca en el pecho y en el puño. Unas iniciales bordadas: «I. A.». Y un gemelo de plata todavía puesto.',5200);
    await pista('camisa10','La camisa de Íñigo','Escondida bajo la paja de las caballerizas: una camisa de caballero con sangre seca, las iniciales «I. A.» bordadas y un gemelo de plata.');
    await bubble('La sangre de la pelea en El Ancla… o eso me dijo Paco.',3600)}},
 ],
 enter:async()=>{const f=d10();pajaPinta();if(f.camisaVista){nar('La camisa, entre la paja.');narBtn('Volver a la cuadra',()=>goScene(1));return}
   nar('La paja, a puñados. Laika no para de olfatear ahí abajo.<br><br><i>Aparta la paja con el dedo.</i>');narBtn('Dejarlo para luego',()=>goScene(1))}},

// ===== El mapa de caminos =====
{svg:SVG.mapa,pre:()=>rutaPinta(),dark:0,tools:['mano','linterna','lupa'],
 enter:async()=>{const f=d10();rutaPinta();if(f.rutaOk){nar('Trece kilómetros. Por El Monte… o por el faro.');narBtn('Volver a la cuadra',()=>goScene(1));return}
   nar('El mapa de caminos de la cuadra y la libreta de Tomás.<br><br><i>Toca los tramos del mapa para marcar el camino que hizo el coche esa noche.</i>');
   $('#acts').innerHTML='';const c=document.createElement('button');c.className='go';c.textContent='Este es el camino';c.onclick=()=>run(rutaComprueba);$('#acts').appendChild(c);
   const b=document.createElement('button');b.className='go';b.textContent='Borrar el camino';b.onclick=()=>{d10().ruta=[];save();rutaPinta()};$('#acts').appendChild(b);
   const v=document.createElement('button');v.className='go';v.textContent='Volver a la cuadra';v.onclick=()=>goScene(1);$('#acts').appendChild(v)}},

// ===== En casa: atar cabos con Aitor =====
{svg:SVG.cocinaMesa,dark:.05,laikaHome:560,ekiHome:150,cartel:'ALTAMAR<br>CASA DEL SERENO',
 enter:async()=>{const f=d10();
   if(!f.cabos){nar('Aitor enciende la estufa sin decir palabra. Pone dos tazas de caldo en la mesa y se queda mirando la suya. Laika y Eki se arriman al calor.');await sleep(1200);
     await talk('Aitor','Lo han metido en el calabozo, Candela. Por una camisa. ¿Esa sangre prueba que mató a su padre?');
     for(;;){const c=await choose(null,null,['Sí: es la sangre de su padre','No: es de la pelea de El Ancla','No se sabe de quién es']);
       if(c===1){await talk('Aitor','De la pelea con los de Bermeo. Paco lo vio. Pero a Ibarra eso le da igual.');break}
       await talk('Aitor',c===0?'¿De su padre? Paco vio cómo le abrían la ceja a las diez y media.':'Algo sí se sabe. Acuérdate de lo que contó Paco.');
       await talk('Aitor','Piénsalo otra vez.')}
     await talk('Aitor','Entonces, ¿qué tenemos de verdad contra Íñigo?');
     for(;;){const c=await choose(null,null,['Nada: es inocente','Que se llevó el coche de una a cuatro, solo','La camisa escondida']);
       if(c===1){await talk('Aitor','Eso. Tres horas con el coche y nadie sabe dónde. Trece kilómetros: El Monte… o el faro.');break}
       await talk('Aitor',c===0?'Inocente no sé. Mintió, debía una fortuna y escondió la camisa.':'La camisa se explica con la pelea. Hay algo peor.');
       await talk('Aitor','Otra vez.')}
     await talk('Candela','Si fue a El Monte, alguien tuvo que verle allí. Un prestamista no olvida una cara… ni un reloj de oro.');
     await talk('Aitor','(Se le escapa media sonrisa, la primera del día.) Mírala. Ya está pensando en ir a El Monte. Mañana, detective. Hoy, caldo.');endTalk();
     f.cabos=1;save();await pista('cabos10','Atando cabos con Aitor','La sangre de la camisa es de la pelea de El Ancla. Lo que no se explica es que Íñigo se llevó el coche él solo de 1 a 4 de la madrugada: 13 km, por El Monte o por el faro.')}
   nar('Fuera, el viento sur golpea las contraventanas. Aitor no se termina el caldo.');narBtn('Irse a dormir',()=>goScene(5))}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Aitor ha salido de ronda. Laika y Eki duermen junto al fogón.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===10).length}.<br>Ibarra tiene a su culpable: el hijo, por la herencia. Caso cerrado, dice.`);
   await sleep(5000);narAdd('Pero el coche hizo trece kilómetros, y caben dos caminos. Si Íñigo fue a El Monte, no pudo dejar a su padre en las rocas.<br><br>¿Y si fue al faro?');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 10 resuelto. Íñigo, en el calabozo.')})}},
];
// Llegan Ibarra y el guardia: primero nos apartamos a la derecha (con las perras) y luego entran ellos por la izquierda
async function entradaIbarra10(){const mov=[...document.querySelectorAll('.vmov')],pol=mov.filter(g=>g.querySelector('[data-who="Comisario Ibarra"],[data-who="El guardia civil"]')),nos=mov.filter(g=>!pol.includes(g));
  mov.forEach(g=>{g.style.transition='none';g.style.transform=`translateX(${g.dataset.dx}px)`});void st.offsetWidth;
  const va=(gs,ms)=>{gs.forEach(g=>{g.style.transition=`transform ${ms}ms ease-in-out`;g.style.transform='none'});return sleep(ms)};
  await sleep(500);await Promise.all([va(nos,1800),perrasA(300,395,1800)]);await sleep(200);await va(pol,1900);await sleep(300)}
function perrasA(lh,eh,ms){const k=K(),W=st.clientWidth,s=dogS(),dl=W*.125*s,de=W*.17*s;
  const a=[[LK,SC.laikaHome*k-dl/2,lh*k-dl/2],[EK,SC.ekiHome*k-de/2,eh*k-de/2]];SC.laikaHome=lh;SC.ekiHome=eh;ekiX=eh*k-de/2;
  return Promise.all(a.filter(([el])=>el.classList.contains('on')).map(([el,f,t])=>{const lie=el.classList.contains('lie');el.classList.remove('lie');el.classList.add('run');
    const an=el.animate([{transform:`translateX(${f}px)`},{transform:`translateX(${t}px)`}],{duration:ms,easing:'ease-in-out',fill:'forwards'});
    return an.finished.then(()=>{el.style.transform=`translateX(${t}px)`;an.cancel();el.classList.remove('run');if(lie)el.classList.add('lie')})}))}
async function llegaIbarra10(){const f=d10();await sleep(600);
  AU.sfx('golpe');swapSvg(SVG.caballerizasI);await entradaIbarra10();
  await talk('Comisario Ibarra','(Entrando con el guardia civil.) ¡Vaya, la señorita argentina! Doña Leonor me ha dicho que su hijo tenía tratos con este mozo. ¿Qué tenemos aquí?');
  await talk('Candela','Comisario, esa camisa…');
  await talk('Comisario Ibarra','(Le arranca la camisa a Tomás de las manos y la levanta al trasluz.) Sangre. Las iniciales del señorito. Escondida en la paja. Caso cerrado, señorita: el hijo, por la herencia.');
  await talk('Candela','¡La sangre es de una pelea en El Ancla! Paco lo vio. Y el coche pudo ir a El Monte…');
  await talk('Comisario Ibarra','(Ni me mira.) Guardia, al palacete. Que el señorito Íñigo duerma hoy en el calabozo. (A mí, ya en la puerta.) Gracias por la ayuda, señorita. Ahora, a casa.');endTalk();
  f.ibarra=1;save();persona('Comisario Ibarra','Detiene a Íñigo por la camisa ensangrentada. No quiere oír lo de la pelea de El Ancla ni lo del coche.');
  persona('Íñigo Arrieta','Detenido por el comisario Ibarra el 10 de diciembre, por la camisa ensangrentada.');
  nar('Ibarra se lleva la camisa. Y esta noche, a Íñigo.');narBtn('Volver a casa',()=>{narSigue=true;goScene(4)})}
FACES['Tomás']=FACE_TOMAS;
