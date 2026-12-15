// ---------- Día 16: la conservera y la cripta ----------
const d16=()=>D(16).flags;
// --- las latas de muestra: llenas (sordas), dos vacías (huecas enteras) y una con doble fondo (sorda arriba, hueca abajo) ---
const LATA_VACIAS=[3,9],LATA_DOBLE=6;
const lataXY=i=>[58+(i%4)*48,152+Math.floor(i/4)*66];
// cada 3 latas abiertas sin acierto, Aitor las recoloca revueltas: la lata que hay en cada sitio cambia
const lataId=i=>{const p=d16().perm;return p?p[i]:i};
function lataSuena(i,abajo){i=lataId(i);if(i===LATA_DOBLE)return abajo?'hueco':'sordo';return LATA_VACIAS.includes(i)?'hueco':'sordo'}
function revuelve16(){const f=d16(),p=[...Array(12).keys()];for(let k=11;k>0;k--){const j=Math.floor(Math.random()*(k+1));[p[k],p[j]]=[p[j],p[k]]}f.perm=p;f.ultima=null;save()}
async function fallaLata16(){const f=d16();f.abiertas=(f.abiertas||0)+1;save();if(f.abiertas%3)return;
  await talk('Aitor','Como sigamos abriendo latas, Remedios nos manda a la cárcel a nosotros. (Recoloca las que quedan en la estantería, todas revueltas.) Ya está. Y ahora ya no sé cuál es cuál.');
  await talk('Candela','(Así no. Hay que escuchar las latas, no abrirlas a lo loco.)');endTalk();
  AU.sfx('arrastre');revuelve16();$('#btnLata16')?.remove()}
function golpe16(x,y,txt){const k=K(),d=document.createElement('div');d.textContent=txt;d.style.cssText=`position:absolute;left:${x*k}px;top:${y*k}px;transform:translate(-50%,-100%);font-family:Georgia;font-style:italic;font-size:${Math.max(12,14*k)}px;color:#f3ead4;text-shadow:0 1px 3px #000,0 0 6px #000;pointer-events:none;z-index:7;transition:opacity .6s,transform .6s`;st.appendChild(d);
  requestAnimationFrame(()=>{d.style.transform='translate(-50%,-160%)'});setTimeout(()=>{d.style.opacity=0},700);setTimeout(()=>d.remove(),1400)}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.oficina16||busy||tool!=='mano'||d16().lata)return;if(!st.contains(e.target)&&e.target!==st)return;
  const[x,y]=rel(e);for(let i=0;i<12;i++){const[lx,ly]=lataXY(i);if(x>=lx-4&&x<=lx+34&&y>=ly-4&&y<=ly+42){e.stopPropagation();
    const abajo=y>ly+19,son=lataSuena(i,abajo);AU.sfx(son==='hueco'?'clinc':'toc');golpe16(lx+15,ly-4,son==='hueco'?'tonc… hueco':'toc… sordo');d16().ultima=i;save();botonLata16();return}}},true);
// el botón de abrir aparece solo después del primer golpe
function botonLata16(){if($('#btnLata16'))return;const a=$('#acts'),b=document.createElement('button');b.id='btnLata16';b.className='go';b.textContent='Abrir la última lata golpeada';b.onclick=()=>run(abrirLata16);a.insertBefore(b,a.firstChild)}
async function abrirLata16(){const f=d16(),i=f.ultima==null?null:lataId(f.ultima);if(i==null){await bubble('(Primero tendré que dar unos golpecitos a las latas. Arriba y abajo.)',3600);return}
  if(LATA_VACIAS.includes(i)){await talk('Aitor','(La abre con la navaja.) Vacía. Del todo: arriba y abajo. Remedios me va a cobrar la lata.');endTalk();await fallaLata16();return}
  if(i!==LATA_DOBLE){await talk('Aitor','(La abre.) Bonito del Norte. Del bueno. (Se lo come con los dedos.) Por la causa.');endTalk();await fallaLata16();return}
  f.lata=1;save();AU.sfx('cerradura');
  await talk('Aitor','(Abre la lata. Arriba, bonito en aceite. Hurga con la navaja… y el fondo se levanta.) ¡Doble fondo!');
  await talk('Candela','Picadura de tabaco… y esto. (Una rueda de latón, con dos discos y unos símbolos.) Los mismos del libro de envíos de la oficina.');endTalk();
  objeto({id:'rueda16',i:'⚙️',t:'Rueda de cifrado',d:'De latón, escondida en el doble fondo de una lata de muestra de la conservera. Dos discos: destinos y símbolos.'});
  await pista('lata16','La lata de doble fondo','En las latas de muestra de la conservera Arrieta: una con doble fondo. Arriba, bonito; debajo, picadura de tabaco y una rueda de cifrado de latón con los símbolos del libro de envíos. Julián sacaba contrabando en sus propias latas.');
  narBtn('Usar la rueda con el libro de envíos',()=>goScene(2))}
// --- la rueda de cifrado: se gira el disco de dentro; el número bajo la flecha roja es el día que zarpa la Esperanza ---
const RUEDA_EXT=['EN PUERTO','DEVUELTO','GETARIA','BAYONA','SAN JUAN','BIARRITZ','ENTREGA DE M.','PASAIA'],RUEDA_INT=['✶◆✶','◆◆✶','✶✶◆','◆✶◆','✶✶✶','◆◆◆','✶◆◆','◆✶✶'];
function ruedaPinta16(){const r=d16().giro||0;allSel('.disco16',g=>g.style.transform=`rotate(${r*45}deg)`)}
function gira16(n){const f=d16();f.giro=((f.giro||0)+n+8)%8;save();AU.sfx('clic');ruedaPinta16()}
const lee16=s=>{const r=d16().giro||0;return RUEDA_EXT[(RUEDA_INT.indexOf(s)+r)%8]};
async function leerRueda16(){const r=d16().giro||0,l=['✶◆✶','◆◆✶','✶✶◆','◆✶◆'].map(lee16);
  await bubble(`12-XI: ${l[0]}. 19-XI: ${l[1]}. 26-XI: ${l[2]}. 30-XI, sin cajas: ${l[3]}.`,5200);
  if(r!==3){const f=d16();f.malas=(f.malas||0)+1;save();
    await talk('Candela','(Frunce el ceño.) No… Así no tiene sentido. La rueda no está bien puesta. Tiene que haber una forma de saber dónde va el disco.');
    if(f.malas%2===0){await talk('Aitor','(Mira la vela, ya muy gastada.) Candela, se nos acaba la vela. Y Remedios dijo que a las once, fuera. (Sin querer, golpea la mesa y el disco gira solo.) …Vaya.');
      AU.sfx('clic');f.giro=[1,2,4,5,6,7][Math.floor(Math.random()*6)];save();ruedaPinta16();
      await talk('Candela','(Así no. Probar a ciegas no sirve. ¿Qué dice el centro de la rueda?)')}
    endTalk();return}
  const f=d16();f.rueda=1;save();
  await talk('Candela','Bayona, San Juan de Luz, Biarritz… Francia. Tabaco en las latas de bonito, a Francia. Y el 30, sin cajas: «Entrega de M.».');
  await talk('Aitor','¿M.? (Se rasca la barba.) M. de Mateo. El Rubio llevaba años cargando esas cajas en el muelle. Y amenazó a Don Julián delante de medio puerto.');
  await talk('Candela','O M. de cualquier cosa.');
  await talk('Aitor','O M. de Mateo.');endTalk();
  persona('Mateo «el Rubio»','El libro de envíos de la conservera, descifrado, dice que la noche del 30 había una «Entrega de M.». Mateo cargaba esas cajas en el muelle.');
  await pista('rueda16','El libro de envíos, descifrado','Con la rueda de la lata (bien puesta: el disco en el 6, el día que zarpa la Esperanza): 12-XI Bayona · 19-XI San Juan de Luz · 26-XI Biarritz · 30-XI, sin cajas: «ENTREGA DE M.». Julián pasaba tabaco a Francia en sus latas. ¿Quién es M.?');
  narBtn('Dejar la rueda',()=>goScene(1))}

DAYS[16]=[
// ===== Periódico =====
{svg:SVG.periodico16,dark:0,tools:['mano','linterna','lupa'],cartel:'VIERNES<br>16 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p16envios',tool:'lupa',x:243,y:250,w:280,h:110,act:async()=>{await bubble('«Los envíos a Francia, suspendidos.» ¿Envíos de qué? El libro de la conservera, con sus símbolos… sigue en mi libreta sin descifrar.',5000)}},
  {id:'p16cem',tool:'lupa',x:539,y:250,w:280,h:110,act:async()=>{await bubble('El cementerio se asoma a las rocas del faro. No lo sabía.',3200)}},
 ],
 enter:async()=>{nar('Viernes. Niebla espesa. Aitor ha hablado con Doña Remedios: esta noche, cuando se vayan las obreras, nos deja entrar en la oficina de la conservera.<br><br><i>El libro de envíos de la oficina, con sus estrellas y sus rombos. Algo escondía Julián.</i>');
   narBtn('Ir a la conservera',async()=>{narPaso('A las nueve, la conservera está a oscuras. Remedios nos abre la puerta lateral, nos da una vela y se va sin decir nada.');await sleep(5000);goScene(1)})}},

// ===== La oficina de la conservera =====
{svg:SVG.oficina16,salida:{btn:['Ir al cementerio'],need:['lata16','rueda16','retrato16']},dark:.1,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>LA OFICINA DE LA CONSERVERA',
 spots:[
  {id:'retrato16',tool:'lupa',x:480,y:110,w:80,h:100,act:async()=>{await bubble('Un retrato antiguo: Doña Leonor, joven, casi sonriendo, con un bebé en brazos. Abajo, una fecha: «30-XI-1907». El 30 de noviembre.',5200);
    await pista('retrato16','El retrato de Leonor','En la oficina de la conservera, un retrato de Doña Leonor de joven con un bebé en brazos. Fecha: «30-XI-1907». Don Julián lo tenía colgado en su oficina, pero en el palacete nadie ha mencionado nunca a ese niño.')}},
  {id:'calendario16',tool:'lupa',x:345,y:110,w:110,h:110,act:async()=>{await bubble('Un calendario de mareas de diciembre. Un día marcado con un círculo rojo: el 6. Al pie: «○ zarpa la Esperanza». La barca de Don Julián.',5000)}},
  {id:'envios16',tool:'lupa',x:520,y:362,w:60,h:24,act:async()=>{await bubble('El libro de envíos de la conservera, el de la oficina, a la vista de cualquiera: fechas, cajas… y los destinos en estrellas y rombos. Sin la clave, no hay manera.',4600)}},
 ],
 enter:async()=>{const f=d16();
   nar(f.rueda?'La oficina, a la luz de la vela. Ya sé lo que decía el libro.':f.lata?'La rueda de cifrado, en mi gabardina.':'La oficina de Doña Remedios. En la estantería, doce latas de muestra de «Bonito del Norte», todas iguales.<br><br><i>Dales golpecitos con la mano, arriba y abajo, y escucha.</i>');
   const a=$('#acts');
   if(!f.lata){if(f.ultima!=null)botonLata16()}
   else if(!f.rueda){const b=document.createElement('button');b.className='go';b.textContent='Usar la rueda con el libro de envíos';b.onclick=()=>goScene(2);a.appendChild(b)}
   const v=document.createElement('button');v.className='go';v.textContent='Ir al cementerio';
   v.onclick=()=>run(async()=>{if(!hasP('rueda16')){await bubble(f.lata?'(Antes quiero saber qué dice ese libro.)':'(Aquí hay algo escondido. Lo noto.)',3200);return}
     narPaso('Salimos de madrugada. Aitor quiere pasar por el cementerio: dice que el viejo Juanito, el sepulturero, no duerme nunca y se sabe la vida de todo Altamar.');await sleep(5000);goScene(3)});a.appendChild(v)}},

// ===== La rueda de cifrado =====
{svg:SVG.rueda16,pre:()=>ruedaPinta16(),dark:0,tools:['mano'],
 enter:async()=>{ruedaPinta16();nar('La rueda, junto al libro de envíos. En el centro, grabado: «el día que zarpa la Esperanza». Arriba, una flecha roja.<br><br><i>Gira el disco de dentro. Luego, léelo.</i>');
   const a=$('#acts');[['⟲ Girar',()=>gira16(-1)],['⟳ Girar',()=>gira16(1)],['Leer el libro con la rueda',()=>run(leerRueda16)],['Dejar la rueda',()=>goScene(1)]].forEach(([t,fn])=>{const b=document.createElement('button');b.className='go';b.textContent=t;b.onclick=fn;a.appendChild(b)})}},

// ===== La cripta =====
{svg:SVG.cripta16,salida:{btn:['Volver a casa'],need:['tumba16','leonor16']},dark:0,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>EL CAMPOSANTO DEL ACANTILADO',
 spots:[
  {id:'tumba16',tool:'lupa',x:360,y:440,w:64,h:52,act:async()=>{await bubble('«Ignacio Arrieta Echeverría. 30-XI-1907. Un día de vida.» El hijo de Leonor y Julián. Murió un 30 de noviembre. Como su padre, veinte años después. A sus pies, cera de vela, gruesa: alguien estuvo aquí mucho rato. Y no hace tanto.',8000);
    await pista('tumba16','La tumba del bebé','En el camposanto del acantilado hay una tumba pequeña: «Ignacio Arrieta Echeverría. 30-XI-1907. Un día de vida». El hijo de Leonor y Julián murió un 30 de noviembre.')}},
  {id:'juanito16',tool:'mano',x:470,y:390,r:60,once:false,act:async()=>{const f=d16();
    if(f.juanito){await talk('Juanito','Ya le he dicho lo que vi. Y lo que no vi, porque me dormí, que uno ya tiene sus años.');endTalk();return}
    await talk('Juanito','(Levanta el farol.) ¿Quién anda ahí a estas horas? Ah, el sereno. Y compañía. Aquí los vivos vienen poco, hijo.');
    await talk('Candela','¿Viene alguien a la tumba pequeña?');
    await talk('Juanito','Doña Leonor. Cada 30 de noviembre, de noche, desde hace veinte años. Con su vela y su rosario, delante del angelito. No falla nunca. Viene sola, sin decírselo a nadie: Don Julián no la acompañó ni una vez. Ahora ya da igual.');
    await talk('Candela','¿Y este año? ¿La noche del 30?');
    await talk('Juanito','También. La vi llegar a la una, con su vela, como siempre. (Se rasca la cabeza.) Lo que no sé es cuándo se fue. Me quedé traspuesto en la caseta y cuando abrí el ojo eran las cuatro y ya no estaba.');
    await talk('Aitor','(En voz baja.) Candela… el cementerio está encima de las rocas del faro. Por el acantilado se baja en cinco minutos.');
    await talk('Juanito','(Baja la voz.) A Don Julián lo amortajé yo. Cuarenta años sacando ahogados de esas rocas, hijo: llegan con la boca llena de arena y las uñas rotas de agarrarse. Este venía limpio. Como si se hubiera caído ya muerto.');
    await talk('Juanito','Se lo dije al comisario. Me mandó a cavar. (Escupe.) Si el comisario no quiere mirar, que mire la señorita. El sábado, antes del alba, yo estaré aquí.');endTalk();
    f.juanito=1;save();
    persona('Doña Leonor','Cada 30 de noviembre va de noche al cementerio, a la tumba de su hijo muerto en 1907. La noche del 30 llegó a la una; el sepulturero se durmió y no sabe cuándo se fue. El cementerio está a cinco minutos de las rocas del faro.');
    await pista('leonor16','La noche de Leonor','El sepulturero vio llegar a Doña Leonor al cementerio la noche del 30 a la una, como cada año, a rezar ante la tumba de su hijo. Se quedó dormido y no sabe cuándo se fue. El cementerio está encima de las rocas del faro: se baja en cinco minutos. Leonor no tiene coartada… y lo calló.')}},
 ],
 enter:async()=>{nar('El camposanto de Altamar, en lo alto del acantilado: lápidas torcidas, cruces de hierro y, abajo, el mar en calma con la luna. Al otro lado de la bahía gira la luz del faro. El viejo Juanito se acerca con su farol. A nuestros pies, una tumba pequeña, con flores secas.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!(hasP('tumba16')&&hasP('leonor16'))){await bubble('(Esa tumba pequeña… y el sepulturero. No me voy sin saber.)',3400);return}
     narPaso('Subimos del cementerio con el día clareando. Desde arriba, entre la niebla, se ven las rocas del faro. Muy cerca. Demasiado cerca.');await sleep(5000);goScene(4)});a.appendChild(b)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Aitor duerme por fin; ha sido una noche larga. Laika y Eki, junto al fogón.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===16).length}.<br>Julián pasaba tabaco a Francia en latas de bonito. Y el 30, sin cajas, había una «entrega de M.». Mateo cargaba esas cajas.`);
   await sleep(5000);narAdd('Y Leonor. Veinte años rezando sola, cada 30 de noviembre, a un hijo del que en el palacete nadie habla. Esa noche estaba a cinco minutos de las rocas, sola, y nadie sabe cuándo se fue.<br><br>¿Pena… o tapadera?');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 16 resuelto. Leonor, sin coartada.')})}},
];
FACES['Juanito']=FACE_JUANITO;
