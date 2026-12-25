// ---------- Día 24: Nochebuena. La cena de los Arrieta y la acusación ----------
const d24=()=>D(24).flags;

// --- Ibarra: convencerle de que deje hablar a Candela en la cena y de que lleve a Lola ---
const IB24=[
 {q:'¿Y para qué quiere usted a la cupletista en la mesa de los Arrieta? ¿En Nochebuena?',
  ops:['Porque la noche del 30 estaba en las rocas y vio la barca del farol verde','Porque Lola canta muy bien los villancicos','Porque era la amante de Julián, y Doña Leonor tiene que saberlo'],ok:0,
  mal:['Muy graciosa. Ya tengo bastante con aguantar al doctor y a los Arrieta.','','¿Quiere usted un escándalo en el palacete en plena Nochebuena? Ni hablar.'],
  bien:'Vio la barca. Como Anselmo, como Josefa Goñi. Y a los dos los ha callado alguien.'},
 {q:'Lola ya me dijo que no le vio la cara a nadie. Ni en las rocas ni en el camerino.',
  ops:['Ya se acordará, con un par de copas de vino','Se lo sacaré yo durante la cena','Por eso mismo: el que quiso ahogarla no sabe lo que vio. Si la ve viva, sentada enfrente, se le notará'],ok:2,
  mal:['Con «ya se acordará» no voy yo a ningún sitio, señora.','¿Un interrogatorio en el palacete, entre el besugo y el turrón? No.',''],
  bien:'El que quiso ahogarla cree que Lola le vio. Que la vea sentada a la mesa, tan tranquila. A ver qué cara pone.'},
 {q:'¿Y si se equivoca? Me pongo en ridículo delante de medio Altamar.',
  ops:['No me equivoco nunca','Si me equivoco, el caso sigue cerrado y el mérito sigue siendo suyo','Más ridículo fue lo de Tomás, comisario'],ok:1,
  mal:['Eso dicen todos los que se equivocan.','','(Se le pone la cara roja.) Fuera de mi despacho.'],
  bien:'Si me equivoco, me callo para siempre y usted sigue con su caso cerrado. Si acierto… el mérito también será suyo.'},
];
async function ibarra24(){const f=d24();f.ib=f.ib||0;
  if(!f.ib){await talk('Candela','Comisario. Quiero hablar esta noche en la cena de Doña Leonor. Delante de todos.');
    await talk('Comisario Ibarra','(Sin levantar la vista de los papeles.) Doña Leonor ha confesado, señora. Después del postre me la llevo, y se acabó. Usted y su guardia pueden venir conmigo a la cena; Doña Leonor me dijo que trajera a quien quisiera. Hablar, ya veremos.');
    await talk('Candela','Y quiero que traiga a Lola.');
    await talk('Comisario Ibarra','(Ahora sí levanta la vista.) ¿A Lola? ¿La del Café Royal?')}
  while(f.ib<IB24.length){const P=IB24[f.ib];const c=await choose('Comisario Ibarra',P.q,P.ops);
    if(c!==P.ok){await talk('Comisario Ibarra',P.mal[c]);await talk('Candela','(Así no le convenzo. Por otro lado.)');endTalk();
      narBtn('Seguir insistiendo',()=>run(ibarra24));return}
    await talk('Candela',P.bien);f.ib++;save()}
  await talk('Comisario Ibarra','(Un silencio largo. Se pasa la mano por el bigote.) …A las ocho en punto. A la cupletista la recojo yo. Y como monte usted un número, señora, la meto en el calabozo con Olaso.');
  await talk('Aitor','(Bajito, ya en la puerta.) Lo has convencido. No sé cómo, pero lo has convencido.');endTalk();
  f.ibOk=1;save();
  persona('Comisario Ibarra','En Nochebuena, después de mucho resistirse, acepta llevar a Lola a la cena de los Arrieta y dejar hablar a Candela.');
  await pista('ibarra24','Todos a la mesa','Ibarra lleva a Lola a la cena de Nochebuena de los Arrieta y deja hablar a Candela. A la mesa estarán Doña Leonor, Clara, Íñigo, el doctor Salazar, el comisario y Lola.');
  narBtn('Ir a la cena',()=>run(async()=>{narPaso('A las ocho, el palacete Arrieta tiene todas las ventanas encendidas. Nieva un poco. Ibarra llega con Lola del brazo, envuelta en un abrigo prestado; Doña Leonor no mueve ni una ceja.');await sleep(5200);goScene(2)}))}

// --- la acusación: quién, cómo, en qué y por qué; y luego, romper su coartada ---
const ACU24=[
 {q:'¿Quién mató a Don Julián?',ops:['Doña Leonor','Clara Arrieta','Íñigo Arrieta','Lola','Olaso','Mateo «el Rubio»','El doctor Salazar'],ok:6,
  mal:[[['Doña Leonor','(Sin mirar a nadie.) Lo empujé desde las rocas. Ya lo he confesado.'],['Aitor','(Bajito.) Dice que lo empujó. A Julián no lo empujó nadie: lo pincharon.']],
       [['Clara Arrieta','(Se levanta de golpe.) ¡Esa noche no estaba en la imprenta! Estaba en casa de los Goñi, llevándole a Josefa el dinero que mi padre nunca le pagó por su hijo. (A su madre.) Por eso te pedí que no preguntaras.'],['Clara Arrieta','Casi a las dos, desde su ventana, Josefa y yo vimos cómo dejaban un bulto en las rocas. Pregúntele a ella.']],
       ['Íñigo Arrieta','(Ríe, sin ganas.) A las dos y diez estaba en El Monte empeñando el reloj de mi padre. Zubeldia lo tiene apuntado en su libro. Y la barca volvió a las dos y cuarto.'],
       ['Lola','(Pálida.) ¿Yo, Argentina? A mí quisieron ahogarme. ¿Me apreté yo sola el cojín?'],
       ['Comisario Ibarra','Olaso estaba en la Punta con el carabinero, de una a dos y media. Y cuando atacaron a Lola, en mi calabozo. Usted misma me lo contó.'],
       ['Comisario Ibarra','Mateo estaba con Olaso en la Punta. Y cuando atacaron a Lola, también en mi calabozo.'],null]},
 {q:'¿Cómo lo mató?',ops:['Con matarratas en la copa','Lo empujó desde lo alto de las rocas','Le pinchó detrás de la oreja, y luego lo dejó en las rocas','Lo ahogó en el mar'],ok:2,
  mal:[['Aitor','(Bajito.) El matarratas retuerce el cuerpo. Julián tenía las uñas azules y un pinchazo.'],['Aitor','(Bajito.) Las heridas de la caída no sangraron: ya estaba muerto cuando cayó.'],null,['Aitor','(Bajito.) Un ahogado no tiene un pinchazo detrás de la oreja.']]},
 {q:'¿Cómo llegó hasta las rocas, de noche?',ops:['A pie, por las rocas','En la lancha francesa','En la Gaviota, con el chaquetón y la gorra de Olaso','En el coche de los Arrieta'],ok:2,
  mal:[['Aitor','(Bajito.) A la una y media la marea estaba subiendo. Josefa y Anselmo vieron una barca.'],['Aitor','(Bajito.) La lancha francesa iba a motor y sin luces, a la Punta. La de las rocas era de remos y con farol verde.'],null,['Aitor','(Bajito.) Al faro no llega ningún coche. Y todos los testigos vieron una barca.']]},
 {q:'¿Y por qué?',ops:['Por la herencia','Por celos de Lola','Por las deudas del Casino','Está relacionado con la «entrega de M.» del libro de cuentas'],ok:3,
  mal:[['Aitor','(Bajito.) Él no hereda nada de Julián.'],['Aitor','(Bajito.) Los celos no explican por qué ha ido callando a los que vieron la barca.'],['Aitor','(Bajito.) Las deudas eran de Íñigo, no suyas.'],null]},
];
const SITIO24={'Doña Leonor':'c24leonor','Clara Arrieta':'c24clara','Íñigo Arrieta':'c24inigo','Lola':'c24lola','Comisario Ibarra':'c24ibarra','Dr. Salazar':'doc24s'};
const pie24=(who,y)=>{const c=SITIO24[who];if(c)allSel('.'+c,g=>g.style.transform=y?`translateY(${y}px)`:'')};
async function dice24(lineas){if(!Array.isArray(lineas[0]))lineas=[lineas];const w=lineas[0][0];pie24(w,-24);if(SITIO24[w])await sleep(500);
  for(const[q,t]of lineas)await talk(q,t);endTalk();pie24(w,0);await sleep(300)}
const BIEN24=[
 'El doctor Salazar.',
 'Un pinchazo detrás de la oreja. Por eso las heridas de la caída no sangraron y las uñas estaban azules: ya estaba muerto cuando lo dejó en las rocas.',
 'En la Gaviota, a remo, con el farol verde y con el chaquetón y la gorra de Olaso, que se guardan a bordo. Por eso todos creyeron que era Olaso. Koldo lo vio salir: «como un señorito, con el chaquetón grande».',
 'La «entrega de M.» del libro de cuentas de Julián. El 1 de diciembre Julián iba a llevar ese libro a la Guardia Civil. Con el libro, caía él.',
];
const PRU24=['antes17','informe','cuco15','cofradia23','parto15','bajos','impermeable','socios19','koldo23','panuelo22','libro21','ampolla'];
const PAR24=[['antes17','informe'],['cuco15','cofradia23']];
function pac24(){const f=d24();return f.pac==null?3:f.pac}
async function fallo24(){const f=d24();f.pac=pac24()-1;save();
  if(f.pac>0){await talk('Comisario Ibarra',f.pac===2?'(Mira el reloj.) Señora, se me enfría el besugo.':'(Golpea la mesa con el dedo.) Última oportunidad, señora.');endTalk();return}
  allSel('.c24ibarra',g=>g.style.transform='translate(70px,-24px)');AU.sfx('paso',.4);await sleep(700);
  await talk('Comisario Ibarra','(Se levanta y deja la servilleta en la mesa.) Basta. Feliz Nochebuena a todos.');
  await talk('Aitor','(Le coge del brazo, sin apretar.) Comisario. Cinco minutos más. Por favor.');
  allSel('.c24ibarra',g=>g.style.transform='');AU.sfx('paso',.3);
  await talk('Comisario Ibarra','(Resopla y vuelve a sentarse.) …Cinco. Y desde el principio, que me he perdido.');
  await talk('Aitor','(A Candela, muy bajito.) Respira. Lo tienes. Despacio, desde el principio.');endTalk();
  f.pac=3;f.acu=0;f.pru=null;save()}
async function acusa24(){const f=d24();f.acu=f.acu||0;
  if(!f.acu&&!f.empezada){f.empezada=1;save();AU.sfx('cristales',.3);
    await talk('Candela','(Doy dos golpecitos en una copa.) Perdonen. Don Julián no se tiró a las rocas. Lo mataron.');
    await talk('Doña Leonor','(Sin inmutarse.) Siga.');
    await talk('Candela','Y quien lo hizo está cenando esta noche en esta mesa.')}
  while(f.acu<ACU24.length){const P=ACU24[f.acu];const c=await choose('Candela',P.q,P.ops);
    if(c!==P.ok){await dice24(P.mal[c]);await fallo24();narBtn('Volver a hablar',()=>run(acusa24));return}
    if(f.acu===0){await talk('Candela',BIEN24[0]);await talk('Dr. Salazar','(Sonríe. Se limpia la boca con la servilleta.) ¿Yo? Qué cosas tiene, señora. Siga, siga: esto es mejor que el folletín.')}
    else await talk('Candela',BIEN24[f.acu]);
    f.acu++;save()}
  if(!f.coartada){await coartada24();return}
  await final24()}
async function coartada24(){const f=d24();
  await talk('Dr. Salazar','(Sin perder la sonrisa.) Todo muy bonito. Pero a las tres en punto yo estaba trayendo un niño al mundo en la calle del Farol. Lo vio una escalera entera. Y con eso, señora, se le cae a usted el cuento.');
  // las cuatro pistas que rompen la coartada salen siempre (aunque falte alguna en la libreta); las demás, si las tiene
  const T24={antes17:'Murió antes de caer',informe:'El informe del doctor',cuco15:'El pescador herido',cofradia23:'El libro de la cofradía'};
  const ids=PRU24.filter(id=>T24[id]||hasP(id)),tit=ids.map(id=>{const q=S.pistas.find(p=>p.id===id);return q?q.t:T24[id]});
  const a=await choose('Candela','(Saco la libreta. ¿Qué prueba le pongo delante?)',tit);
  const par=PAR24.find(p=>p.includes(ids[a]));
  if(!par){await talk('Dr. Salazar','(Se ríe.) ¿Y eso qué demuestra? Nada.');endTalk();await fallo24();narBtn('Volver a hablar',()=>run(acusa24));return}
  const b=await choose('Candela','(¿Y con qué otra prueba va junta?)',tit);
  if(!par.includes(ids[b])||b===a){await talk('Dr. Salazar','(Se ríe.) Una cosa no tiene nada que ver con la otra, señora.');endTalk();await fallo24();narBtn('Volver a hablar',()=>run(acusa24));return}
  if(par[0]==='antes17'){
    await talk('Candela','Julián murió antes de caer: lo pincharon, y las heridas de la caída no sangraron. ¿Y quién escribió la hora de la muerte? Usted: «suicidio, hacia las tres». Justo la hora de su parto. La hora la puso usted.')}
  else{await talk('Candela','Usted llegó al parto calado y oliendo a puerto, y dijo que venía de curar a un pescador que se había abierto la mano con un anzuelo. Esa noche no salió ni una trainera ni hubo ni un herido: está en el libro de la cofradía. ¿De dónde venía usted calado, doctor?')}
  pie24('Lola',-26);AU.sfx('tic',.4);shake();await sleep(600);
  await talk('Lola','(Se levanta despacio, sin dejar de mirarle.) Venía de las rocas.');endTalk();pie24('Lola',0);
  await talk('Doña Leonor','(Se vuelve hacia su hija, muy despacio.) Clara… ¿entonces tú…?');
  pie24('Clara Arrieta',-24);
  await talk('Clara Arrieta','(Con los ojos llenos de lágrimas.) Estaba con Josefa Goñi, mamá. Llevándole el dinero que papá nunca le pagó por su hijo. Casi a las dos vimos desde su ventana cómo dejaban a papá en las rocas.');endTalk();pie24('Clara Arrieta',0);
  await talk('Doña Leonor','(Se tapa la cara con las manos.) Y yo creyendo… Comisario, retiro lo que dije. Yo no empujé a nadie.');
  await talk('Comisario Ibarra','(Muy serio.) Ya lo veo, señora.');
  await talk('Dr. Salazar','(Deja la servilleta. Ya no sonríe.) Bonitas palabras. Pruebas, ninguna.');
  await talk('Candela','(Saco del bolsillo la nota de Anselmo, la que llevo encima desde el día doce.) Esta nota la escribió una Underwood con la «a» mellada. Ni la de la imprenta, ni la de Capitanía. Vamos a ver la de su dispensario.');
  await talk('Comisario Ibarra','(Se levanta y se pone el gabán.) Todos al dispensario. Ahora. (A Doña Leonor.) Usted perdone, señora.');endTalk();
  f.coartada=1;save();
  persona('Dr. Salazar','Candela le acusa en la cena de Nochebuena: el pinchazo, la Gaviota con el chaquetón de Olaso y la «entrega de M.». Su coartada del parto se cae.');
  await pista('acusa24','La acusación','En la cena de Nochebuena, Candela acusa al doctor Salazar: un pinchazo detrás de la oreja; la Gaviota, con el chaquetón y la gorra de Olaso; la «entrega de M.» del libro de cuentas. Y su coartada se cae: la hora de la muerte la escribió él, y el pescador herido no existió.');
  narBtn('Ir al dispensario',()=>run(async()=>{narPaso('Bajamos todos por la calle del Puerto, bajo la nieve, en silencio. El doctor delante, con Ibarra al lado. Abre la puerta del dispensario con su propia llave.');await sleep(5000);goScene(3)}))}

// --- la Underwood del dispensario ---
function tipo24JS(txt,x0,y){let s='';[...txt].forEach((ch,i)=>{if(ch===' ')return;const c=ch.codePointAt(0),v=((i*7+Math.trunc(y)*3+c)%3+3)%3,
  id='g18nu'+c.toString(16).padStart(4,'0')+v;s+=`<use href="#${id}" x="${(x0+i*7.8-2.2).toFixed(1)}" y="${(y-12.5).toFixed(1)}"/>`});return s}
function papel24(){if(!d24().escrito)return;allSel('.papel23',g=>g.innerHTML=tipo24JS('No puedo vivir',-60,-96)+tipo24JS('con esta culpa.',-60,-78)+tipo24JS('Yo empujé a',-60,-60))}
async function cierra24(){const f=d24();if(f.cierre||!f.papel||!f.armario)return;f.cierre=1;save();await sleep(500);
  AU.sfx('paso');allSel('.doc24',g=>g.style.transform='translateX(70px)');
  await bubble('El doctor da un paso atrás… y echa a correr hacia la puerta de la trastienda.',2400);
  allSel('.doc24',g=>g.style.transform='translate(110px,8px) rotate(78deg)');
  await sleep(250);allSel('.eki24',g=>g.animate([{transform:'translateY(0)'},{transform:'translateY(-28px)'},{transform:'translateY(0)'},{transform:'translateY(-6px)'},{transform:'translateY(0)'}],{duration:620,easing:'ease-out'}));AU.sfx('guau');
  await sleep(450);AU.sfx('golpe');shake();
  allSel('.doc24',g=>g.animate([{transform:'translate(110px,8px) rotate(78deg)'},{transform:'translate(112px,-6px) rotate(72deg)'},{transform:'translate(110px,8px) rotate(78deg)'}],{duration:380,easing:'ease-out'}));await sleep(400);
  await bubble('Para no variar, Laika estaba en medio. El doctor tropieza con ella y cae de bruces contra el suelo.',4200);
  await talk('Aitor','(Le pone la rodilla en la espalda.) Quieto, doctor. Esta perra tiene un don: siempre está donde no tiene que estar.');
  AU.sfx('cerradura');
  await talk('Comisario Ibarra','(Le pone las esposas.) Ramón Salazar, queda usted detenido.');
  await talk('Dr. Salazar','(Desde el suelo, esposado. Ya no sonríe.) La morfina. En Francia la compro a peso; aquí la vendo a precio de oro. Al Casino, a San Sebastián… a gente que paga y calla. La «entrega de M.» era mía. Mi morfina.');
  await talk('Dr. Salazar','Julián iba a llevar su libro a la Guardia Civil. Me lo dijo él mismo en mi consulta, con su diagnóstico en la mano: «Yo ya no pierdo nada, doctor». Yo sí.');
  await talk('Dr. Salazar','La noche del 30, Olaso y Mateo estaban en la Punta esperando mis cajitas. La Gaviota, sola en el muelle chico. El chaquetón y la gorra de Olaso, a bordo. Un pinchazo detrás de la oreja… y a las rocas. Después, «suicidio, hacia las tres». A las tres yo estaba en un parto. Era perfecto.');
  await talk('Candela','Hasta que le vieron. Anselmo, desde el faro. Josefa Goñi, desde su ventana. Lola, desde las rocas.');
  await talk('Dr. Salazar','(Se encoge de hombros.) Los testigos son como las heridas, señora. Hay que cerrarlas.');
  await talk('Comisario Ibarra','Cierre usted la boca, doctor. (A Candela, sin mirarla.) …Buen trabajo, señora. Muy buen trabajo.');endTalk();
  persona('Dr. Salazar','Detenido en Nochebuena. Confiesa: compraba morfina en Francia y la vendía aquí («M.»); mató a Julián para que no llevara el libro a la Guardia Civil, y después a Anselmo, y quiso matar a los Goñi y a Lola. El pañuelo con la «A» lo cogió en casa de los Arrieta.');
  await pista('confesion24','La confesión del doctor','El doctor Salazar compraba morfina en Francia y la vendía aquí a quien pagara y callara: la «entrega de M.» era su morfina. Julián iba a llevar el libro a la Guardia Civil. La noche del 30 cogió la Gaviota con el chaquetón y la gorra de Olaso, le pinchó detrás de la oreja y lo dejó en las rocas; firmó «suicidio, hacia las tres», la hora de su parto. Después mató a Anselmo y quiso callar a los Goñi y a Lola.');
  narBtn('Volver a casa',()=>run(async()=>{narPaso('Ibarra se lleva al doctor. Lola se despide en la puerta con un abrazo que casi me tira al suelo. Volvemos a casa despacio, por la playa, con las perras delante y la nieve cayendo sobre el mar.');await sleep(5600);goScene(4)}))}

// --- el sello de CASO CERRADO ---
function sello24(anim){if(st.querySelector('.sello24'))return;const d=document.createElement('div');d.className='sello24';
  d.style.cssText='position:absolute;left:50%;top:44%;width:56%;pointer-events:none;z-index:30;transform:translate(-50%,-50%) rotate(-11deg)';
  d.innerHTML='<svg viewBox="0 0 440 170" style="width:100%;display:block;mix-blend-mode:multiply"><defs><filter id="sel24"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.4 1.6"/><feComposite in="SourceGraphic" operator="in"/></filter></defs>'+
   '<g filter="url(#sel24)" fill="none" stroke="#b0201c"><rect x="8" y="8" width="424" height="154" rx="10" stroke-width="7"/><rect x="20" y="20" width="400" height="130" rx="6" stroke-width="2.5"/></g>'+
   '<g filter="url(#sel24)" fill="#b0201c" font-family="Georgia, serif" text-anchor="middle"><text x="220" y="98" font-size="44" font-weight="bold" letter-spacing="2">CASO CERRADO</text><text x="220" y="132" font-size="14" letter-spacing="2">ALTAMAR · 24 DE DICIEMBRE DE 1927</text></g></svg>';
  st.appendChild(d);
  if(anim){d.animate([{transform:'translate(-50%,-50%) rotate(-11deg) scale(2.6)',opacity:0},{transform:'translate(-50%,-50%) rotate(-11deg) scale(1)',opacity:.95}],{duration:260,easing:'ease-in',fill:'forwards'});
    setTimeout(()=>{AU.sfx('golpe');shake()},240)}}

// --- ¡Feliz Navidad, Candela!: después del sello, como los carteles de Altamar, con nieve ---
function feliz24(anim){if(st.querySelector('.feliz24'))return;const o=document.createElement('div');o.className='feliz24 sello24';
  o.style.cssText='position:absolute;inset:0;z-index:35;background:#000;display:flex;align-items:center;justify-content:center;overflow:hidden;pointer-events:none;opacity:'+(anim?0:1)+';transition:opacity 2.2s';
  let nieve='';for(let k=0;k<60;k++){const x=(k*37)%100,dur=6+(k*7)%6,del=-((k*13)%11),r=1.5+(k%4)*.7;
    nieve+=`<i style="position:absolute;left:${x}%;top:-4%;width:${r*2}px;height:${r*2}px;border-radius:50%;background:#eef2f8;opacity:${.35+(k%5)*.12};animation:fel24 ${dur}s linear ${del}s infinite"></i>`}
  o.innerHTML='<style>@keyframes fel24{to{transform:translate(18px,110vh)}}</style>'+nieve+
   '<div style="position:relative;border:2px solid #b8a888;outline:1px solid #b8a888;outline-offset:6px;padding:22px 40px;font-family:Limelight,Georgia,serif;color:#e9dfc7;letter-spacing:.22em;text-align:center;background:#000">'+
   '<div style="font-size:clamp(14px,2.6vh,20px);letter-spacing:.35em;color:#b8a888">ALTAMAR · 1927</div>'+
   '<div style="margin:14px 0;font-size:clamp(22px,5.4vh,44px)">¡FELIZ NAVIDAD,<br>CANDELA!</div>'+
   '<div style="font-size:clamp(14px,2.4vh,18px);color:#b8a888">✦ &nbsp;24 DE DICIEMBRE&nbsp; ✦</div></div>';
  st.appendChild(o);if(anim)requestAnimationFrame(()=>requestAnimationFrame(()=>o.style.opacity=1))}

DAYS[24]=[
// ===== Periódico =====
{svg:SVG.periodico24,dark:0,tools:['mano','linterna','lupa'],cartel:'SÁBADO<br>24 DE DICIEMBRE DE 1927',
 spots:[
  {id:'p24cena',tool:'lupa',x:300,y:250,w:280,h:110,act:async()=>{await bubble('El doctor Salazar, el comisario Ibarra y la familia. Todos a la misma mesa. Esta noche.',3800)}},
  {id:'p24cal',tool:'lupa',x:540,y:250,w:280,h:110,act:async()=>{await bubble('«Para mí, el caso está cerrado.» Para mí, no.',3000)}},
 ],
 enter:async()=>{nar('Nochebuena. Se acaba el plazo de Ibarra.<br><br>Esta noche, Doña Leonor sienta a su mesa a las personalidades de Altamar, como cada año hacía Don Julián.<br><br><i>Todos a la misma mesa. Es ahora o nunca.</i>');
   narBtn('Ir a la comisaría',async()=>{narPaso('La comisaría, a media tarde. Ibarra ya tiene el gabán colgado y la cabeza en la cena.');await sleep(3800);goScene(1)})}},

// ===== La comisaría: convencer a Ibarra =====
{svg:SVG.comisaria24,dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>LA COMISARÍA',
 spots:[
  {id:'ibarra24s',tool:'mano',x:560,y:330,r:60,once:false,act:async()=>{if(d24().ibOk){await talk('Comisario Ibarra','A las ocho. Y sin números, señora.');endTalk();return}await ibarra24()}},
 ],
 enter:async()=>{const f=d24();nar('El despacho del comisario huele a tabaco frío y a papel. En la ventana, empieza a nevar.');
   if(f.ibOk){narBtn('Ir a la cena',()=>run(async()=>{narPaso('A las ocho, el palacete Arrieta tiene todas las ventanas encendidas. Nieva un poco.');await sleep(3600);goScene(2)}));return}
   await sleep(1600);await ibarra24()}},

// ===== La cena de Nochebuena =====
{svg:SVG.salon24,pre:()=>{if(!d24().llegada)allSel('.c24lola',g=>g.style.opacity=0)},dark:.05,tools:['mano','linterna','lupa','laika','eki'],laikaHome:300,ekiHome:420,cartel:'ALTAMAR<br>NOCHEBUENA EN EL PALACETE',
 laika:()=>({x:300,act:async()=>{await bubble('Laika se sienta muy formal junto a la chimenea, mirando el besugo. No pide. Solo mira.',3800)}}),
 ekiSpots:[
  {who:'Doña Leonor',x:168,y:330,act:async()=>{await bubble('Eki olfatea el borde del vestido negro de Doña Leonor y se va, sin más.',3400);ekiLog('Doña Leonor','la olfatea y se va, sin más.')}},
  {who:'Clara Arrieta',x:262,y:300,act:async()=>{await bubble('Eki apoya la cabeza en la rodilla de Clara. Clara, por primera vez en todo el caso, sonríe.',3800);ekiLog('Clara Arrieta','le apoya la cabeza en la rodilla; Clara sonríe.')}},
  {who:'Íñigo Arrieta',x:344,y:300,act:async()=>{await bubble('Eki le pide besugo a Íñigo con la mirada. Íñigo le pasa un trocito por debajo del mantel.',3800);ekiLog('Íñigo Arrieta','le da besugo por debajo del mantel.')}},
  {who:'Lola',x:428,y:300,act:async()=>{await bubble('Eki va derecha a Lola y le lame la mano. Lola se ríe bajito, por primera vez en toda la noche.',3800);ekiLog('Lola','le lame la mano; Lola se ríe.')}},
  {who:'Comisario Ibarra',x:604,y:330,act:async()=>{await bubble('Eki se tumba sobre las botas de Ibarra, que hace como que no la ve.',3400);ekiLog('Comisario Ibarra','se tumba sobre sus botas.')}},
  {who:'Dr. Salazar',x:512,y:300,act:async()=>{await bubble('Eki da dos pasos hacia el doctor y se para en seco. Se le eriza el lomo y gruñe, muy bajo. No se acerca.',4200);ekiLog('Dr. Salazar','en Nochebuena, gruñe y no se acerca. Como siempre.')}},
 ],
 spots:[
  {id:'leonor24',tool:'mano',x:168,y:340,r:42,once:false,act:async()=>{await talk('Doña Leonor','Mi marido presidía esta mesa cada Nochebuena. Este año la presido yo. (Seca.) El comisario dice que usted quiere hablar. Hable, cuando quiera.');endTalk()}},
  {id:'clara24',tool:'mano',x:262,y:300,r:36,once:false,act:async()=>{await talk('Clara Arrieta','Mi madre dice que estamos aquí por la tradición. Yo digo que por el qué dirán.');endTalk()}},
  {id:'inigo24',tool:'mano',x:344,y:300,r:36,once:false,act:async()=>{await talk('Íñigo Arrieta','(Levanta la copa, con desgana.) Por mi padre. Que esta cena la pagaba él.');endTalk()}},
  {id:'lola24',tool:'mano',x:428,y:300,r:36,once:false,act:async()=>{await talk('Lola','(Bajito, sin soltar la copa.) Me miran todos como a un mueble que no pega, Argentina.');await talk('Candela','Tú quédate tranquila. Y no le quites ojo a nadie.');endTalk()}},
  {id:'doctor24',tool:'mano',x:512,y:300,r:36,once:false,act:async()=>{await talk('Dr. Salazar','(Sonríe a Lola.) Me alegro de verla tan recuperada. Nos dio usted un buen susto.');await talk('Lola','(Se le va el color de la cara. No contesta.)');endTalk()}},
  {id:'ibarra24m',tool:'mano',x:604,y:340,r:42,once:false,act:async()=>{await talk('Comisario Ibarra','(Entre dientes.) Después del besugo. Y como me haga quedar mal, señora…');endTalk()}},
 ],
 enter:async()=>{const f=d24();
   if(f.coartada){narBtn('Ir al dispensario',()=>run(async()=>{goScene(3)}));return}
   if(!f.llegada){allSel('.c24lola',g=>g.style.opacity=0);nar('El comedor del palacete. En la puerta se queda un guardia de Ibarra.');await sleep(2400);
     AU.sfx('paso',.4);await sleep(500);AU.sfx('paso',.4);await bubble('Ibarra entra con Lola del brazo y la acompaña hasta su silla. Doña Leonor no mueve ni una ceja. El doctor, sí.',3600);
     allSel('.c24lola',g=>g.style.opacity=1);f.llegada=1;save();await sleep(1200)}
   nar('La mesa del palacete, con mantel de hilo, candelabro de plata y besugo. Doña Leonor en la cabecera; el comisario en la otra punta. Clara, Íñigo, Lola y el doctor Salazar, enfrente. El retrato de Don Julián, con crespón negro, preside la sala.<br><br><i>Puedo hablar con cada uno antes. Cuando esté lista, me dirijo a todos.</i>');
   narBtn('Dirigirse a los comensales',()=>run(acusa24))}},

// ===== El dispensario =====
{svg:SVG.dispensario24,pre:()=>{papel24();if(d24().cierre){allSel('.doc24',g=>{g.style.transition='none';g.style.transform='translate(110px,8px) rotate(78deg)'});allSel('.eki24',g=>g.style.display='')}},dark:.05,tools:['mano','linterna','lupa'],cartel:'ALTAMAR<br>EL DISPENSARIO DEL PUERTO',
 spots:[
  {id:'maquina24',tool:'mano',x:430,y:420,r:45,once:false,act:async()=>{const f=d24();if(f.escrito){await bubble('Ya está escrita. Ahora, a mirarla bien.',2200);return}
    f.escrito=1;save();for(let k=0;k<14;k++){AU.sfx('tic');await sleep(90)}AU.sfx('clic');papel24();await bubble('Escribo en su Underwood la frase de la nota de Anselmo: «No puedo vivir con esta culpa. Yo empujé a…». Ahora, con la lupa, a mirar bien las letras.',4600)}},
  {id:'papel24l',tool:'lupa',x:430,y:375,w:96,h:56,when:()=>!!d24().escrito,act:async()=>{const f=d24();if(f.papel){await bubble('La misma motita en todas las «a».',2200);return}
    await bubble('Todas las «a», con la misma motita pegada arriba a la derecha. Igual que en la nota de Anselmo.',4200);
    await talk('Comisario Ibarra','(Pone la nota al lado del papel. Las mira un buen rato.) …La misma máquina.');endTalk();f.papel=1;save();
    await pista('underwood24','La Underwood del dispensario','La Underwood del dispensario del doctor Salazar escribe todas las «a» con la misma motita arriba a la derecha: la nota falsa de Anselmo salió de esta máquina, delante del comisario Ibarra.');
    if(!f.armario){await talk('Comisario Ibarra','(Mira alrededor, al armario de cristal.) ¿Y qué más guarda usted aquí, doctor? Señora, mire en ese armario.');endTalk()}await cierra24()}},
  {id:'armario24',tool:'lupa',x:125,y:250,w:170,h:300,act:async()=>{const f=d24();if(f.armario){await bubble('El éter y las cajitas con el sello francés.',2200);return}
    await bubble('En el armario de cristal, un frasco ámbar: «Éter sulfúrico». Huele dulzón, como la ampolla de las rocas. Y detrás, una caja llena de cajitas de ampollas con un sello francés: «Morphine».',5200);
    f.armario=1;save();
    await pista('eter24','El armario del dispensario','En el armario del dispensario: éter sulfúrico, el olor dulzón de la ampolla rota de las rocas; y una caja de cajitas de ampollas de morfina con un sello francés. Las «cajitas pequeñas» de la lancha francesa.');
    if(!f.papel)await bubble('(Ahora, la máquina de escribir.)',2400);await cierra24()}},
 ],
 enter:async()=>{const f=d24();
   if(f.cierre){narBtn('Volver a casa',()=>run(async()=>{goScene(4)}));return}
   nar('El dispensario, de noche. El doctor enciende la lámpara él mismo, muy tranquilo. Ibarra no le quita ojo. En el mostrador, su Underwood.<br><br><i>La máquina. Y el armario.</i>')}},

// ===== En casa: la cena de Nochebuena =====
{svg:SVG.cocina24,dark:.1,tools:['mano'],sleep:1,laikaHome:150,ekiHome:620,cartel:'ALTAMAR<br>NOCHEBUENA, EN CASA',
 pre:()=>{if(d24().fin){allSel('.rubor24',g=>g.style.opacity=1);sello24(false);feliz24(false)}},
 enter:async()=>{const f=d24();
   if(f.fin){narBtn('Cerrar el caso',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Caso cerrado.')});return}
   nar('Casa. Una vela en la mesa, el besugo que ha sobrado de la pescadería, turrón y un poco de vino. Laika y Eki, tumbadas junto a la estufa, por fin. Fuera nieva sobre el mar.');
   await sleep(4200);
   await talk('Aitor','(Sirve un poco de vino.) El doctor Salazar… Todavía no me lo creo. El que firmó el informe, el que nos curaba a todos. El que vino a atender a Lola en el camerino.');
   await talk('Candela','El primer día estaba allí, en las rocas, al lado del cuerpo. Escribió «suicidio, hacia las tres» delante de nuestras narices. Y nadie le miró dos veces.');
   await talk('Aitor','Menos Eki. (La mira, dormida junto a la estufa.) No se le acercó ni una vez en todo el mes.');
   await talk('Candela','Por su morfina. Por una «M.» en un libro de cuentas. Mató a Julián, y luego a Anselmo, y le colgó aquella nota falsa.');
   await talk('Aitor','Y quemó la casa de los Goñi con el crío dentro. Si no llega a ser por la polea… (Se le quiebra la voz.) Y a Lola, con un cojín, en su propio camerino.');
   await talk('Candela','Todos los que vieron el farol verde esa noche. Uno detrás de otro.');
   await talk('Aitor','Y Leonor, confesando un asesinato para tapar a su hija. Y Clara, que solo estaba llevándole dinero a Josefa.');
   await talk('Candela','(Suspiro.) Lo que hace la gente por los suyos.');
   await sleep(600);
   await talk('Aitor','(Le da vueltas a la copa.) Candela… igual te parece una locura. Nos conocemos hace nada.');
   await talk('Aitor','Pero me gustaría que te quedaras a vivir aquí. Conmigo. Es que… las perras se han llevado tan bien que no quiero separarlas.');
   await talk('Candela','(Le miro por encima de la copa.) Ya… claro… por las perras.');
   endTalk();allSel('.rubor24',g=>g.style.opacity=1);
   await bubble('Aitor se pone rojo hasta las orejas.',2600);
   await talk('Candela','(Sonrío.) Sí, Aitor. Me quedo.');endTalk();
   f.fin=1;save();await sleep(900);
   sello24(true);await sleep(3600);
   feliz24(true);await sleep(2600);
   narAdd('<b>Caso cerrado.</b><br><br>¡Feliz Navidad, Candela!');
   narBtn('Cerrar el caso',()=>{endDay();SC=null;drawCal();show('cal');bubCal('Caso cerrado.')})}},
];
