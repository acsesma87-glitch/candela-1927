// ---------- Día 23: caen las coartadas ----------
const d23=()=>D(23).flags;

// --- la Punta con la marea: cada paso de Candela (o quedarse quieta) hace avanzar la marea.
// Una roca está seca si es más alta que el nivel del agua. Si después del paso estás en una roca cubierta, te moja una ola: vuelta a la orilla.
// El borde de espuma punteado marca las rocas que se cubren en el paso siguiente.
const M23={C:7,R:4,x0:130,y0:170,dx:88,dy:82,ciclo:[0,1,2,3,2,1],
  H:[[2,2,4,1,4,1,3],[3,4,1,1,1,4,1],[2,2,1,2,2,2,1],[2,2,1,3,1,1,2]],meta:[[1,6],[2,6]],orilla:[60,300]};
const m23XY=(r,c)=>[M23.x0+c*M23.dx+(r%2)*30,M23.y0+r*M23.dy];
const m23Vec=(a,b)=>{const[x1,y1]=m23XY(a[0],a[1]),[x2,y2]=m23XY(b[0],b[1]);return Math.hypot(x1-x2,y1-y2)<=125};
function m23(){const f=d23();if(!f.m)f.m={p:null,t:0};return f.m}// p: null = en la orilla; t: paso de la marea
const m23Lv=t=>M23.ciclo[t%6];
function m23Roca(r,c,h,lv,nlv){const[x,y]=m23XY(r,c),rr=16+h*5,seca=h>lv,cubre=seca&&h<=nlv;let s='';
  const pts=[...Array(10)].map((_,k)=>{const a=k*Math.PI/5,w=1+.16*Math.sin(r*7+c*3+k*2.3);return`${(x+rr*Math.cos(a)*w).toFixed(0)},${(y+rr*.7*Math.sin(a)*w).toFixed(0)}`}).join(' ');
  s+=`<polygon points="${pts}" fill="${seca?'#6a6458':'#3e5a66'}" stroke="${seca?'#2a2622':'#2a4652'}" stroke-width="2" opacity="${seca?1:.55}"/>`;
  if(seca)s+=`<ellipse cx="${x-rr*.25}" cy="${y-rr*.25}" rx="${rr*.35}" ry="${rr*.18}" fill="#8a8476" opacity=".6"/><path d="M${x-rr*.8} ${y+rr*.45} q${rr*.8} 6 ${rr*1.6} 0" stroke="#4a5a3a" stroke-width="3" fill="none" opacity=".7"/>`;
  else s+=`<ellipse cx="${x}" cy="${y}" rx="${rr+8}" ry="${(rr+8)*.7}" fill="none" stroke="#e8f4f8" stroke-width="1.4" opacity=".5"/>`;
  if(cubre)s+=`<ellipse class="a-parpadeo" cx="${x}" cy="${y}" rx="${rr+6}" ry="${(rr+6)*.7}" fill="none" stroke="#e8f4f8" stroke-width="2.5" stroke-dasharray="4 4"/>`;
  return s}
function m23Pinta(){const s=m23(),lv=m23Lv(s.t),nlv=m23Lv(s.t+1);let a='',r='';
  a+=`<rect x="0" y="118" width="800" height="382" fill="#3a6a80" opacity="${(.22+lv*.12).toFixed(2)}"/><g class="a-agua">`+[...Array(13)].map((_,k)=>`<path d="M${-80+(k%2)*40} ${140+k*28}q40 -5 80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0t80 0" stroke="#e8f0f0" stroke-width="1.4" opacity=".35" fill="none"/>`).join('')+'</g>';
  for(let i=0;i<M23.R;i++)for(let j=0;j<M23.C;j++)r+=m23Roca(i,j,M23.H[i][j],lv,nlv);
  // Candela (en su roca o en la orilla) y Aitor, en la orilla, mirando
  const[cx,cy]=s.p?m23XY(s.p[0],s.p[1]):M23.orilla;
  r+=`<use href="#cand23" x="${cx}" y="${cy-2}"/>`;
  const nom=['bajamar','subiendo','subiendo','pleamar','bajando','bajando'][s.t%6],cajas=[0,1,2,3].map(k=>`<rect x="${120+k*18}" y="12" width="14" height="14" fill="${k<lv?'#5a8aa0':'none'}" stroke="#efe6d0" stroke-width="1.4"/>`).join('');
  r+=`<g transform="translate(540 34)"><rect width="230" height="38" rx="6" fill="#1e1a16" opacity=".78"/><text x="12" y="24" font-family="Georgia" font-size="13" fill="#efe6d0">Marea: ${nom}</text>${cajas}</g>`;
  allSel('.agua23',g=>g.innerHTML=a);allSel('.rocas23',g=>g.innerHTML=r)}
async function m23Toca(x,y){const s=m23();
  // ¿qué toca? una roca, la orilla o la cueva
  let dest;if(x<95)dest='o';else{let best=null;for(let i=0;i<M23.R;i++)for(let j=0;j<M23.C;j++){const[px,py]=m23XY(i,j),d=Math.hypot(px-x,(py-y)/.8);if(d<40&&(!best||d<best[0]))best=[d,[i,j]]}if(!best)return;dest=best[1]}
  // ¿se puede ir? (a la de al lado, a la misma para esperar, o a la orilla desde la primera columna)
  if(dest==='o'){if(s.p&&s.p[1]!==0)return}
  else if(s.p===null){if(dest[1]!==0){await bubble('(Desde la orilla solo llego a las rocas de la primera fila.)',2600);return}}
  else if(!(dest[0]===s.p[0]&&dest[1]===s.p[1])&&!m23Vec(s.p,dest)){await bubble('(Esa queda demasiado lejos para un salto.)',2400);return}
  s.t++;const lv=m23Lv(s.t);s.p=dest==='o'?null:dest;AU.sfx('paso',.4);
  if(s.p&&M23.H[s.p[0]][s.p[1]]<=lv){m23Pinta();st.classList.add('shake');setTimeout(()=>st.classList.remove('shake'),500);AU.sfx('arrastre');AU.sfx('golpe');
    await talk('Aitor','(Entra en el agua hasta la cintura y te saca de un brazo.) ¡Te ha cubierto! Esa roca se la come la marea en este paso. A la orilla, y otra vez.');endTalk();
    d23().m={p:null,t:0};save();m23Pinta();return}
  save();m23Pinta();
  if(s.p&&M23.meta.some(([i,j])=>i===s.p[0]&&j===s.p[1]))await llega23()}
async function llega23(){const f=d23();if(f.cueva)return;f.cueva=1;save();await sleep(400);
  await bubble('Salto a la última roca y entro en la boca de la cueva. Aitor viene detrás, pisando donde yo he pisado.',4200);goScene(3)}
document.addEventListener('pointerdown',e=>{if(!SC||SC.svg!==SVG.punta23||busy||tool!=='mano'||d23().cueva)return;if(!st.contains(e.target)&&e.target!==st)return;
  const[x,y]=rel(e);run(()=>m23Toca(x,y))},true);

// --- la Underwood del dispensario ---
function tipo23JS(txt,x0,y){let s='';[...txt].forEach((ch,i)=>{if(ch===' ')return;const c=ch.codePointAt(0),v=((i*7+Math.trunc(y)*3+c)%3+3)%3,
  id='g18nu'+c.toString(16).padStart(4,'0')+v;s+=`<use href="#${id}" x="${(x0+i*7.8-2.2).toFixed(1)}" y="${(y-12.5).toFixed(1)}"/>`});return s}
function papel23(){if(!d23().escrito)return;allSel('.papel23',g=>g.innerHTML=tipo23JS('No puedo vivir',-60,-96)+tipo23JS('con esta culpa.',-60,-78)+tipo23JS('Yo empujé a',-60,-60))}

DAYS[23]=[
// ===== Periódico =====
{svg:SVG.periodico23,dark:0,tools:['mano','linterna','lupa'],cartel:'VIERNES<br>23 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p23mar',tool:'lupa',x:540,y:250,w:280,h:110,act:async()=>{await bubble('«A la Punta se llega andando por las rocas, si uno sabe dónde pisar y no se entretiene con la marea.»',4400)}},
  {id:'p23ecos',tool:'lupa',x:600,y:420,w:300,h:80,act:async()=>{await bubble('Koldo. El de la guardia de amarras de una a tres, en la pizarra del muelle. Duerme mal…',3800)}},
 ],
 enter:async()=>{nar('Viernes. Mañana es Nochebuena: el plazo de Ibarra.<br><br><i>La noche del 30, minuto a minuto. Alguien tiene que haber mentido.</i>');
   narBtn('Ir a El Ancla',async()=>{narPaso('El Ancla, a mediodía. Paco seca vasos. En la barra, solo, Koldo, con la sidra de la mañana.');await sleep(4200);goScene(1)})}},

// ===== El Ancla: Koldo =====
{svg:SVG.ancla23,salida:{btn:['Ir a la Punta'],need:['koldo23']},dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>EL ANCLA',
 spots:[
  {id:'koldo23',tool:'mano',x:600,y:380,r:60,once:false,act:async()=>{const f=d23();
    if(f.koldo){await talk('Koldo','Ya se lo he dicho todo, señorita. Y ahora, si me deja, me bebo esto en paz.');endTalk();return}
    await talk('Candela','La noche del 30 usted tenía la guardia de amarras de una a tres, Koldo. Está en la pizarra.');
    await talk('Koldo','(Mira la sidra mucho rato.) …Hacia la una y media salió la Gaviota. Con el farol verde encendido. Volvió a las dos y cuarto.');
    await talk('Aitor','¿Y no dijo nada?');
    await talk('Koldo','Olaso me da un duro cada vez que sale de noche, para que no vea. Yo no vi. Como siempre. (Baja la voz.) Pero esa vez no era Olaso.');
    await talk('Koldo','Olaso rema como un buey. Ese remaba como un señorito, a trompicones, con el chaquetón grande. Y además, Olaso se había ido a la una con el Rubio, a pie, camino de la Punta. A lo de siempre.');endTalk();
    f.koldo=1;save();
    persona('Koldo','Tenía la guardia de amarras de 1 a 3 la noche del 30. Vio salir la Gaviota hacia la 1:30 con el farol encendido y volver a las 2:15. Olaso le paga por no ver. Pero el que remaba no era Olaso: «remaba como un señorito». Olaso y Mateo se habían ido a pie a la Punta a la una.');
    await pista('koldo23','El que remaba no era Olaso','Koldo, el de la guardia de amarras de 1 a 3, vio salir la Gaviota la noche del 30 hacia la 1:30, con el farol encendido, y volver a las 2:15. Olaso le paga para que no vea. Pero el que remaba no era Olaso («remaba como un señorito, con el chaquetón grande»): Olaso y Mateo se habían ido a pie a la Punta a la una.')}},
  {id:'paco23',tool:'mano',x:560,y:240,r:44,once:false,act:async()=>{await talk('Paco','Koldo lleva tres días aquí desde que abro. Algo le come por dentro, argentina.');endTalk()}},
 ],
 enter:async()=>{nar('El Ancla, medio vacía. Koldo, de pie en la barra, no levanta la vista de la sidra.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Ir a la Punta';
   b.onclick=()=>run(async()=>{if(!hasP('koldo23')){await bubble('(Primero, Koldo.)',2200);return}narPaso('A la Punta, con la bajamar. Desde la orilla, la cueva de los contrabandistas se ve al otro lado de las rocas.');await sleep(4200);goScene(2)});a.appendChild(b)}},

// ===== La Punta (puzle de la marea) =====
{svg:SVG.punta23,pre:()=>m23Pinta(),dark:0,tools:['mano'],
 enter:async()=>{m23Pinta();
   nar('Para llegar a la cueva hay que cruzar las rocas. Con cada paso, la marea avanza: sube hasta la pleamar y vuelve a bajar.<br><br>Las rocas altas casi nunca se cubren; las bajas, solo asoman con la bajamar. Si me quedo en una roca que se cubre, me moja una ola.<br><br><i>Toca una roca de al lado para saltar, o la tuya para esperar. El borde de espuma punteado avisa de las rocas que se cubren en el siguiente paso.</i>');
   const a=$('#acts');a.innerHTML='';
   [['Volver a la orilla',()=>{if(busy)return;d23().m={p:null,t:0};save();m23Pinta();AU.sfx('paso',.3)}]].forEach(([t,fn])=>{const b=document.createElement('button');b.className='go';b.textContent=t;b.onclick=fn;a.appendChild(b)})}},

// ===== La cueva: el carabinero =====
{svg:SVG.cueva23,salida:{btn:['Volver por las rocas'],need:['carabinero23']},dark:.05,tools:['mano','linterna','lupa'],cartel:'LA PUNTA<br>LA CUEVA',
 spots:[
  {id:'carabinero23',tool:'mano',x:330,y:370,r:60,once:false,act:async()=>{const f=d23();
    if(f.cara){await talk('El carabinero','Ya lo sabe todo. Haga con ello lo que quiera… pero yo pierdo el uniforme.');endTalk();return}
    await talk('El carabinero','(Se levanta de golpe, con el farol.) ¡Aquí no se puede estar! (Ve a Aitor.) …Ah. El sereno.');
    await talk('Candela','La noche del 30, Olaso y Mateo estuvieron aquí. Y usted con ellos, mirando para otro lado.');
    await talk('El carabinero','(Se sienta. Tarda.) De la una a las dos y media. Vino la lancha francesa, sin luces. Descargaron, cargaron, pagaron. Ni Olaso ni el Rubio se movieron de aquí: yo estaba delante. (Se encoge.) Esa vez ni siquiera era tabaco: cajitas pequeñas, que manejaban con mucho cuidado.');
    await talk('Aitor','Por eso Olaso se calló al detenerlo. Si dice dónde estaba, confiesa el contrabando.');
    await talk('Candela','Y Mateo: «si lo digo, otro lo paga». Usted.');endTalk();
    f.cara=1;save();
    persona('Olaso','La noche del 30, de 1:00 a 2:30, estuvo en la cueva de la Punta recibiendo la lancha francesa, con Mateo y el carabinero. No pudo matar a Julián.');
    persona('Mateo «el Rubio»','La noche del 30, de 1:00 a 2:30, estuvo en la cueva de la Punta con Olaso y el carabinero, recibiendo la lancha. No pudo matar a Julián.');
    await pista('carabinero23','La coartada de la Punta','El carabinero de la Punta confiesa: la noche del 30, de la una a las dos y media, Olaso y Mateo estuvieron con él en la cueva, recibiendo la lancha francesa. No se movieron de allí. Esa vez no era tabaco: «cajitas pequeñas, que manejaban con mucho cuidado».')}},
  {id:'cajas23',tool:'lupa',x:505,y:395,w:180,h:90,act:async()=>{await bubble('«Envases vacíos · Conservas Arrieta». Estas sí están vacías de verdad.',3400)}},
 ],
 enter:async()=>{nar('La cueva de la Punta. Huele a algas y a petróleo de farol. Al fondo, una caseta de tablas con luz: el puesto del carabinero.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver por las rocas';
   b.onclick=()=>run(async()=>{if(!hasP('carabinero23')){await bubble('(Primero, el carabinero.)',2200);return}narPaso('Volvemos por las rocas antes de que suba la marea. Si Olaso y Mateo estaban aquí… el del farol verde era otro. Y alguien más contó una historia esa noche: el doctor y su pescador herido. A la cofradía.');await sleep(5600);goScene(4)});a.appendChild(b)}},

// ===== La cofradía de pescadores =====
{svg:SVG.cofradia23,salida:{btn:['Ir al dispensario'],need:['cofradia23']},dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>LA COFRADÍA DE PESCADORES',
 spots:[
  {id:'secretario23',tool:'mano',x:640,y:380,r:50,once:false,act:async()=>{await talk('El secretario de la cofradía','Aquí se apunta todo, señorita: quién sale, quién vuelve y quién se hace daño. Por el seguro de la cofradía. Mírelo usted misma, que está abierto.');endTalk()}},
  {id:'cofradia23',tool:'lupa',x:450,y:288,w:220,h:80,act:async()=>{await bubble('«30-XI · Niebla cerrada. No sale ni una trainera. Sin heridos.»',3800);
    await talk('Aitor','El doctor le dijo a la comadrona que llegaba calado porque había curado en el muelle a un pescador que se abrió la mano con un anzuelo.');
    await talk('Candela','Esa noche no salió nadie, y nadie se hizo daño. Ese pescador no existe, Aitor.');endTalk();
    persona('Dr. Salazar','El «pescador herido con un anzuelo» que curó antes del parto no existe: la noche del 30 no salió ni una trainera y no hubo heridos (libro de la cofradía).');
    await pista('cofradia23','El pescador que no existe','En el libro de la cofradía de pescadores: «30-XI · Niebla cerrada. No sale ni una trainera. Sin heridos». El pescador herido que dijo haber curado el doctor antes del parto no existe. Llegó calado y oliendo a puerto por otra cosa.')}},
 ],
 enter:async()=>{nar('La cofradía de pescadores, junto a la lonja. En el atril, el libro grande, abierto.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Ir al dispensario';
   b.onclick=()=>run(async()=>{if(!hasP('cofradia23')){await bubble('(Antes, el libro.)',2200);return}narPaso('En la puerta del dispensario, un cartel: «Vuelvo a las seis. Dr. R. Salazar». La puerta no tiene echada la llave.');await sleep(4600);goScene(5)});a.appendChild(b)}},

// ===== El dispensario, sin el doctor =====
{svg:SVG.dispensario23,pre:()=>papel23(),salida:{btn:['Volver a casa'],need:['underwood23']},dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>EL DISPENSARIO DEL PUERTO',
 spots:[
  {id:'maquina23',tool:'mano',x:430,y:420,r:50,once:false,act:async()=>{const f=d23();if(f.escrito){await bubble('Ya está escrita. Ahora, a mirarla bien.',2200);return}
    f.escrito=1;save();for(let k=0;k<14;k++){AU.sfx('tic');await sleep(90)}AU.sfx('clic');papel23();await bubble('Escribo la frase de la nota de Anselmo en la Underwood del doctor.',3200)}},
  {id:'papel23l',tool:'lupa',x:430,y:360,w:130,h:80,when:()=>!!d23().escrito,act:async()=>{await bubble('Todas las «a», con la misma motita pegada arriba a la derecha. Igual que en la nota de Anselmo.',4200);
    await talk('Aitor','(Muy bajo.) Es esta. La nota del farero salió de aquí.');
    await talk('Candela','El as de guía: el doctor es socio del club. El farol verde: Koldo vio salir la Gaviota y no remaba Olaso. Y su pescador herido no existe.');endTalk();
    persona('Dr. Salazar','La nota falsa de Anselmo se escribió con la Underwood de su dispensario: la misma «a» mellada.');
    await pista('underwood23','La Underwood del dispensario','La Underwood del dispensario del doctor Salazar escribe todas las «a» con la misma motita pegada arriba a la derecha: la nota falsa de Anselmo («No puedo vivir con esta culpa…») salió de esta máquina.')}},
  {id:'armario23',tool:'lupa',x:125,y:250,w:170,h:300,act:async()=>{await bubble('En el armario de cristal, entre los tarros, un frasco ámbar: «Éter sulfúrico». Huele dulzón, mareante. Como el pañuelo de Lola. Como la ampolla de las rocas.',5000);
    await pista('eter23','El éter del dispensario','En el armario del dispensario, un frasco de éter sulfúrico: el mismo olor dulzón del pañuelo de Lola y de la ampolla rota de las rocas del faro.')}},
 ],
 enter:async()=>{nar('El dispensario, vacío. La lámpara se balancea un poco con la corriente de la puerta. En el mostrador, bajo una funda, una máquina de escribir.');
   const a=$('#acts'),b=document.createElement('button');b.className='go';b.textContent='Volver a casa';
   b.onclick=()=>run(async()=>{if(!hasP('underwood23')){await bubble('(La máquina. Antes de irme, la máquina.)',2600);return}narPaso('Salimos antes de las seis. Por la calle del Puerto, de lejos, vemos al doctor volver con su maletín. Nos saluda con el sombrero.');await sleep(4600);goScene(6)});a.appendChild(b)}},

// ===== Esa noche =====
{svg:SVG.noche,dark:.35,tools:['mano','linterna','lupa'],sleep:1,laikaHome:120,ekiHome:215,cartel:'ALTAMAR<br>ESA NOCHE',
 enter:async()=>{nar(`Laika y Eki duermen junto al fogón. Yo no.<br><br>Pistas de hoy: ${S.pistas.filter(p=>p.day===23).length}.<br>Olaso y Mateo estaban en la Punta con el carabinero. El que remaba en la Gaviota no era Olaso. El pescador herido no existe. Y la nota de Anselmo salió de la máquina del dispensario.`);
   await sleep(5200);narAdd('Mañana es Nochebuena. Se acaba el plazo de Ibarra.<br><br>Mañana se lo digo a la cara.');
   narBtn('Cerrar el día',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Día 23 resuelto. Mañana, Nochebuena.')})}},
];
FACES['Koldo']=FACE_EST;FACES['El carabinero']=FACE_GUARDIA;FACES['El secretario de la cofradía']=FACE_VECINO;
