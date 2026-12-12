// ---------- Día 11: el faro por dentro ----------
const d11=()=>D(11).flags;
// --- la lente: cuatro anillos de prismas; al girar uno, el de dentro gira hacia el mismo lado y el de fuera, al revés ---
const LENTE_INI=[2,3,2,3]; // 0 arriba, 1 al mar (derecha), 2 abajo, 3 tierra
function lentePinta(){const g=d11().giros||[0,0,0,0];for(let i=0;i<4;i++)allSel(`.anillo[data-i="${i}"]`,e=>e.style.transform=`rotate(${(LENTE_INI[i]+g[i])*90}deg)`);
  if(d11().lente){allSel('.haz11',e=>e.style.opacity=1);allSel('.lamp11',e=>e.style.fill='#fff2b0')}}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.linterna11||busy)return;const f=d11();if(f.lente)return;const[x,y]=rel(e),d=Math.hypot(x-400,y-250);
  let best=-1,bd=17;[150,118,86,54].forEach((r,i)=>{if(Math.abs(d-r)<bd){bd=Math.abs(d-r);best=i}});if(best<0)return;
  f.giros=f.giros||[0,0,0,0];f.giros[best]++;if(best<3)f.giros[best+1]++;if(best>0)f.giros[best-1]--;AU.sfx('clic');save();lentePinta();
  if(!f.acople){f.acople=1;save();bubble('Vaya… al girar un anillo, los de al lado también se mueven. Y no todos hacia el mismo lado.')}
  if(f.giros.every((g,i)=>((LENTE_INI[i]+g)%4+4)%4===1))run(lenteLista)},true);
async function lenteLista(){const f=d11();f.lente=1;save();await sleep(500);AU.sfx('golpe');lentePinta();await sleep(1600);
  await talk('Anselmo','(Desde abajo, a voces.) ¡Luz! ¡Hay luz, por todos los santos!');endTalk();
  nar('La lámpara prende y el haz sale a barrer la bahía, como cada noche desde hace cuarenta años.');narBtn('Bajar con Anselmo',()=>goScene(1))}

// --- abajo: Candela se sienta con Anselmo y Aitor se va a la estufa ---
async function sentarse11(){await sleep(500);
  await talk('Anselmo','(Se quita la pipa de la boca y nos mira de otra manera.) Siéntese, señorita. Creo que tengo que contárselo a alguien.');endTalk();
  document.querySelectorAll('.vmov').forEach(g=>{g.style.transition='transform 2.4s ease-in-out';g.style.transform=`translateX(${g.dataset.dx}px)`});
  await sleep(2600);swapSvg(SVG.faroSalaC);await sleep(600);await charla11()}
async function charla11(){const f=d11();
  await talk('Anselmo','Usted me ha devuelto la luz. Dos noches a oscuras… y la Marina ya me tenía el relevo buscado.');
  await talk('Candela','¿Por qué se apagó?');
  await talk('Anselmo','Se atascó, dice la Marina. Cuarenta años subiendo esa escalera y nunca se había atascado. (Mira hacia arriba y no dice más.)');
  const ops=['¿Vio el coche de los Arrieta esa noche?','¿Conocía a Don Julián?','¿Vio algo raro la noche del 30?'];
  for(;;){const c=await choose('Candela','(¿Qué le pregunto?)',ops);
    if(c===0){await talk('Anselmo','¿Un coche? Hija, yo no oigo ni la galerna. Y desde aquí la carretera no se ve. Coche, carro o procesión: si no lo veo, para mí no existe.');
      persona('Anselmo','No oyó ni vio ningún coche la noche del 30: está medio sordo y desde el faro no se ve la carretera.');continue}
    if(c===1){await talk('Anselmo','Todo el mundo le conocía. A veces bajaba a fumar a las rocas, él solo, a mirar el mar. Pero esa noche no le vi llegar… y eso es lo que no me cuadra. Por el camino del faro no vino nadie.');
      persona('Anselmo','Don Julián a veces bajaba a fumar a las rocas, pero la noche del 30 no le vio llegar por el camino.');continue}
    break}
  await talk('Anselmo','(Baja la voz.) A la pleamar, a eso de las dos menos diez, subí a limpiar los cristales. Abajo, junto a las rocas, había una luz verde en el agua. Un farol verde.');
  await talk('Anselmo','Una barca. Sin motor: iba a remo, despacito, sin hacer ruido. Los pescadores no salen así, señorita. Nadie sale así a esas horas.');
  await talk('Candela','¿De quién era la barca?');
  await talk('Anselmo','(Se queda un rato callado.) Creo que lo sé. Pero creer no es saber, señorita. Esa barca se arrimó a las rocas con la marea alta, de noche y a remo: tuvo que rozar. Mañana, con la bajamar, esa roca queda al aire y bajo a mirarla. Si es lo que me temo, allí estará la marca. Y entonces le digo el nombre.');
  await talk('Aitor','(Desde la estufa, sin volverse.) ¿Y por qué no se lo cuenta a Ibarra?');
  await talk('Anselmo','¿A Ibarra? (Se ríe sin ganas.) Ibarra ya tiene a su culpable. ¿Y quién va a creer a un farero viejo y sordo contra quien yo me sé? Sin la prueba, no digo un nombre. Venga mañana y se lo enseño.');
  await talk('Anselmo','(Señala el diario con la pipa.) Lo apunté ahí, a mi manera. Mírelo si quiere.');endTalk();
  f.charla=1;save();
  persona('Anselmo','La noche del 30, a la pleamar (hacia la 1:50), vio una luz verde en el agua junto a las rocas: una barca a remo, sin motor. Cree saber de quién era, pero quiere bajar a las rocas con la bajamar a buscar la prueba. Promete decirme el nombre mañana.');
  await pista('anselmo11','Lo que vio el farero','La noche del 30, a la pleamar (hacia la 1:50), Anselmo vio desde el faro un farol verde en el agua, junto a las rocas: una barca a remo, sin motor. No vio llegar a Don Julián por el camino del faro. Cree saber de quién era la barca, pero antes de decir un nombre quiere bajar a las rocas con la bajamar a buscar la prueba. Me lo enseñará mañana.');
  salaFin11()}
function salaFin11(){nar('Anselmo vuelve a encender la pipa. Le tiemblan las manos. Aitor no se separa de la estufa, pero no le quita ojo a la escalera.');
  const a=$('#acts');a.innerHTML='';const b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
  b.onclick=()=>run(async()=>{if(!found('tarjeta11')){await bubble('(Antes de irme… esa tarjeta de morse de la pared. Algo me dice que debería apuntarla.)');return}
    narPaso('Bajamos del faro con el sol ya cayendo. A nuestra espalda, la luz se enciende y empieza a girar. Anselmo nos mira desde la puerta hasta que doblamos la curva.');await sleep(5000);goScene(4)});a.appendChild(b)}

// --- por la noche: el faro habla en morse ---
const MORSE={A:'.-',B:'-...',C:'-.-.',D:'-..',E:'.',F:'..-.',G:'--.',H:'....',I:'..',J:'.---',K:'-.-',L:'.-..',M:'--',N:'-.',O:'---',P:'.--.',Q:'--.-',R:'.-.',S:'...',T:'-',U:'..-',V:'...-',W:'.--',X:'-..-',Y:'-.--',Z:'--..'};
const MORSE_TXT='<div style="text-align:left;font-family:\'Special Elite\',monospace;font-size:15px;line-height:1.7;color:#2a2a4a;columns:2"><b>Tarjeta de morse del faro</b><br>'+Object.entries(MORSE).map(([l,c])=>`${l} &nbsp;${c.replace(/\./g,'·').replace(/-/g,'—')}`).join('<br>')+'<br><br><i>Punto: destello corto.<br>Raya: destello largo.</i></div>';
let morseTok=0;
function morse11(){const U=380,seq=[],pal=['ME','VIGILAN'];
  pal.forEach((p,wi)=>[...p].forEach((ch,ci)=>[...MORSE[ch]].forEach((s,si)=>{seq.push([1,s==='.'?U:U*3]);
    const ultS=si===MORSE[ch].length-1,ultL=ci===p.length-1;seq.push([0,!ultS?U:!ultL?U*3:wi<pal.length-1?U*7:U*14])})));
  const tok=++morseTok;let k=0;const paso=()=>{if(tok!==morseTok||!SC||SC.svg!==SVG.noche11)return;const[on,ms]=seq[k%seq.length];allSel('.destello',e=>e.style.opacity=on?1:.08);k++;setTimeout(paso,ms)};paso()}
function ventanaUI11(){const a=$('#acts');a.innerHTML='';
  const i=document.createElement('input');i.id='morseIn';i.placeholder='Lo que dice el faro';i.autocomplete='off';i.style.cssText='width:100%;box-sizing:border-box;padding:10px;font-size:17px;font-family:Georgia;margin-bottom:8px;border:1px solid #c9a24a;background:#f3ead4;color:#2a1a0c;text-transform:uppercase';a.appendChild(i);
  const b=document.createElement('button');b.className='go';b.textContent='Eso es lo que dice';b.onclick=()=>run(morseComprueba);a.appendChild(b);
  const t=document.createElement('button');t.className='go';t.textContent='Mirar la tarjeta de morse';t.onclick=()=>docShow(MORSE_TXT);a.appendChild(t)}
async function morseComprueba(){const v=($('#morseIn').value||'').toUpperCase().normalize('NFD').replace(/[^A-Z]/g,'');
  if(!v){await bubble('Primero tengo que apuntar lo que dicen los destellos.');return}
  if(v!=='MEVIGILAN'){bubble('No… eso no tiene sentido. Vuelve a mirar los destellos, uno a uno: cortos y largos.');return}
  const f=d11();f.morse=1;save();morseTok++;allSel('.destello',e=>e.style.opacity=.08);
  await pista('morse11b','El mensaje del faro','A medianoche, el faro repitió un mensaje en morse, una y otra vez: «ME VIGILAN». Anselmo no tiene a nadie más a quien decírselo.');
  nocheFin11()}
function nocheFin11(){nar(`«ME VIGILAN».<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===11).length}.<br>Anselmo vio una barca con un farol verde junto a las rocas, a la pleamar. Alguien lo sabe. Y Anselmo lo sabe también.`);
  narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 11 resuelto. El faro vuelve a dar luz.')})}

DAYS[11]=[
// ===== Periódico =====
{svg:SVG.periodico11,dark:0,tools:['mano','linterna','lupa'],cartel:'DOMINGO<br>11 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p11faro',tool:'lupa',x:539,y:250,w:280,h:110,act:async()=>{await bubble('Dos noches sin luz… justo desde que murió Don Julián. Y el farero vive allí arriba, solo.',4600)}},
  {id:'p11breve',tool:'lupa',x:539,y:432,w:280,h:44,act:async()=>{await bubble('«Ese hombre ha visto algo.» Por una vez, ojalá Doña Puri tenga razón.',4000)}},
 ],
 enter:async()=>{nar('Domingo. Las campanas de San Pedro llaman a misa de diez. Aitor lee el periódico en voz alta mientras se le enfría el café: Íñigo ha dormido en el calabozo.<br><br><i>Trece kilómetros: por El Monte… o por el faro. Y el faro lleva dos noches apagado.</i>');
   narBtn('Ir al faro',async()=>{narPaso('El camino del faro sube entre rocas. De día y sin luz, el faro parece un dedo muerto apuntando al cielo. La puerta de abajo está entornada.');await sleep(5000);goScene(1)})}},

// ===== La sala del faro =====
{svg:SVG.faroSala,salida:{btn:['Volver a casa'],need:['anselmo11','morse11','diario11']},dark:.05,tools:['mano','linterna','lupa','laika','eki'],cartel:'ALTAMAR<br>EL FARO, POR DENTRO',
 laika:()=>({x:740,act:async()=>{await bubble('Laika se planta al pie de la escalera de caracol, olfatea el primer peldaño y gruñe bajito. Por ahí ha subido alguien que no huele a farero.',5000);d11().olfato=1;save()}}),
 spots:[
  {id:'anselmo11',tool:'mano',x:480,y:370,r:60,once:false,act:async()=>{const f=d11();
    if(f.charla){await talk('Anselmo','Mañana, señorita, con la bajamar. Sin la prueba no digo un nombre.');endTalk();return}
    if(f.lente)return;
    await talk('Anselmo','(Haciéndose bocina con la mano.) ¿Eh? ¡Hable más alto, que no la oigo!');
    await talk('Candela','¡Que si podemos hablar con usted!');
    await talk('Anselmo','¿Hablar? ¡Si esta noche no hay luz, la Marina me echa a la calle! Esa lente lleva dos días trabada y yo ya no tengo dedos para tanto anillo. No tengo tiempo para señoritas.');
    await talk('Aitor','(Me susurra.) Ofrécete a subir. Con lo que te gustan a ti los cacharros.');endTalk()}},
  {id:'tarjeta11',tool:'lupa',x:195,y:116,w:70,h:92,act:async()=>{await bubble('Una tarjeta de morse, amarillenta de tanto tabaco. Cada letra, sus puntos y sus rayas. La copio en la libreta.',4600);
    await pista('morse11','La tarjeta de morse del faro','Copiada de la pared del faro: A ·—  B —···  C —·—·  D —··  E ·  F ··—·  G ——·  H ····  I ··  J ·———  K —·—  L ·—··  M ——  N —·  O ———  P ·——·  Q ——·—  R ·—·  S ···  T —  U ··—  V ···—  W ·——  X —··—  Y —·——  Z ——··. Punto: destello corto. Raya: destello largo.')}},
  {id:'diarioF11',tool:'mano',x:368,y:362,r:34,once:false,act:async()=>{if(!d11().charla){await talk('Anselmo','¡Eso no se toca, que es el diario del faro!');endTalk();return}goScene(3)}},
  {id:'escalera11',tool:'mano',x:745,y:250,r:60,once:false,act:async()=>{const f=d11();if(f.lente){await bubble('Arriba, la luz ya gira.',2600);return}
    if(!f.ofrece){f.ofrece=1;save();await talk('Candela','Anselmo, ¿me deja subir a ver esa lente?');await talk('Anselmo','(Resopla.) Suba, suba. Total, ya estoy despedido.');endTalk()}
    goScene(2)}},
 ],
 enter:async()=>{const f=d11();
   if(f.charla){swapSvg(SVG.faroSalaC);salaFin11();return}
   if(f.lente){nar('Abajo, Anselmo nos espera sentado a la mesa.');await sentarse11();return}
   nar('La sala de abajo del faro: piedra, salitre y olor a tabaco de pipa. Un catre, una estufa de hierro, una mesa con un candil… y, sentado, un viejo con gorra de farero que ni nos ha oído entrar.<br><br>Al fondo, la escalera de caracol sube hasta la linterna.')}},

// ===== La linterna: la lente =====
{svg:SVG.linterna11,pre:()=>lentePinta(),dark:0,tools:['mano'],cartel:'ALTAMAR<br>LA LINTERNA DEL FARO',
 enter:async()=>{const f=d11();lentePinta();
   if(f.lente){nar('La luz gira. Anselmo ya no tendrá que irse.');narBtn('Bajar',()=>goScene(1));return}
   nar('Arriba, la gran lente: cuatro anillos de prismas de latón, cada uno con su muesca dorada. Están trabados, cada uno mirando a un sitio.<br><br><i>Toca un anillo para girarlo. Todas las muescas tienen que mirar al mar.</i>');
   const a=$('#acts'),v=document.createElement('button');v.className='go';v.textContent='Bajar';v.onclick=()=>goScene(1);a.appendChild(v)}},

// ===== El diario del faro =====
{svg:SVG.diario11,pre:()=>{if(found('limon11'))allSel('.limon',e=>e.style.opacity=1)},dark:0,tools:['mano','linterna','lupa'],
 spots:[
  {id:'olor11',tool:'lupa',x:560,y:320,w:200,h:170,act:async()=>{await bubble('El papel está arrugado, como si se hubiera mojado y secado. Y huele… a limón.',4200)}},
  {id:'limon11',tool:'linterna',x:560,y:320,w:200,h:170,act:async()=>{allSel('.limon',e=>e.style.opacity=1);
    await bubble('¡Letras! Con el calor de la luz van saliendo, marrones: escrito con zumo de limón. Anselmo no quería que nadie lo leyera.',5200);
    await pista('diario11','El diario del farero','En la página del 30, escrito con zumo de limón: «1:50. Pleamar. Farol verde junto a las rocas. Una barca a remo. No era de pescadores».')}},
 ],
 enter:async()=>{nar(found('limon11')?'«1:50. Pleamar. Farol verde junto a las rocas…»':'El diario del faro: encendidos, apagados, vientos. La página del 30 está casi en blanco.');
   narBtn('Dejar el diario',()=>goScene(1))}},

// ===== Esa noche, desde la ventana =====
{svg:SVG.noche11,dark:.35,tools:['mano'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{const f=d11();if(f.morse){nocheFin11();return}
   nar('Aitor ha salido de ronda. Laika y Eki duermen junto al fogón. Por la ventana entra la luz del faro, encendido otra vez.<br><br>Pero esta noche no gira. Se apaga y se enciende: destellos cortos y largos, una y otra vez, siempre los mismos.');
   morse11();ventanaUI11()}},
];
FACES['Anselmo']=FACE_ANSELMO;
