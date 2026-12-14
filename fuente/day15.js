// ---------- Día 15: el cuco de la calle del Farol ----------
const d15=()=>D(15).flags;
// --- el mecanismo del cuco: ruedas que tienen que engranar justas, sin chocar y girando hacia el lado bueno ---
const CUCO={S:1.7,O:[170,215],ejes:{M:[0,0],A:[50,0],B:[95.3,8.0],L:[81.3,-33.7],H:[133.4,-9.8]},piezas:[16,20,22,26,28],rM:30,tol:1.0};
const ejeXY=k=>[CUCO.O[0]+CUCO.ejes[k][0]*CUCO.S,CUCO.O[1]+CUCO.ejes[k][1]*CUCO.S];
const CUCO_BAND=(()=>{let x=18;return CUCO.piezas.map(r=>{x+=r*CUCO.S;const p=[Math.round(x*10)/10,437];x+=r*CUCO.S+6;return p})})();
const bandejaXY=i=>CUCO_BAND[i];
let cucoDrag=null,cucoAnim=0;const cucoAng={};
function cucoEstado(){const f=d15();f.ruedas=f.ruedas||{};return f.ruedas} // eje -> índice de pieza
function cucoPinta(){const r=cucoEstado(),en={};Object.entries(r).forEach(([k,i])=>en[i]=k);
  CUCO.piezas.forEach((p,i)=>{const k=en[i],[x,y]=k?ejeXY(k):bandejaXY(i);
    allSel(`.rueda15[data-i="${i}"]`,g=>g.setAttribute('transform',`translate(${x} ${y})`))});
}
// qué pasa al dar cuerda
function cucoEvalua(){const r=cucoEstado(),g={M:CUCO.rM,B:18,H:24};Object.entries(r).forEach(([k,i])=>g[k]=CUCO.piezas[i]);
  const ks=Object.keys(g),mesh={};ks.forEach(k=>mesh[k]=[]);
  for(let i=0;i<ks.length;i++)for(let j=i+1;j<ks.length;j++){const p=ks[i],q=ks[j],[px,py]=CUCO.ejes[p],[qx,qy]=CUCO.ejes[q],d=Math.hypot(px-qx,py-qy),s=g[p]+g[q];
    if(d<s-CUCO.tol)return{res:'choca',par:[p,q]};if(Math.abs(d-s)<=CUCO.tol){mesh[p].push(q);mesh[q].push(p)}}
  const w={M:1},cola=['M'];while(cola.length){const p=cola.pop();for(const q of mesh[p]){const v=-w[p]*g[p]/g[q];if(q in w){if(Math.abs(w[q]-v)>1e-6)return{res:'bloqueo'}}else{w[q]=v;cola.push(q)}}}
  if(!('H' in w))return{res:'nollega',w};if(w.H<0)return{res:'reves',w};return{res:'ok',w}}
function cucoGira(w,ms){cancelAnimationFrame(cucoAnim);const t0=performance.now();let last=t0;
  const paso=t=>{const dt=(t-last)/1000;last=t;
    Object.entries(w).forEach(([k,v])=>{cucoAng[k]=(cucoAng[k]||0)+v*120*dt;const i=(k==='M'||k==='B'||k==='H')?k:cucoEstado()[k];allSel(`.rueda15[data-i="${i}"] .giro15`,g=>g.setAttribute('transform',`rotate(${cucoAng[k]})`))});
    if('H' in w){cucoAng.aguja=(cucoAng.aguja||0)+w.H*40*dt;allSel('.aguja15',g=>g.style.transform=`rotate(${cucoAng.aguja}deg)`)}
    if(t-t0<ms&&SC&&SC.svg===SVG.cuco15)cucoAnim=requestAnimationFrame(paso)};cucoAnim=requestAnimationFrame(paso)}
// la etiqueta de Albisu: esquema del mecanismo con las distancias entre ejes; los dientes de las dos ruedas que faltan, borrados
async function etiqueta15(){const E=CUCO.ejes,sx=x=>40+x*2.2,sy=y=>130+y*2.2,n={M:'30',A:'··',L:'··',B:'18',H:'24'};
  const lin=[['M','A',50],['A','L',46],['L','B',44],['B','H',42]].map(([p,q,dd])=>{const[x1,y1]=E[p],[x2,y2]=E[q];return `<line x1="${sx(x1)}" y1="${sy(y1)}" x2="${sx(x2)}" y2="${sy(y2)}" stroke="#7a6a4a" stroke-width="1.5" stroke-dasharray="4 3"/><text x="${(sx(x1)+sx(x2))/2}" y="${(sy(y1)+sy(y2))/2-6}" text-anchor="middle" font-size="13" fill="#2a2a4a" font-style="italic">${dd}</text>`}).join('');
  const ejes=Object.entries(E).map(([k,[x,y]])=>`<circle cx="${sx(x)}" cy="${sy(y)}" r="16" fill="none" stroke="#3a2a14" stroke-width="2"/><text x="${sx(x)}" y="${sy(y)+5}" text-anchor="middle" font-size="14" font-weight="bold" fill="#3a2a14">${n[k]}</text>`+(n[k]==='··'?`<ellipse cx="${sx(x)}" cy="${sy(y)}" rx="20" ry="13" fill="#a8946a" opacity=".55"/>`:'')).join('');
  await docShow(`<div style="font-family:Georgia;color:#2a1a0c;text-align:center"><b>RELOJERÍA ALBISU · ALTAMAR</b><br><i style="font-size:13px">Tren de rodaje. Dientes de cada rueda y distancia entre ejes, en líneas.</i><br><svg viewBox="0 0 400 200" style="width:100%;max-width:420px;background:#e8dcbc;margin-top:8px">${lin}${ejes}<text x="${sx(E.M[0])}" y="${sy(E.M[1])+34}" text-anchor="middle" font-size="11" fill="#5a4a2a">pesa</text><text x="${sx(E.H[0])}" y="${sy(E.H[1])+34}" text-anchor="middle" font-size="11" fill="#5a4a2a">agujas</text></svg><br><span style="font-size:12px">(Dos manchas de humedad tapan dos números.)</span></div>`);
  const f=d15();if(!f.etiq){f.etiq=1;save();await talk('Aitor','Albisu apuntaba la distancia entre ejes. Es lo que se hace: dos ruedas que se muerden, sus dientes suman justo esa distancia. Ni uno más, ni uno menos.');endTalk()}}
async function darCuerda15(){const e=cucoEvalua();AU.sfx('arrastre');
  if(e.res==='choca'){cucoGira({},10);await talk('Aitor','(Tira de la cadena y no se mueve nada.) Esa rueda no cabe: choca con la de al lado. Así se atasca todo.');endTalk();return}
  if(e.res==='bloqueo'){await talk('Aitor','Se ha trabado. Tres ruedas mordiéndose en corro no pueden girar: una quiere ir para un lado y otra para el otro.');endTalk();return}
  if(e.res==='nollega'){cucoGira(e.w,1800);await sleep(900);await talk('Aitor',Object.keys(e.w).length>1?'Algo gira, pero la fuerza no llega a las agujas. Alguna no muerde: o se queda corta o le falta compañera.':'La de la pesa gira sola. Esa no muerde con nada.');endTalk();return}
  if(e.res==='reves'){cucoGira(e.w,2600);await sleep(1200);await talk('Aitor','¡Va para atrás, como los cangrejos! Cada rueda gira al revés que la de al lado… y con estas, las agujas acaban al revés que la pesa.');endTalk();return}
  // ¡funciona!
  const f=d15();f.cuco=1;save();cucoGira(e.w,6000);await sleep(1500);AU.sfx('clic');await sleep(300);AU.sfx('clic');
  await talk('Aitor','(Se le ilumina la cara.) ¡Anda! ¡Ya anda! Escucha el péndulo… tic, tac. Esto es música, Candela.');
  endTalk();await sleep(400);AU.sfx('clic');
  await talk('Doña Engracia','(Con las manos juntas, emocionada.) ¡Canta! Ay, hijo, qué manos. Ya verá qué tortilla.');
  await talk('Candela','Doña Engracia, ¿cómo venía el doctor esa noche?');
  await talk('Doña Engracia','Calado hasta los huesos y oliendo a puerto, el pobre. Venía de atender a un pescador que se había abierto la mano con un anzuelo en el muelle. Nos lo contó mientras se lavaba. Qué hombre: de un herido a un parto, sin parar.');
  await talk('Aitor','(En voz baja.) A ese hombre no le da tiempo ni a dormir.');endTalk();
  persona('Dr. Salazar','Llegó al parto calado y oliendo a puerto: dijo que venía de atender en el muelle a un pescador que se había abierto la mano con un anzuelo.');
  await pista('cuco15','El pescador herido','Doña Engracia, agradecida por el cuco: el doctor Salazar llegó al parto calado y oliendo a puerto porque venía de curar en el muelle a un pescador que se había abierto la mano con un anzuelo. Después, a las tres, el parto.');
  nar('El cuco vuelve a cantar en la calle del Farol.');const a=$('#acts');a.innerHTML='';const v=document.createElement('button');v.className='go';v.textContent='Colgar el reloj';v.onclick=()=>goScene(1);a.appendChild(v)}
// arrastrar ruedas de la bandeja a los ejes (y quitarlas tocándolas)
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.cuco15||busy||tool!=='mano'||d15().cuco)return;if(!st.contains(e.target)&&e.target!==st)return;
  const[x,y]=rel(e),r=cucoEstado(),en={};Object.entries(r).forEach(([k,i])=>en[i]=k);
  let best=-1,bd=1e9;CUCO.piezas.forEach((p,i)=>{const k=en[i],[gx,gy]=k?ejeXY(k):bandejaXY(i),rad=p*CUCO.S,d=Math.hypot(x-gx,y-gy);if(d<rad&&d<bd){bd=d;best=i}});
  if(best<0)return;e.stopPropagation();cucoDrag={i:best,x0:x,y0:y,mov:false,de:en[best]||null}},true);
document.addEventListener('pointermove',e=>{if(!cucoDrag)return;const[x,y]=rel(e);if(Math.hypot(x-cucoDrag.x0,y-cucoDrag.y0)>6)cucoDrag.mov=true;
  if(cucoDrag.mov)allSel(`.rueda15[data-i="${cucoDrag.i}"]`,g=>g.setAttribute('transform',`translate(${x} ${y})`))});
['pointerup','pointercancel'].forEach(t=>document.addEventListener(t,e=>{if(!cucoDrag)return;const c=cucoDrag;cucoDrag=null;const r=cucoEstado();
  if(c.de)delete r[c.de];
  if(c.mov){const[x,y]=rel(e);let eje=null,bd=40;['A','L'].forEach(k=>{const[ex,ey]=ejeXY(k),d=Math.hypot(x-ex,y-ey);if(d<bd){bd=d;eje=k}});
    if(eje){r[eje]=c.i;AU.sfx('clic')}}
  save();cucoPinta()}));

function lolaMira15(m){allSel('.lolaM',g=>g.style.display=g.dataset.m===m?'':'none')}
DAYS[15]=[
// ===== Periódico =====
{svg:SVG.periodico15,dark:0,tools:['mano','linterna','lupa'],cartel:'JUEVES<br>15 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p15nino',tool:'lupa',x:539,y:250,w:280,h:110,act:async()=>{await bubble('«Puntual como un reloj.» A las tres, en la calle del Farol, el doctor estaba trayendo un niño al mundo.',4600)}},
  {id:'p15breve',tool:'lupa',x:539,y:432,w:280,h:44,act:async()=>{await bubble('Partos, muertos y el dispensario. El doctor está en todas partes.',3600)}},
 ],
 enter:async()=>{nar('Jueves. Por fin amaina. Aitor desayuna con el periódico abierto por la página de los ecos del barrio.<br><br><i>Si el doctor estaba en un parto a las tres, ¿quién iba en esa barca a las dos menos diez?</i>');
   narBtn('Ir a la calle del Farol',async()=>{narPaso('La calle del Farol de día es otra: ropa tendida, críos jugando, y los faroles rojos apagados. En el número 7 vive la comadrona.');await sleep(5000);goScene(1)})}},

// ===== La casa del parto =====
{svg:SVG.casaParto,salida:{btn:['Ir al camerino de Lola'],need:['cuco15','parto15']},pre:()=>{if(d15().cuco)allSel('.pendCuco15',g=>g.classList.add('a-pendulo'))},dark:.05,tools:['mano','linterna','lupa','laika','eki'],cartel:'ALTAMAR<br>LA CASA DEL PARTO',
 laika:()=>({x:120,act:async()=>{await bubble('Laika se queda en la puerta, muy formal, sin entrar. Sabe que aquí hay un bebé durmiendo.',4000)}}),
 ekiSpots:[
  {who:'Doña Engracia',x:540,y:330,act:async()=>{await bubble('Eki se sienta a los pies de Doña Engracia, que le da un cantito de pan sin dejar de doblar pañales.',4200);ekiLog('Doña Engracia','le da pan a escondidas: buena gente.')}},
  {who:'La madre',x:470,y:320,act:async()=>{await bubble('Eki se acerca a la cama muy despacito, olfatea la mantita del crío y se tumba al lado, a vigilar.',4200);ekiLog('La madre','se tumba junto a la cama, a cuidar del crío.')}},
 ],
 spots:[
  {id:'engracia15',tool:'mano',x:540,y:330,r:60,once:false,act:async()=>{const f=d15();
    if(!f.eng){f.eng=1;save();
      await talk('Doña Engracia','(Bajito, para no despertar al crío.) Pasen, pasen, pero sin hacer ruido. ¿Vienen por lo del doctor? Ya vino el comisario a preguntar.');
      await talk('Candela','¿A qué hora llegó el doctor Salazar la noche del 30?');
      await talk('Doña Engracia','A las tres en punto, hija: lo marcaba ese reloj. Lo vio toda la escalera, que estaban los vecinos en el rellano. Venía calado, con la nochecita que hacía, pero trajo al crío como un ángel.');
      await talk('Doña Engracia','(Señala el cuco.) Y ese, desde aquella noche, no ha vuelto a cantar. Con el portazo del comisario, digo yo.');
      await talk('Aitor','(Con los ojos brillantes.) ¿Me deja echarle un vistazo, señora? Los relojes son lo mío.');
      await talk('Doña Engracia','Todo suyo, hijo. Si me lo arregla, le hago una tortilla.');endTalk();
      persona('Doña Engracia','La comadrona de la calle del Farol. Dice que el doctor Salazar llegó al parto a las tres en punto, por su reloj de cuco, con la escalera entera de testigos.');
      persona('Dr. Salazar','La noche del 30 atendió un parto en la calle del Farol: llegó a las tres en punto según el cuco de la comadrona, calado, y la escalera entera lo vio.');
      await pista('parto15','El parto de las tres','Doña Engracia, la comadrona, confirma que el doctor Salazar llegó al parto de la calle del Farol a las tres en punto, según su reloj de cuco, con los vecinos de testigos. Venía calado..');return}
    await talk('Doña Engracia',f.cuco?'¡Y canta! Ay, hijo, la tortilla es suya cuando quiera.':'Si me arregla el cuco, la tortilla es suya.');endTalk()}},
  {id:'cuco15p',tool:'mano',x:330,y:150,r:60,once:false,act:async()=>{if(!d15().eng){await bubble('(Primero hablaré con la comadrona.)',2600);return}if(d15().cuco){AU.sfx('clic');await bubble('El cuco, colgado en su sitio. Tic, tac.',2600);return}goScene(2)}},
  {id:'madre15',tool:'mano',x:470,y:320,r:40,once:false,act:async()=>{await talk('La madre','(Medio dormida, con el niño en brazos.) El doctor… qué manos tenía. Y qué frías. Venía helado de la calle.');endTalk()}},
 ],
 enter:async()=>{const f=d15();nar(f.cuco?'El cuco vuelve a cantar. Doña Engracia ya está batiendo los huevos de la tortilla.':'Un cuarto humilde y caliente. La madre dormita con el recién nacido; Doña Engracia dobla pañales junto a la cama. En la pared, un reloj de cuco parado.<br><br>Las perras se quedan en la puerta.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Ir al camerino de Lola';
   b.onclick=()=>run(async()=>{if(!hasP('parto15')){await bubble('(Primero, lo que vine a preguntar: el parto.)',3000);return}if(!d15().cuco){await bubble('(Aitor no se va de aquí sin arreglar ese cuco. Lo conozco.)',3400);return}
     narPaso('Bajamos la calle del Farol hasta el cabaret. A esta hora el portero barre la entrada y nos deja pasar sin preguntar. Lola se calló algo el otro día.');await sleep(5000);goScene(3)});a.appendChild(b)}},

// ===== El mecanismo del cuco =====
{svg:SVG.cuco15,pre:()=>cucoPinta(),dark:0,tools:['mano'],
 enter:async()=>{cucoPinta();const f=d15();
   if(f.cuco){cucoGira(cucoEvalua().w||{},8000);nar('El cuco, ya montado. Tic, tac.');const v=document.createElement('button');v.className='go';v.textContent='Colgar el reloj';v.onclick=()=>goScene(1);$('#acts').appendChild(v);return}
   if(!f.rota){f.rota=1;save();await talk('Aitor','(Descuelga el cuco y le quita la tapa de atrás.) Ya decía yo. Mira esta rueda: le faltan tres dientes, partidos de cuajo. Y la de su lado, la loca, ni está: se habrá caído al tirar fuerte de la cadena.');
     await talk('Doña Engracia','Mi Eusebio, que en paz descanse, tenía un cuco igual. Ahí guardo las ruedas que le sobraron. (Le da una lata de galletas.)');
     await talk('Aitor','Pues hay que dar con las dos que faltan. Y a ojo no vale: si no muerden justas, o se atascan o patinan.');endTalk()}
   nar('Faltan dos ruedas: la de la pesa y la «loca» de arriba. En la lata, las de repuesto.<br><br><i>Arrastra las ruedas a los ejes vacíos (tocándolas, vuelven a la lata). En la tapa, la etiqueta del relojero.</i>');
   const a=$('#acts');[['Mirar la etiqueta',()=>run(etiqueta15)],['Dar cuerda',()=>run(darCuerda15)],['Colgar el reloj',()=>goScene(1)]].forEach(([t,fn])=>{const b=document.createElement('button');b.className='go';b.textContent=t;b.onclick=fn;a.appendChild(b)})}},

// ===== El camerino de Lola =====
{svg:SVG.camerino15,salida:{btn:['Volver a casa'],need:['lola15']},
 ekiSpots:[
  {who:'Lola',x:260,y:330,act:async()=>{await bubble('Eki va derecha a Lola y le apoya la cabeza en la rodilla, como la otra vez. Lola le rasca detrás de las orejas sin dejar de mirarse al espejo.',4600);ekiLog('Lola','le cae bien: se deja rascar detrás de las orejas.')}},
 ],pre:()=>lolaMira15(d15().lola?'cara':'espejo'),dark:.1,tools:['mano','linterna','lupa','laika','eki'],
 laika:()=>({x:230,act:async()=>{await bubble('Laika olfatea el abrigo de Lola, colgado en el biombo, y estornuda. Huele a sal… y a algas.',4200);d15().olfato=1;save()}}),
 spots:[
  {id:'lola15',tool:'mano',x:260,y:330,r:110,once:false,act:async()=>{const f=d15();
    if(f.lola){await talk('Lola','Ya se lo he dicho todo. Y no quiero acabar como el farero.');endTalk();return}
    lolaMira15('espejo');await talk('Lola','(Sin volverse del espejo.) Otra vez la argentina. Ya te lo dije: le esperé en el faro, no vino, me volví. Eso es todo.');
    await talk('Candela','Eso dijo. Dos veces. Como quien se lo quiere creer.');
    for(;;){const c=await choose('Candela','(¿Qué le enseño?)',['La carta de Julián: «te espero en el faro a la una»','La nota escondida de Anselmo','El cabo cortado de las rocas']);
      if(c===1){await talk('Candela','Anselmo, el farero, escribió esto antes de morir: «La barca del farol verde… Si me pasa algo, que no se lo crean». Lo vio. Y lo colgaron.');
        lolaMira15('cara');await talk('Lola','(Se le cae la borla de los polvos. Se vuelve despacio, blanca.) El farero… ¿también la vio?');
        await talk('Lola','(Baja la voz.) No me volví y ya. A eso de las dos menos diez vi una luz verde en el agua. Un farol verde, en una barca que venía a remo, despacito, pegada a las rocas. Un hombre con chaquetón y gorra de marino, de los del puerto, de espaldas, remando. Me dio un miedo… Salí corriendo y no paré hasta aquí.');
        await talk('Lola','Por eso dije «eso es todo». Si él lo vio y yo lo vi… ¿quién es la siguiente?');break}
      await talk('Lola',c===0?'Esa carta ya me la enseñaste. Ya te dije que fui. Y que me volví.':'¿Un cabo? ¿Tengo yo cara de marinero?');await talk('Candela','(Piensa. Qué la haría hablar: que no es la única que lo vio.)')}
    endTalk();f.lola=1;save();
    persona('Lola','Al saber que Anselmo también lo vio, cuenta lo que callaba: hacia la 1:50 vio un farol verde en una barca a remo pegada a las rocas, con un hombre de chaquetón y gorra de marino remando de espaldas. Tiene miedo.');
    await pista('lola15','Lo que vio Lola','Lola no se volvió y ya, como dijo: mientras esperaba a Julián en las rocas, hacia la 1:50 vio un farol verde en una barca a remo, pegada a las rocas, con un hombre de chaquetón y gorra de marino remando de espaldas. Lo mismo que vio Anselmo.')}},
 ],
 enter:async()=>{nar('El camerino de Lola, con su espejo de bombillas y su biombo. Lola se empolva sin mirarnos.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!hasP('lola15')){await bubble('(Lola dijo «eso es todo» dos veces. Hoy no me voy sin el resto.)',3400);return}
     narPaso('Salimos a la calle del Farol cuando encienden los faroles rojos. Aitor va silbando: ha arreglado un cuco y le deben una tortilla.');await sleep(5000);goScene(4)});a.appendChild(b)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Aitor ha salido de ronda. Laika y Eki duermen junto al fogón.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===15).length}.<br>El doctor estaba en un parto a las tres, con toda la escalera de testigos, y antes curando a un pescador. Uno menos.<br><br>Y el de la barca llevaba chaquetón y gorra de marino. Como Olaso. Como medio puerto.`);
   await sleep(5000);narAdd('Lola vio lo mismo que Anselmo: un farol verde, una barca a remo, un hombre de espaldas con gorra de marino.<br><br>Y Anselmo está muerto. ¿Sabrá alguien que Lola también lo vio?');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 15 resuelto. El cuco vuelve a cantar.')})}},
];
FACES['Doña Engracia']=FACE_ENGRACIA;
