// ---------- Día 18: donde siempre ----------
const d18=()=>D(18).flags;
function boton18(){const f=d18();if(!(f.paco&&f.nota)||$('#btnSigue18'))return;const a=$('#acts'),b=document.createElement('button');b.id='btnSigue18';b.className='go';b.textContent='Seguir a Mateo';
  b.onclick=()=>run(async()=>{narPaso('Salimos a la calle. Al fondo de la Ribera, bajo una farola, un pelo rubio que se aleja.');await sleep(3500);goScene(3)});a.appendChild(b)}

// --- seguir a Mateo por la calle de la Ribera: la calle avanza con nosotros.
// Mateo anda; a veces se para a encender un pitillo… y mira atrás. Si nos ve movernos, o quietos bajo una farola (fuera de un portal), nos pilla.
// Si nos acercamos demasiado, nos oye; si nos quedamos atrás, lo perdemos.
const M18={W:1900,far:[560,930,1240,1560],por:[760,1270,1450,1680],puerta:1780,cp:[120]};// si te pilla, se vuelve al principio
const S18={run:false,walk:false,mx:420,nx:120,st:'anda',t:0,next:3,last:0,ps:0,pm:0,cam:0};
const luz18=x=>M18.far.some(f=>Math.abs(x-f)<75)&&!M18.por.some(p=>Math.abs(x-p)<34);
// nuestras piernas: el pie de apoyo va hacia atrás a la misma velocidad a la que avanzamos (no patina);
// el otro se levanta y pasa adelante. Cadera escondida bajo el abrigo/vestido; rodilla hacia delante.
const PZ18={A:{H:-44,w:6.5,pie:7,ws:3.6},C:{H:-50,w:3.4,pie:6,ws:2.6}};
function pierna18(z,p){const L=-z.H,S=L*.38,a=Math.hypot(L-z.ws/2,S/2)/2+.2;let fx,fy=0;
  if(p<.5)fx=S/2-S*p*2;else{const q=(p-.5)*2;fx=-S/2+S*(1-Math.cos(Math.PI*q))/2;fy=-L*.12*Math.sin(Math.PI*q)}
  fy-=z.ws/2;const dx=fx,dy=fy-z.H,d=Math.min(Math.hypot(dx,dy),2*a-.01),ux=dx/Math.hypot(dx,dy),uy=dy/Math.hypot(dx,dy),al=d/2,h=Math.sqrt(Math.max(0,a*a-al*al)),
  kx=ux*al+uy*h,ky=z.H+uy*al-ux*h;
  return `M0 ${z.H}L${kx.toFixed(1)} ${ky.toFixed(1)}L${fx.toFixed(1)} ${fy.toFixed(1)}M${(fx-1.5).toFixed(1)} ${fy.toFixed(1)}h${z.pie}`}
function piernas18(anda){for(const k of ['A','C']){const z=PZ18[k],L=-z.H,D=L*.84;let pa,pb;
  if(anda){const ph=((S18.nx%D)+D)%D/D;pa=pierna18(z,ph);pb=pierna18(z,(ph+.5)%1)}else{pa=pierna18(z,.5-.1);pb=pierna18(z,.1)}
  allSel(`.pz${k}18 .lgA18`,e=>{e.setAttribute('d',pa);e.setAttribute('stroke-width',z.w)});allSel(`.pz${k}18 .lgB18`,e=>{e.setAttribute('d',pb);e.setAttribute('stroke-width',z.w)})}}
function sigue18Pinta(){S18.cam=Math.max(0,Math.min(M18.W-800,S18.nx-230));
  allSel('.mundo18',e=>e.style.transform=`translate(${-S18.cam}px,0px)`);allSel('.fondo18',e=>e.style.transform=`translate(${-S18.cam*.35}px,0px)`);
  allSel('.mS18',e=>e.style.transform=`translate(${S18.mx}px,446px)`);
  const am=S18.st==='anda'?Math.sin(S18.mx/13)*20:0;
  allSel('.mS18 .pA18',e=>e.setAttribute('transform',`rotate(${am.toFixed(1)})`));allSel('.mS18 .pB18',e=>e.setAttribute('transform',`rotate(${(-am).toFixed(1)})`));
  piernas18(S18.walk);
  allSel('.mS18 .vuelta18',e=>e.style.transform=S18.st==='mira'?'scale(-1,1)':'');
  allSel('.mS18 .cerilla18',e=>e.style.display=S18.st==='para'?'inline':'none');
  allSel('.nS18',e=>e.style.transform=`translate(${S18.nx}px,446px)`)}
function salida18(cp){S18.nx=cp;S18.mx=cp+300;S18.st='anda';S18.t=0;S18.next=2.4+Math.random()*2;S18.walk=false;d18().cp=cp;save();sigue18Pinta()}
async function pillado18(txt){S18.run=false;S18.walk=false;sigue18Pinta();await bubble(txt,3600);if(SC!==DAYS[18][3])return;
  salida18(Math.max(...M18.cp.filter(c=>c<=S18.nx)));S18.run=true;S18.last=performance.now();requestAnimationFrame(sigue18)}
function sigue18(now){if(!S18.run||SC!==DAYS[18][3])return;const dt=Math.min(.05,(now-S18.last)/1000);S18.last=now;S18.t+=dt;
  if(S18.st==='anda'){S18.mx+=50*dt;if((S18.pm+=dt)>.5){S18.pm=0;AU.sfx('paso',.35)}if(S18.t>S18.next&&S18.mx<M18.puerta-120){S18.st='para';S18.t=0;AU.sfx('arrastre')}}
  else if(S18.st==='para'){if(S18.t>1.4){S18.st='mira';S18.t=0;S18.next=1.5+Math.random()*1.1}}
  else if(S18.st==='mira'){if(S18.t>S18.next){S18.st='anda';S18.t=0;S18.next=2.2+Math.random()*2.6}}
  if(S18.walk){S18.nx+=80*dt;if((S18.ps+=dt)>.5){S18.ps=0;AU.sfx('paso',.15)}}
  if(S18.mx>=M18.puerta){S18.mx=M18.puerta}
  sigue18Pinta();
  const gap=S18.mx-S18.nx;
  if(gap<120){pillado18('<b>Mateo:</b> (Se gira de golpe.) ¿Quién anda ahí? … (Nos ha oído. Demasiado cerca.)');return}
  if(S18.st==='mira'&&gap<200){pillado18('<b>Mateo:</b> (Mira hacia atrás.) … ¿Quién va? (Nos ha visto: estábamos tan cerca que ni la oscuridad nos tapaba.)');return}
  if(S18.st==='mira'&&(S18.walk||luz18(S18.nx))){pillado18(S18.walk?'<b>Mateo:</b> (Mira hacia atrás.) ¿Eh? ¿Quién va? … (Nos ha visto moverse.)':'<b>Mateo:</b> (Mira hacia atrás.) … (Nos ha visto, plantados a la luz de la farola.)');return}
  if(gap>560){pillado18('(Se nos ha ido demasiado lejos. Aitor: «¡Que lo perdemos!».)');return}
  if(S18.mx>=M18.puerta){S18.run=false;S18.walk=false;sigue18Pinta();d18().sigue=1;save();AU.sfx('toc');
    run(async()=>{narPaso('Mateo se para ante una puerta, mira a los lados y llama tres veces. Le abren y se cuela dentro. Encima, un rótulo: «Imprenta Ugalde». Esperamos un poco… y bajamos detrás.');await sleep(5500);goScene(4)});return}
  requestAnimationFrame(sigue18)}
document.addEventListener('pointerdown',e=>{if(!SC||SC!==DAYS[18][3]||!S18.run)return;if(!st.contains(e.target)&&e.target!==st)return;S18.walk=true},true);
['pointerup','pointercancel'].forEach(t=>document.addEventListener(t,()=>{S18.walk=false}));

// --- la máquina de escribir de la imprenta ---
const TECLAS18=['QWERTYUIOP','ASDFGHJKLÑ','ZXCVBNM'],tecla18XY=(r,i)=>[322+r*20+i*40,318+r*42];
// letras entintadas: usan las imágenes de la máquina de la imprenta (definidas en el dibujo, ver fuente/tinta18.py)
function tipo18JS(txt,x0,y){let s='';[...txt].forEach((ch,i)=>{if(ch===' ')return;const c=ch.codePointAt(0),v=(i*7+Math.trunc(y)*3+c)%3,
  id='g18iu'+c.toString(16).padStart(4,'0')+v;
  s+=`<use href="#${id}" x="${(x0+i*7.8-2.2).toFixed(1)}" y="${(y-12.5).toFixed(1)}"/>`});return s}
function papel18(){const t=d18().txt||'';let h='';for(let l=0;l*36<t.length&&l<8;l++)h+=tipo18JS(t.slice(l*36,l*36+36),342,48+l*21);allSel('.tecleo',g=>g.innerHTML=h)}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.maquina18||busy||tool!=='mano')return;if(!st.contains(e.target)&&e.target!==st)return;
  const[x,y]=rel(e);let ch=null;
  TECLAS18.forEach((fila,r)=>[...fila].forEach((k,i)=>{const[kx,ky]=tecla18XY(r,i);if(Math.hypot(x-kx,y-ky)<18)ch=k.toLowerCase()}));
  if(!ch&&x>=396&&x<=624&&y>=432&&y<=464)ch=' ';
  if(!ch)return;e.stopPropagation();const f=d18();f.txt=f.txt||'';
  if(f.txt.length>=288){run(()=>bubble('(El papel está lleno.)',2400));return}
  f.txt+=ch;save();AU.sfx('tic');papel18();
  const g=ch===' '?null:ch.toUpperCase();if(g)allSel(`.tk18[data-k="${g}"]`,k=>{k.style.transform='translate(0px,2px)';setTimeout(()=>k.style.transform='',120)})},true);
async function veredicto18(){const f=d18();
  const c=await choose('Aitor','(Se asoma por encima de tu hombro.) ¿Y bien?',['Es la misma máquina','No es la misma máquina','Todavía no lo sé']);
  if(c===2){endTalk();goScene(4);return}
  if(c===0){await talk('Aitor','¿Segura? Yo no pondría la mano en el fuego.');endTalk();return}
  const keys='aeonu',k=await choose('Aitor','¿En qué lo ves?',['En la «a»','En la «e»','En la «o»','En la «n»','En la «u»']),ch=keys[k];
  if(!(f.txt||'').includes(ch)){await talk('Aitor',`Pero si todavía no has escrito ninguna «${ch}» con esta máquina…`);endTalk();return}
  if(ch==='e'){await talk('Aitor','La «e» lleva la misma motita abajo en las dos. Eso, si acaso, dice que son de la misma marca.');endTalk();return}
  if(ch==='o'){await talk('Aitor','¿La motita de dentro de la «o»? Tinta seca: se limpia con un alfiler y en paz. No demuestra nada.');endTalk();return}
  if(ch!=='a'){await talk('Aitor',`¿La «${ch}»? Las motas de alrededor salen donde caen, en una letra sí y en otra no. Eso no es de la máquina.`);endTalk();return}
  await talk('Candela','La «a». En la nota de Anselmo, todas las «a» llevan la misma motita pegada arriba, a la derecha. Todas. Eso no es una mota suelta: es el tipo, que está mellado. Y las «a» de esta máquina salen limpias.');
  await talk('Aitor','(Mira una y otra vez, con la nariz pegada al papel.) Un tipo mellado no se arregla solo… La misma marca, la misma letra. Pero no es esta máquina.');
  await talk('Candela','Entonces en Altamar hay otra Underwood. Y quien escribió la nota de Anselmo la tiene.');
  await talk('Aitor','(Resopla.) Una oficina, un despacho, un notario… Media Altamar con dinero tiene una de estas.');endTalk();
  f.maq=1;save();
  await pista('maquina18','La otra Underwood','La nota de Anselmo está escrita con una Underwood como la de la imprenta, pero no con esa: en la nota, todas las «a» llevan la misma motita pegada arriba a la derecha (el tipo está mellado); las de la imprenta salen limpias. Hay otra Underwood en Altamar.');
  narBtn('Volver a la imprenta',()=>goScene(4))}

DAYS[18]=[
// ===== Periódico =====
{svg:SVG.periodico18,dark:0,tools:['mano','linterna','lupa'],cartel:'DOMINGO<br>18 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p18hojas',tool:'lupa',x:243,y:250,w:280,h:110,act:async()=>{await bubble('Hojas impresas contra Don Julián, sin firma. Alguien en Altamar tiene una prensa… y muchas ganas.',4200)}},
  {id:'p18ibarra',tool:'lupa',x:539,y:250,w:280,h:110,act:async()=>{await bubble('Ibarra busca la imprenta. Si la encuentra antes que yo, se acabó lo que haya que preguntar.',4200)}},
 ],
 enter:async()=>{nar('Domingo. Por todo el puerto han aparecido hojas contra Don Julián. Y Aitor, erre que erre: «M. de Mateo».<br><br><i>Mateo acaba todas las noches en El Ancla.</i>');
   narBtn('Ir a El Ancla',async()=>{narPaso('A las once, El Ancla está medio vacía. Domingo: los pescadores madrugan.');await sleep(4200);goScene(1)})}},

// ===== El Ancla =====
{svg:SVG.taberna,dark:.08,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>TABERNA EL ANCLA',
 spots:[
  {id:'paco18',tool:'mano',x:560,y:240,r:60,once:false,act:async()=>{const f=d18();
    if(f.paco){await talk('Paco','Hacia la Ribera, ya les digo. Con ese pelo, se le ve de lejos.');endTalk();return}
    await talk('Paco','(Sin dejar de secar el vaso.) Si buscan al Rubio, llegan tarde. Acaba de irse.');
    await talk('Paco','Ha ido derecho a la diana, ha mirado detrás, ha leído algo y ha salido como alma que lleva el diablo. Ni se ha terminado la sidra.');
    await talk('Candela','¿Hacia dónde?');
    await talk('Paco','Hacia la Ribera. Si se dan prisa, igual le ven. Con ese pelo, se le ve de lejos.');endTalk();
    f.paco=1;save();boton18()}},
  {id:'diana18',tool:'mano',x:100,y:192,r:42,once:false,act:async()=>{goScene(2)}},
 ],
 enter:async()=>{const f=d18();nar(f.paco&&f.nota?'Mateo nos lleva ventaja.':'El Ancla, domingo por la noche: humo, sidra y poca gente. En la barra, una sidra a medias.');boton18()}},

// ===== La nota de la diana =====
{svg:SVG.nota18,dark:0,tools:['mano','linterna','lupa'],
 spots:[
  {id:'pie18',tool:'lupa',x:340,y:356,w:110,h:16,act:async()=>{await bubble('«Papelería · Imprenta Ugalde». El mismo papel que la otra nota de C.',3800)}},
 ],
 enter:async()=>{const f=d18();f.nota=1;save();
   nar('Detrás de la diana, como la otra vez, un papel doblado. La misma letra.');
   await pista('nota18','Otra nota de C.','Detrás de la diana de El Ancla: «Esta noche, donde siempre. — C.». Mateo la ha leído y se ha ido corriendo.');
   narBtn('Dejar la nota',()=>goScene(1))}},

// ===== La calle de la Ribera: seguir a Mateo =====
{svg:SVG.calle18,dark:0,tools:['mano'],cartel:'ALTAMAR<br>LA CALLE DE LA RIBERA',
 enter:async()=>{nar('La calle de la Ribera, de noche. Mateo va unas casas por delante, con las manos en los bolsillos. Aitor tapa su farol con la gabardina. Si nos ve, adiós.<br><br><i>Mantén el dedo en la escena para andar. Suéltalo para pararte.</i>');
   salida18(120);S18.run=true;S18.last=performance.now();requestAnimationFrame(sigue18)}},

// ===== La imprenta =====
{svg:SVG.imprenta18,salida:{btn:['Volver a casa'],need:['clara18','mateo18','maquina18','veneno18']},dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>EL SÓTANO DE LA IMPRENTA UGALDE',
 spots:[
  {id:'hojas18',tool:'lupa',x:450,y:92,w:640,h:70,act:async()=>{await bubble('«¿QUIÉN QUITÓ LA REJA? Don Julián Arrieta firmó el 2 de octubre la orden de quitar la reja de la máquina. Tres semanas después, el chaval de los Goñi, de dieciséis años, murió en ella. ¡QUE NO SE OLVIDE!»',7000)}},
  {id:'orden18',tool:'lupa',x:450,y:193,w:60,h:74,act:async()=>{await bubble('La orden de quitar la reja, firmada por Don Julián. No es una copia: es el original.',4000)}},
  {id:'veneno18',tool:'lupa',x:132,y:204,w:110,h:40,act:async()=>{await bubble('Un bote de matarratas, medio vacío. Al lado, papel mordido. Y abajo, en el suelo, una ratonera.',4200);
    await pista('veneno18','El matarratas de la imprenta','En el sótano de la imprenta hay un bote de matarratas medio vacío, papel mordido y una ratonera. El matarratas que Clara firmó en la droguería estaba aquí.')}},
  {id:'clara18',tool:'mano',x:200,y:360,r:55,once:false,act:async()=>{const f=d18();
    if(f.clara){await talk('Clara Arrieta','Si se lo cuenta a Ibarra, cierran la imprenta. Y nadie se acordará del chaval.');endTalk();return}
    await talk('Candela','«A las doce, donde siempre. Trae los papeles. — C.» Usted es C.');
    await talk('Clara Arrieta','(Se mira los dedos, azules de tinta.) Sí. Y los papeles eran esos. (Señala el papel clavado en la pared.) La orden de mi padre para quitar la reja. La saqué de su despacho.');
    await talk('Clara Arrieta','El chaval de los Goñi tenía dieciséis años. Mi padre firmó y siguió cenando. Alguien tenía que contarlo.');
    await talk('Candela','¿Y el matarratas que firmó en la droguería dos días antes de que muriera?');
    await talk('Clara Arrieta','(Señala la ratonera.) Para ellas. Se comen el papel. (Se le quiebra la voz.) ¿De verdad cree que yo…? Era mi padre, señorita.');
    await talk('Candela','¿Dónde estaba la noche del 30?');
    await talk('Clara Arrieta','Aquí. Mateo llegó a las doce y estuvimos imprimiendo hasta la una. Entonces él se fue. Volvió pasadas las dos y media, calado hasta los huesos.');
    await talk('Clara Arrieta','Yo me quedé aquí, sola, doblando hojas hasta las cuatro. Nadie me vio, si es lo que va a preguntar.');endTalk();
    f.clara=1;save();
    persona('Clara Arrieta','Es «C.»: imprime en secreto hojas contra su padre por el chaval de los Goñi. El matarratas era para las ratas del sótano, dice. La noche del 30: en la imprenta con Mateo de 0:00 a 1:00, y luego sola hasta las 4. Nadie la vio.');
    await pista('clara18','C. es Clara','Clara imprime en el sótano de la Imprenta Ugalde hojas contra su padre por la muerte del chaval de los Goñi; «los papeles» eran la orden original de quitar la reja. El matarratas, dice, era para las ratas. La noche del 30 estuvo allí con Mateo de 0:00 a 1:00; luego, sola hasta las cuatro. Nadie la vio.')}},
  {id:'mateo18',tool:'mano',x:690,y:360,r:55,once:false,act:async()=>{const f=d18();
    if(!f.clara){await talk('Mateo «el Rubio»','(Sin levantar la vista de la caja de tipos.) Hable con ella. Yo no tengo nada que decirle.');endTalk();return}
    if(f.mateo){await talk('Mateo «el Rubio»','Ya le he dicho lo que tengo que decir.');endTalk();return}
    await talk('Candela','A la una se fue de aquí. ¿Adónde?');
    await talk('Mateo «el Rubio»','A por una cosa.');
    await talk('Candela','¿Qué cosa? ¿Dónde?');
    await talk('Mateo «el Rubio»','(Coloca una letra en el componedor, despacio.) Eso es asunto mío.');
    await talk('Candela','En el libro de envíos de la conservera, la noche del 30, hay una «entrega de M.».');
    await talk('Mateo «el Rubio»','(Se le tensa la mandíbula.) Yo cargo cajas, señorita. No leo libros.');
    await talk('Aitor','Rubio, que te estás jugando el cuello. Hora y media sin explicar, la noche que mataron a Arrieta.');
    await talk('Mateo «el Rubio»','(Mira a Clara. Luego, al suelo.) Si digo dónde estuve, otro lo paga. Y yo no entrego a nadie. A nadie.');endTalk();
    f.mateo=1;save();
    persona('Mateo «el Rubio»','La noche del 30 se fue de la imprenta a la una «a por una cosa» y volvió pasadas las dos y media, calado. No dice adónde: «si lo digo, otro lo paga».');
    await pista('mateo18','Mateo, sin coartada','La noche del 30, Mateo se fue de la imprenta a la una «a por una cosa» y volvió pasadas las dos y media, calado. No dice adónde: «Si digo dónde estuve, otro lo paga».')}},
  {id:'maquina18p',tool:'mano',x:470,y:378,r:42,once:false,act:async()=>{const f=d18();
    if(!f.clara){await bubble('(Primero, que me expliquen qué es todo esto.)',2800);return}
    if(!f.vista){f.vista=1;save();await bubble('(Una máquina de escribir… La nota de Anselmo estaba escrita a máquina. Y la llevo en el bolsillo.)',4400)}
    goScene(5)}},
 ],
 enter:async()=>{const f=d18();
   if(!f.dentro){f.dentro=1;save();await sleep(600);
     await talk('Clara Arrieta','(Se queda helada, con una hoja en la mano.) ¿Señorita…? ¿Nos ha seguido?');
     await talk('Mateo «el Rubio»','(Suelta el componedor y se planta delante de Clara.) Fuera de aquí. Esto no es asunto suyo.');
     await talk('Aitor','Tranquilo, Rubio. Si quisiéramos avisar a Ibarra, no habríamos bajado solos.');
     await talk('Clara Arrieta','(Le pone la mano en el brazo.) Déjalo, Mateo. Ya da igual.');endTalk()}
   nar('El sótano de la Imprenta Ugalde: una prensa, una caja de tipos, cuerdas con hojas secándose y una bombilla desnuda. Huele a tinta y a humedad. En una mesita, una máquina de escribir.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!(hasP('clara18')&&hasP('mateo18'))){await bubble('(Todavía tienen mucho que explicarme.)',3000);return}
     if(!hasP('maquina18')){await bubble('(Esa máquina de escribir… no me voy sin mirarla bien.)',3200);return}
     narPaso('Salimos por la puerta de atrás. En la calle, Aitor se sube el cuello: «Nosotros no hemos visto ninguna imprenta». Clara nos mira desde la escalera hasta que doblamos la esquina.');await sleep(5500);goScene(6)});a.appendChild(b)}},

// ===== La máquina de escribir =====
{svg:SVG.maquina18,pre:()=>papel18(),dark:0,tools:['mano','lupa'],
 enter:async()=>{papel18();const f=d18();
   nar(f.maq?'La Underwood de la imprenta.':'La máquina de escribir de la imprenta: una Underwood negra, con su papel puesto. Al lado, la nota del faro.');
   const a=$('#acts');a.innerHTML='';
   [['Papel nuevo',()=>{d18().txt='';save();AU.sfx('papel');papel18()}],['Dejar la máquina',()=>run(async()=>{if(d18().maq){goScene(4);return}await veredicto18()})]].forEach(([t,fn])=>{const b=document.createElement('button');b.className='go';b.textContent=t;b.onclick=fn;a.appendChild(b)})}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón. Aitor se ha quedado frito en la silla, con las botas puestas.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===18).length}.<br>C. es Clara: imprime de noche contra su padre. Pero de una a cuatro estuvo sola. Y Mateo desapareció de una a dos y media y no dice adónde.`);
   await sleep(5000);narAdd('Y la nota de Anselmo no salió de esa imprenta. Salió de otra Underwood, con la «a» mellada.<br><br>¿Dónde hay una máquina así en Altamar?');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 18 resuelto. Mateo, sin coartada.')})}},
];
FACES['Paco']=FACES['Paco']||FACE_PACO;
