// ---------- Día 22: intentan matar a Lola ----------
const d22=()=>D(22).flags;

// --- la deducción del camerino: cinco preguntas; cada respuesta tiene que salir de lo que hemos visto ---
const PREG22=[
 {q:'¿Por dónde entró?',ops:['Por la puerta del cabaret','Por el ventanuco del callejón','Ya estaba dentro, escondido tras el biombo'],ok:1,
  mal:['El portero no se movió de la puerta en toda la noche. Por ahí no entró nadie.','','Detrás del biombo solo hay vestidos… y el suelo, limpio. El barro está en otro sitio.'],
  bien:'Por el ventanuco: barro en el alféizar y una pisada debajo, en el suelo.'},
 {q:'¿Cómo la dejó sin sentido?',ops:['De un golpe en la cabeza','Con un pañuelo empapado en algo','Con algo en la copa'],ok:1,
  mal:['No tiene ni un chichón. Y Lola no recuerda ningún golpe.','','En el tocador no hay ninguna copa. Ni un vaso.'],
  bien:'Con el pañuelo del suelo: huele dulzón, como la ampolla rota de las rocas del faro.'},
 {q:'¿Y después?',ops:['Intentó ahogarla con el cojín','Le pinchó detrás de la oreja','Le robó y se fue'],ok:1,
  mal:['El cojín está en su sitio y ella respira bien.','','No falta nada: las joyas siguen en el tocador.'],
  bien:'Un pinchazo detrás de la oreja. Como a Julián.'},
 {q:'¿Por qué sigue viva?',ops:['Se equivocó de dosis','Lo interrumpieron','Nunca quiso matarla, solo asustarla'],ok:1,
  mal:['Quien sabe pinchar detrás de la oreja sabe cuánto poner.','','Nadie se cuela por una ventana con un pañuelo y una aguja para asustar.'],
  bien:'El portero llamó a la puerta con el carbón a las cinco, oyó la ventana y entró. El que fuera no pudo acabar: se llevó la jeringa y salió por donde había venido.'},
 {q:'Entonces, ¿quién ha sido?',ops:['Olaso, que tiene amigos en el muelle','Mateo, que conoce el callejón','El mismo que mató a Julián… y no son ellos'],ok:2,
  mal:['Olaso está en el calabozo desde anoche, con dos guardias en la puerta.','Mateo también está en el calabozo, con Olaso.',''],
  bien:'El mismo método que con Julián: el mismo asesino. Y Olaso y Mateo llevan toda la noche en el calabozo.'},
];
async function deduce22(){const f=d22();f.paso=f.paso||0;
  if(!f.paso){await talk('Candela','(Me siento en el taburete del tocador.) A ver. Vamos por partes, Aitor.');endTalk()}
  while(f.paso<PREG22.length){const P=PREG22[f.paso];const c=await choose('Candela',P.q,P.ops);
    if(c!==P.ok){await talk('Aitor',P.mal[c]);await talk('Candela','(No. Eso no cuadra. Lo pienso otra vez.)');endTalk();return}
    await talk('Candela',P.bien);f.paso++;save()}
  endTalk();f.deduce=1;save();
  await pista('mismo22','El mismo asesino','A Lola la atacaron de madrugada en su camerino: entró por el ventanuco, la durmió con un pañuelo dulzón y le pinchó detrás de la oreja, como a Julián. La salvó el portero, que llamó a las cinco. Es el mismo asesino… y no pueden ser Olaso ni Mateo: llevan toda la noche en el calabozo.');
  persona('Olaso','Cuando atacaron a Lola, estaba en el calabozo: no pudo ser él.');
  persona('Mateo «el Rubio»','Cuando atacaron a Lola, estaba en el calabozo: no pudo ser él.');
  await despierta22()}
async function despierta22(){const f=d22();if(f.despierta)return;f.despierta=1;save();await sleep(500);
  allSel('.lolaT22',g=>g.style.display='none');allSel('.lolaS22',g=>g.style.display='');AU.sfx('paso',.3);
  await talk('Lola','(Abre los ojos. Se lleva la mano a la nuca.) ¿Argentina…? Ay, la cabeza.');
  await talk('Candela','Lola, ¿viste quién era?');
  await talk('Lola','Nada. Estaba de espaldas, quitándome el maquillaje. Un trapo en la cara, un olor dulce… y ya está. (Tiembla.) ¿Por qué a mí? Yo no le he hecho nada a nadie.');
  await talk('Candela','(Despacio.) Porque la noche del 30 estabas en las rocas, Lola. Viste la barca. Como Anselmo. Como Josefa Goñi.');
  await talk('Lola','(Se tapa la boca.) Anselmo…');endTalk();
  persona('Lola','La atacaron de madrugada en su camerino. No vio nada: un trapo con olor dulce en la cara. La noche del 30 vio la barca desde las rocas, como Anselmo y como Josefa Goñi.');
  await sleep(500);allSel('.doc22',g=>g.style.display='');AU.sfx('paso');
  await talk('Dr. Salazar','(Entra con el maletín, sin aliento.) Me ha avisado el portero. A ver, Lola, mírame. (Le toma el pulso.) Bien. Un buen susto, nada más.');
  await talk('Candela','Tiene un pinchazo detrás de la oreja, doctor.');
  await talk('Dr. Salazar','(Le aparta el pelo un segundo.) Un alfiler del moño, señorita. En los camerinos pasa cada día. (Cierra el maletín.) Que descanse y que coma algo.');endTalk()}

// --- la Underwood de Capitanía: se escribe la frase de la nota y se compara ---
function tipo22JS(txt,x0,y){let s='';[...txt].forEach((ch,i)=>{if(ch===' ')return;const c=ch.codePointAt(0),v=((i*7+Math.trunc(y)*3+c)%3+3)%3,
  id='g18ou'+c.toString(16).padStart(4,'0')+v;s+=`<use href="#${id}" x="${(x0+i*7.8-2.2).toFixed(1)}" y="${(y-12.5).toFixed(1)}"/>`});return s}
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
{svg:SVG.camerino22,pre:()=>{const f=d22();if(f.despierta){allSel('.lolaT22',g=>g.style.display='none');allSel('.lolaS22',g=>g.style.display='')}if(f.despierta)allSel('.doc22',g=>g.style.display='')},
 salida:{btn:['Ir a Capitanía'],need:['mismo22']},dark:.1,tools:['mano','linterna','lupa'],cartel:'CAFÉ ROYAL<br>EL CAMERINO DE LOLA',
 spots:[
  {id:'lola22',tool:'mano',x:170,y:360,r:60,once:false,act:async()=>{const f=d22();
    if(!f.despierta){await bubble('Lola respira, despacio. No se despierta. Antes de nada, quiero entender qué ha pasado aquí.',3600);return}
    await talk('Lola','(Abrazándose.) Esta noche no canto, argentina. Ni esta ni en mucho tiempo.');endTalk()}},
  {id:'pinchazo22',tool:'lupa',x:66,y:340,w:56,h:46,when:()=>!d22().despierta,act:async()=>{await bubble('Detrás de la oreja de Lola, bajo el pelo, un pinchazo de aguja. Como el de Julián. Y aquí no hay ninguna jeringa.',4400);
    await pista('pinchazo22','Un pinchazo detrás de la oreja','Lola tiene un pinchazo de aguja detrás de la oreja, bajo el pelo, como el de Julián. En el camerino no hay ninguna jeringa: se la llevó.')}},
  {id:'panuelo22',tool:'lupa',x:316,y:460,w:60,h:30,act:async()=>{await bubble('Un pañuelo blanco en el suelo. Huele dulzón, mareante… como la ampolla rota que encontró Laika en las rocas del faro el primer día.',4600);
    await pista('panuelo22','El pañuelo dulzón','En el suelo del camerino, un pañuelo blanco que huele dulzón y mareante, como la ampolla rota de las rocas del faro. Con él la dejaron sin sentido.')}},
  {id:'ventana22',tool:'lupa',x:552,y:150,w:100,h:160,act:async()=>{await bubble('El ventanuco del callejón, abierto. En el alféizar, barro fresco. Y en el suelo, debajo, la pisada de una bota.',4200);
    await pista('ventana22','El ventanuco','El ventanuco del camerino, que da al callejón, estaba abierto: barro fresco en el alféizar y la pisada de una bota en el suelo. Entró y salió por ahí.')}},
  {id:'tocador22',tool:'lupa',x:370,y:250,w:260,h:40,act:async()=>{await bubble('Las joyas de Lola, en el tocador, donde siempre. No falta nada. Ni una copa, ni un vaso.',3400)}},
 ],
 enter:async()=>{const f=d22();
   if(!f.dentro){f.dentro=1;save();nar('El camerino de Lola. Ella, tumbada en el diván, sin sentido; respira. El portero no se atreve a entrar.');await sleep(1800);
     await talk('El portero','A las cinco subí el carbón, llamé a la puerta… y oí la ventana. Cuando entré, estaba así. No he tocado nada.');endTalk();
     nar('Antes de que llegue nadie, quiero entender qué ha pasado aquí.<br><br><i>Busca con la lupa. Cuando lo tengas, piénsalo: «Pensar qué ha pasado».</i>')}
   else nar(f.deduce?'Lola, sentada en el diván, con una manta por los hombros.':'El camerino de Lola. Ella sigue sin sentido.');
   const a=$('#acts');
   if(!f.deduce){const b=document.createElement('button');b.className='go';b.textContent='Pensar qué ha pasado';
     b.onclick=()=>run(async()=>{if(!(hasP('pinchazo22')&&hasP('panuelo22')&&hasP('ventana22'))){await bubble('(Todavía no he mirado bien el cuarto.)',2600);return}await deduce22();if(d22().deduce)b.remove()});a.appendChild(b)}
   const c=document.createElement('button');c.className='go';c.textContent='Ir a Capitanía';
   c.onclick=()=>run(async()=>{if(!hasP('mismo22')){await bubble('(Antes quiero entender qué ha pasado aquí.)',2600);return}narPaso('Si no son Olaso ni Mateo… Vamos a Capitanía. Ibarra la está registrando, y allí está la Underwood de Olaso.');await sleep(4200);goScene(2)});a.appendChild(c)}},

// ===== Capitanía =====
{svg:SVG.capitania22,pre:()=>papel22(),salida:{btn:['Volver a casa'],need:['underwood22']},dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>CAPITANÍA',
 spots:[
  {id:'ibarra22',tool:'mano',x:205,y:300,r:55,once:false,act:async()=>{const f=d22();
    if(!f.ibarra){f.ibarra=1;save();
      await talk('Comisario Ibarra','(Cerrando un cajón de golpe.) ¿Usted otra vez? Lo de la cupletista es otra cosa, señorita: un cliente celoso. Esta ciudad está llena.');
      await talk('Candela','El mismo pinchazo que Julián, comisario. Y sus dos detenidos, en su calabozo. Déjeme probar la máquina de Olaso.');
      await talk('Comisario Ibarra','(Resopla.) Pruebe. Y luego se va. Que tengo mucho que registrar.');endTalk();return}
    await talk('Comisario Ibarra','Pruebe lo que quiera, pero no me desordene más los cajones.');endTalk()}},
  {id:'maquina22',tool:'mano',x:430,y:336,r:70,once:false,act:async()=>{const f=d22();
    if(!f.ibarra){await bubble('(Mejor pedirle permiso a Ibarra antes de tocar nada.)',2600);return}
    if(f.escrito){await bubble('Ya está escrita. Ahora, a comparar.',2200);return}
    f.escrito=1;save();for(let k=0;k<14;k++){AU.sfx('tic');await sleep(90)}AU.sfx('clic');papel22();
    await bubble('Escribo la misma frase de la nota de Anselmo en la Underwood de Olaso.',3200)}},
  {id:'papel22l',tool:'lupa',x:430,y:266,w:120,h:110,when:()=>!!d22().escrito,act:async()=>{await bubble('Las «a» de la máquina de Olaso salen limpias. Sin la motita de arriba a la derecha que llevan todas las de la nota.',4200);
    await talk('Aitor','(Mirando por encima de tu hombro.) Misma marca, otra máquina. La nota de Anselmo no salió de aquí.');endTalk();
    await pista('underwood22','La Underwood de Capitanía','La Underwood de Olaso, en Capitanía, escribe las «a» limpias, sin la motita de la nota de Anselmo. La nota falsa no salió de aquí. En Altamar hay otra Underwood.')}},
  {id:'nota22l',tool:'lupa',x:615,y:316,w:140,h:80,act:async()=>{await bubble('La nota de Anselmo, del expediente de Ibarra. Todas sus «a» con la misma motita pegada arriba a la derecha.',3800)}},
 ],
 enter:async()=>{nar('Capitanía, patas arriba. Ibarra abre cajones y lee papeles con cara de fastidio. Sobre la mesa de Olaso, una Underwood.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!hasP('underwood22')){await bubble('(Antes, la máquina de Olaso.)',2400);return}narPaso('Salimos de Capitanía. Ibarra ni levanta la vista.');await sleep(3200);goScene(3)});a.appendChild(b)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===22).length}.<br>A Lola la atacaron como a Julián: un pañuelo dulzón y un pinchazo detrás de la oreja. Olaso y Mateo estaban en el calabozo. Y la nota de Anselmo no salió de la máquina de Olaso.`);
   await sleep(5200);narAdd('Ibarra ha detenido a dos contrabandistas. El asesino sigue suelto.<br><br>Mañana, la noche del 30, minuto a minuto. Alguien tiene que haber mentido.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 22 resuelto. El asesino sigue suelto.')})}},
];
