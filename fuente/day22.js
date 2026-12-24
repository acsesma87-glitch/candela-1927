// ---------- Día 22: intentan matar a Lola ----------
const d22=()=>D(22).flags;

// --- la deducción del camerino: cinco preguntas; cada respuesta tiene que salir de lo que hemos visto ---
const PREG22=[
 {"q":"¿Por dónde entró?","ops":["Por la puerta del cabaret","Ya estaba dentro, escondido tras el biombo","Por el ventanuco del callejón"],"ok":2,"mal":["El portero no se movió de la puerta en toda la noche. Por ahí no entró nadie.","Detrás del biombo solo hay vestidos… y el suelo, limpio. El barro está en otro sitio.",""],"bien":"Por el ventanuco: barro en el alféizar y una pisada debajo, en el suelo."},
 {"q":"¿Cómo la dejó sin sentido?","ops":["Le apretó el cojín contra la cara","De un golpe en la cabeza","Con algo en la copa"],"ok":0,"mal":["","No tiene ni un chichón. Y Lola no recuerda ningún golpe.","En el tocador no hay ninguna copa. Ni un vaso."],"bien":"Con el cojín: está arrugado, con el carmín de Lola marcado. Quiso ahogarla."},
 {"q":"¿Qué se dejó atrás?","ops":["Una colilla","Un pañuelo con una «A» bordada","Las joyas revueltas"],"ok":1,"mal":["En el suelo no hay ni ceniza.","","Las joyas siguen en el tocador, en su sitio."],"bien":"Un pañuelo con una «A» bordada. La «A» de los Arrieta."},
 {"q":"¿Por qué sigue viva?","ops":["Se arrepintió","Nunca quiso matarla, solo asustarla","Lo interrumpieron"],"ok":2,"mal":["Quien se cuela por una ventana no se arrepiente a medias: huye deprisa, y sin su pañuelo.","Nadie aprieta un cojín contra una cara solo para asustar.",""],"bien":"El portero llamó a la puerta con el carbón a las cinco, oyó la ventana y entró. El que fuera no pudo acabar y salió por donde había venido."},
 {"q":"Entonces, ¿quién ha sido?","ops":["El mismo que mató a Julián… y no son ellos","Olaso, que tiene amigos en el muelle","Mateo, que conoce el callejón"],"ok":0,"mal":["","Olaso está en el calabozo desde anoche, con dos guardias en la puerta.","Mateo también está en el calabozo, con Olaso."],"bien":"Lola vio la barca, como Anselmo y como Josefa. Alguien está callando a los testigos. Y Olaso y Mateo llevan toda la noche en el calabozo."},
];
async function deduce22(){const f=d22();f.paso=f.paso||0;
  if(!f.paso){await talk('Candela','(Me siento en el taburete del tocador.) A ver. Vamos por partes, Aitor.');endTalk()}
  while(f.paso<PREG22.length){const P=PREG22[f.paso];const c=await choose('Candela',P.q,P.ops);
    if(c!==P.ok){await talk('Aitor',P.mal[c]);await talk('Candela','(No. Eso no cuadra. Lo pienso otra vez.)');endTalk();return}
    await talk('Candela',P.bien);f.paso++;save()}
  endTalk();f.deduce=1;save();
  await pista('mismo22','El mismo asesino','A Lola la atacaron de madrugada en su camerino: entró por el ventanuco y quiso ahogarla con el cojín. La salvó el portero, que llamó a las cinco. Se dejó un pañuelo con una «A». Lola vio la barca, como Anselmo y Josefa: es el mismo asesino… y no pueden ser Olaso ni Mateo.');
  persona('Olaso','Cuando atacaron a Lola, estaba en el calabozo: no pudo ser él.');
  persona('Mateo «el Rubio»','Cuando atacaron a Lola, estaba en el calabozo: no pudo ser él.');
  await despierta22()}
async function despierta22(){const f=d22();if(f.despierta)return;f.despierta=1;save();await sleep(500);
  allSel('.lolaT22',g=>g.style.display='none');allSel('.lolaS22',g=>g.style.display='');AU.sfx('paso',.3);
  await talk('Lola','(Abre los ojos. Tose.) ¿Argentina…? Ay, me falta el aire.');
  await talk('Candela','Lola, ¿viste quién era?');
  await talk('Lola','Nada. Estaba de espaldas, quitándome el maquillaje. Se apagó la luz, algo blando en la cara… y ya está. (Tiembla.) ¿Por qué a mí? Yo no le he hecho nada a nadie.');
  await talk('Candela','(Despacio.) Porque la noche del 30 estabas en las rocas, Lola. Viste la barca. Como Anselmo. Como Josefa Goñi.');
  await talk('Lola','(Se tapa la boca.) Anselmo…');endTalk();
  persona('Lola','La atacaron de madrugada en su camerino. No vio nada: le apretaron el cojín contra la cara. La noche del 30 vio la barca desde las rocas, como Anselmo y como Josefa Goñi.');
  await sleep(500);allSel('.doc22',g=>g.style.display='');AU.sfx('paso');
  await talk('Dr. Salazar','(Entra con el maletín, sin aliento.) Me ha avisado el portero. A ver, Lola, mírame. (Le toma el pulso.) Bien. Un buen susto, nada más.');
  await talk('Candela','¿Cómo está, doctor?');
  await talk('Dr. Salazar','(Le afloja el cuello de la bata y le acerca un vaso de agua.) Respira bien. Unos segundos más y no lo cuenta. Ese portero le ha salvado la vida. Que no se quede sola.');endTalk()}

// --- apagón y persecución entre los decorados ---
async function persecucion22(){const f=d22();if(f.persec)return;
  AU.sfx('golpe');await shake();
  const H=[[150,430],[285,400],[420,425],[560,392],[690,420]];
  const o=document.createElement('div');o.id='pers22';o.style.cssText='position:absolute;inset:0;z-index:60;background:#000;touch-action:none';
  o.innerHTML=`<style>#pers22 .som{animation:som22 1.6s linear forwards}@keyframes som22{from{transform:translateX(-160px)}to{transform:translateX(900px)}}#pers22 .cae{transition:transform .35s ease-in;transform-origin:660px 400px}#pers22 .lk{transition:transform 1.5s linear}</style>
  <svg viewBox="0 0 800 500" preserveAspectRatio="xMidYMid meet" style="width:100%;height:100%">
  <defs><radialGradient id="luz22"><stop offset="55%" stop-color="#000"/><stop offset="100%" stop-color="#fff"/></radialGradient><mask id="m22"><rect width="800" height="500" fill="#fff"/><circle class="foco" cx="90" cy="420" r="95" fill="url(#luz22)"/></mask></defs>
  <rect width="800" height="500" fill="#3a1c22"/><rect y="370" width="800" height="130" fill="#4a3022"/>
  <path d="M60 0q50 180 0 370h90q-40-190 10-370zM330 0q40 200-10 370h100q-30-180 10-370z" fill="#6a1e2a"/>
  <g class="cae"><path d="M660 400V190m-34 20h68m-60 190h52" stroke="#1a100a" stroke-width="10" fill="none"/><path d="M630 210q30 40 0 120h60q-25-80 4-120z" fill="#7a5a70"/></g>
  <rect class="trampa" x="705" y="432" width="80" height="34" fill="#050302" stroke="#8a6a40" stroke-width="3"/>
  ${H.map((p,k)=>`<g class="h${k}" style="display:none" transform="translate(${p[0]} ${p[1]}) rotate(${k%2?80:100})"><ellipse rx="11" ry="20" fill="#d8c8a0"/><ellipse cy="30" rx="9" ry="9" fill="#d8c8a0"/></g>`).join('')}
  <rect width="800" height="500" fill="#000" opacity=".94" mask="url(#m22)" pointer-events="none"/>
  <g class="sombra"></g><g class="perra"></g><g class="boton" style="display:none"><circle cx="680" cy="455" r="13" fill="#d8b34a" stroke="#6a5010" stroke-width="3"/><text x="680" y="461" font-size="17" text-anchor="middle" fill="#3a2a08">⚓</text></g></svg>
  <div class="txt" style="position:absolute;left:5%;right:5%;top:6%;text-align:center;font:19px Georgia,serif;color:#e8dcc8;text-shadow:0 1px 4px #000;pointer-events:none"></div>
  <button class="go" style="position:absolute;right:4%;bottom:5%;width:auto;display:none">¡Laika, a por él!</button>`;
  st.appendChild(o);
  const q=s=>o.querySelector(s),svg=q('svg'),di=t=>q('.txt').textContent=t;
  di('Se apaga la luz. Alguien sigue aquí dentro. Mueve la linterna y sigue sus pisadas.');
  await new Promise(fin=>{let n=0,perra=false,boton=false;
    const luz=e=>{const p=svg.createSVGPoint();p.x=e.clientX;p.y=e.clientY;const c=p.matrixTransform(svg.getScreenCTM().inverse());
      q('.foco').setAttribute('cx',c.x);q('.foco').setAttribute('cy',c.y);
      if(n<H.length&&Math.hypot(c.x-H[n][0],c.y-H[n][1])<55){q('.h'+n).style.display='';n++;AU.sfx('paso',.4);
        if(n===3){q('.sombra').innerHTML='<g class="som" fill="#050505"><ellipse cx="60" cy="195" rx="24" ry="28"/><path d="M28 180h66l-8-16H38zM20 225q40-22 80 0l18 140H4z"/></g>';AU.sfx('golpe');di('¡Una sombra! Un chaquetón de marino, de espaldas.')}
        if(n===H.length){q('.cae').style.transform='rotate(-70deg)';AU.sfx('golpe');shake();di('Ha tirado el perchero. ¡Va hacia la trampilla!');q('button').style.display=''}}
      if(boton&&Math.hypot(c.x-680,c.y-455)<45){boton=false;AU.sfx('pista');fin()}};
    o.addEventListener('pointerdown',luz);o.addEventListener('pointermove',luz);
    q('button').onclick=async()=>{if(perra)return;perra=true;q('button').style.display='none';
      const l=document.querySelector('svg[viewBox="0 0 124 86"]');
      q('.perra').innerHTML=`<g class="lk" style="transform:translateX(-140px)"><svg x="0" y="370" width="124" height="86" viewBox="0 0 124 86">${l?l.innerHTML:''}</svg></g>`;
      await sleep(60);q('.lk').style.transform='translateX(580px)';AU.sfx('paso');await sleep(1600);
      AU.sfx('golpe');shake();q('.trampa').setAttribute('fill','#3a2416');q('.boton').style.display='';boton=true;
      di('¡Blam! La trampilla se cierra en sus narices. Laika ladra.');await sleep(2600);fin()}});
  o.remove();
  await talk('Aitor','(Levanta el quinqué.) Se nos ha escapado por la trampilla.');
  await talk('Candela','Todavía estaba aquí. Nos ha estado mirando.');endTalk();
  f.persec=1;save();allSel('.boton22',g=>g.style.display='');
  await bubble('(Ha pasado corriendo junto a la trampilla. Mejor mirar bien por ahí.)',3200)}

// --- la Underwood de Capitanía: se escribe la frase de la nota y se compara ---
function tipo22JS(txt,x0,y){let s='';[...txt].forEach((ch,i)=>{if(ch===' ')return;const c=ch.codePointAt(0),v=((i*7+Math.trunc(y)*3+c)%3+3)%3,
  id='g18ou'+c.toString(16).padStart(4,'0')+v;s+=`<use href="#${id}" x="${(x0+i*7.8-2.2).toFixed(1)}" y="${(y-12.5).toFixed(1)}"/>`});return s}
async function aPapel22(){await bubble('Las «a» de la máquina de Olaso salen limpias. Sin la motita de arriba a la derecha que llevan todas las de la nota.',4200);
    await talk('Aitor','(Mirando por encima de tu hombro.) Misma marca, otra máquina. La nota de Anselmo no salió de aquí.');endTalk();
    await pista('underwood22','La Underwood de Capitanía','La Underwood de Olaso, en Capitanía, escribe las «a» limpias, sin la motita de la nota de Anselmo. La nota falsa no salió de aquí. En Altamar hay otra Underwood.')}
function papel22(){const f=d22();if(!f.escrito)return;
  allSel('.papel22',g=>g.innerHTML=tipo22JS('No puedo vivir',-60,-128)+tipo22JS('con esta culpa.',-60,-110)+tipo22JS('Yo empujé a',-60,-92))}

DAYS[22]=[
// ===== Periódico =====
{svg:SVG.periodico22,dark:0,tools:['mano','linterna','lupa'],cartel:'JUEVES<br>22 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p22det',tool:'lupa',x:243,y:250,w:280,h:110,act:async()=>{await bubble('Ibarra, contento: dos contrabandistas y caso cerrado. Para él, todo cuadra.',3600)}},
  {id:'p22lola',tool:'lupa',x:600,y:360,w:300,h:60,act:async()=>{await bubble('«Esta noche no canta Lola. Se ruega disculpen.» Qué raro.',3200)}},
 ],
 enter:async()=>{nar('Jueves. Olaso y Mateo, en el calabozo. Ibarra, feliz.');await sleep(2600);
   AU.sfx('toc');await shake();await sleep(250);await shake();
   await talk('Txomin','(Sin aliento, desde la puerta.) ¡Aitor! ¡Señorita! ¡La Lola, la del Café Royal! ¡La han encontrado sin sentido en su camerino! ¡Está viva!');
   await talk('Aitor','(Ya cogiendo el chaquetón.) Vamos.');endTalk();
   narBtn('Ir al Café Royal',async()=>{narPaso('La calle del Farol, a primera hora. El portero del Café Royal nos espera en la puerta, blanco como la cal.');await sleep(4200);goScene(1)})}},

// ===== El camerino =====
{svg:SVG.camerino22,pre:()=>{const f=d22();if(f.despierta){allSel('.lolaT22',g=>g.style.display='none');allSel('.lolaS22',g=>g.style.display='')}if(f.despierta)allSel('.doc22',g=>g.style.display='');if(f.persec&&!hasP('boton22'))allSel('.boton22',g=>g.style.display='')},
 salida:{btn:['Ir a Capitanía'],need:['mismo22']},dark:.1,tools:['mano','linterna','lupa'],cartel:'CAFÉ ROYAL<br>EL CAMERINO DE LOLA',
 spots:[
  {id:'lola22',tool:'mano',x:170,y:360,r:60,once:false,act:async()=>{const f=d22();
    if(!f.despierta){await bubble('Lola respira, despacio. No se despierta. Antes de nada, quiero entender qué ha pasado aquí.',3600);return}
    await talk('Lola','(Abrazándose.) Esta noche no canto, argentina. Ni esta ni en mucho tiempo.');endTalk()}},
  {id:'boton22',tool:'lupa',x:688,y:470,w:16,h:16,when:()=>!!d22().persec,act:async()=>{await bubble('Junto a la trampilla, en el suelo, un botón dorado. Lleva un ancla grabada.',3600);
    await talk('Aitor','Se le ha caído al escapar.');endTalk();allSel('.boton22',g=>g.style.display='none');
    await pista('boton22','El botón del ancla','Mientras mirábamos el camerino se apagó la luz: alguien con un chaquetón de marino huyó por la trampilla del escenario. Junto a la trampilla se le cayó un botón dorado con un ancla.')}},
  {id:'cojin22',tool:'lupa',x:56,y:360,w:70,h:40,act:async()=>{await bubble('El cojín, arrugado, con el carmín de Lola marcado en medio de la tela. Alguien se lo apretó contra la cara.',4200);
    await pista('cojin22','El cojín','El cojín del diván está arrugado y tiene marcado el carmín de Lola: intentaron ahogarla con él.')}},
  {id:'panuelo22',tool:'lupa',x:316,y:460,w:60,h:30,act:async()=>{await bubble('Un pañuelo de hombre en el suelo, de hilo bueno. En una esquina, bordada, una «A».',4200);
    await pista('panuelo22','El pañuelo con la «A»','En el suelo del camerino, un pañuelo de hombre de hilo bueno, con una «A» bordada como la de los Arrieta.')}},
  {id:'ventana22',tool:'lupa',x:552,y:150,w:100,h:160,act:async()=>{await bubble('El ventanuco del callejón, abierto. En el alféizar, barro fresco. Y en el suelo, debajo, la pisada de una bota.',4200);
    await pista('ventana22','El ventanuco','El ventanuco del camerino, que da al callejón, estaba abierto: barro fresco en el alféizar y la pisada de una bota en el suelo. Entró y salió por ahí.')}},
  {id:'tocador22',tool:'lupa',x:305,y:250,w:100,h:22,act:async()=>{await bubble('Las joyas de Lola, en el tocador, donde siempre. No falta nada. Ni una copa, ni un vaso.',3400)}},
 ],
 enter:async()=>{const f=d22();
   if(!f.dentro){f.dentro=1;save();nar('El camerino de Lola. Ella, tumbada en el diván, sin sentido; respira. El portero no se atreve a entrar.');await sleep(1800);
     await talk('El portero','A las cinco subí el carbón, llamé a la puerta… y oí la ventana. Cuando entré, estaba así. No he tocado nada.');endTalk();
     nar('Antes de que llegue nadie, quiero entender qué ha pasado aquí.<br><br><i>Busca con la lupa. Cuando lo tengas, piénsalo: «Pensar qué ha pasado».</i>')}
   else nar(f.deduce?'Lola, sentada en el diván, con una manta por los hombros.':'El camerino de Lola. Ella sigue sin sentido.');
   const a=$('#acts');
   if(!f.deduce){const b=document.createElement('button');b.className='go';b.textContent='Pensar qué ha pasado';
     b.onclick=()=>run(async()=>{if(!(hasP('cojin22')&&hasP('panuelo22')&&hasP('ventana22'))){await bubble('(Todavía no he mirado bien el cuarto.)',2600);return}await persecucion22();if(!hasP('boton22'))return;await deduce22();if(d22().deduce)b.remove()});a.appendChild(b)}
   const c=document.createElement('button');c.className='go';c.textContent='Ir a Capitanía';
   c.onclick=()=>run(async()=>{if(!hasP('mismo22')){await bubble('(Antes quiero entender qué ha pasado aquí.)',2600);return}narPaso('Si no son Olaso ni Mateo… Vamos a Capitanía. Ibarra la está registrando, y allí está la Underwood de Olaso.');await sleep(4200);goScene(2)});a.appendChild(c)}},

// ===== Capitanía =====
{svg:SVG.capitania22,pre:()=>papel22(),salida:{btn:['Volver a casa'],need:['underwood22']},dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>CAPITANÍA',
 spots:[
  {id:'ibarra22',tool:'mano',x:205,y:300,r:55,once:false,act:async()=>{const f=d22();
    if(!f.ibarra){f.ibarra=1;save();
      await talk('Comisario Ibarra','(Cerrando un cajón de golpe.) ¿Usted otra vez? Lo de la cupletista es otra cosa, señorita: un cliente celoso. Esta ciudad está llena.');
      await talk('Candela','Lola vio la barca, comisario, como Anselmo. No es un cliente celoso. Y sus dos detenidos, en su calabozo. Déjeme probar la máquina de Olaso.');
      await talk('Comisario Ibarra','(Resopla.) Pruebe. Y luego se va. Que tengo mucho que registrar.');endTalk();return}
    await talk('Comisario Ibarra','Pruebe lo que quiera, pero no me desordene más los cajones.');endTalk()}},
  {id:'maquina22',tool:'mano',x:430,y:336,r:70,once:false,act:async()=>{const f=d22();
    if(!f.ibarra){await bubble('(Mejor pedirle permiso a Ibarra antes de tocar nada.)',2600);return}
    if(f.escrito){await bubble('Ya está escrita. Ahora, a comparar.',2200);return}
    f.escrito=1;save();for(let k=0;k<14;k++){AU.sfx('tic');await sleep(90)}AU.sfx('clic');papel22();
    await bubble('Escribo la misma frase de la nota de Anselmo en la Underwood de Olaso.',3200)}},
  // solo salta al pasar la lupa justo por encima de una «a» del papel (la de «culpa» o la de «empujé a»)
  {id:'papel22a',tool:'lupa',x:475,y:251,w:12,h:14,when:()=>!!d22().escrito&&!hasP('underwood22'),act:aPapel22},
  {id:'papel22b',tool:'lupa',x:452,y:269,w:12,h:14,when:()=>!!d22().escrito&&!hasP('underwood22'),act:aPapel22},
  {id:'nota22l',tool:'lupa',x:615,y:316,w:140,h:80,act:async()=>{await bubble('La nota de Anselmo, del expediente de Ibarra. Todas sus «a» con la misma motita pegada arriba a la derecha.',3800)}},
 ],
 enter:async()=>{nar('Capitanía, patas arriba. Ibarra abre cajones y lee papeles con cara de fastidio. Sobre la mesa de Olaso, una Underwood.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!hasP('underwood22')){await bubble('(Antes, la máquina de Olaso.)',2400);return}narPaso('Salimos de Capitanía. Ibarra ni levanta la vista.');await sleep(3200);goScene(3)});a.appendChild(b)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===22).length}.<br>A Lola intentaron ahogarla. En el suelo, un pañuelo con una «A». Olaso y Mateo estaban en el calabozo. Y la nota de Anselmo no salió de la máquina de Olaso.`);
   await sleep(5200);narAdd('Ibarra ha detenido a dos contrabandistas. El asesino sigue suelto.<br><br>Mañana repaso la noche del 30 hora por hora: dónde estaba cada uno. Alguien me ha mentido.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 22 resuelto. El asesino sigue suelto.')})}},
];
