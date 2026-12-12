/* The Gannet Rock Light: a story for Tales by Candlelight */
(window.STORIES=window.STORIES||[]).push({
id:'gannet',
title:'The Gannet Rock Light',
place:'Off the Cornish coast, January 1823',
blurb:'You are the new assistant keeper on a lighthouse a mile out to sea. A ship full of passengers is due at midnight, the old keeper is hiding a secret, and on the cliffs someone has lit a light that should not be there.',
length:'About 30 minutes',
color:'#1f4250',
align:'xMidYMid',start:'lStart',hub:'lHub',
res:{icon:'glass',start:6,max:6,label:c=>`${c} hour${c>1?'s':''} until the brig reaches the Rock`,empty:'The brig is upon the Rock',sub:'Everything you do takes time',cost:k=>`${k} hour${k>1?'s':''}`,risk:'there isn’t time',out:'lTime'},

ends:{son:'Father and son',keeper:'The keeper’s lamp',stand:'Stand off!',cave:'The cave at Carn Du',teeth:'The Teeth',wreck:'The wreck of the Constant'},

notes:{
 false:'A light on Carn Du swings like a ship’s stern lantern. It is a false light, luring ships onto the reef called the Teeth.',
 eyes:'Jory Penhale is going blind. He lights the lamp by feel.',
 rockets:'Two rockets fired from the gallery mean “Stand off! You are running into danger.”',
 carn:'A note on the mooring ring: “Carn Du, the stern lantern, when the Constant shows. N.T.”',
 debt:'Davey Penhale owes Nat Treen money, and Treen wanted the Rock’s light to fail.',
 cove:'To reach the cove under Carn Du, keep the Mewstone on your right hand and go in at half-tide.',
 davey:'Jory’s son Davey came out on Tuesday, asking when the Constant was due.'},

docs:{
 log:{t:'The Gannet Rock logbook, in Jory Penhale’s hand',b:`
<p>Jan. 2nd. Wind SW, fresh. Lamps lit 4.20. All well.</p>
<p>Jan. 7th. Wind W, moderate. Lamps lit 4.26. Supply boat. New assistant come out. A quick one, and reads well, which is more than I do now.</p>
<p>Jan. 13th. Wind backing S. Lamps lit 4.31. [[davey|D. came out in his boat Tuesday. Asked when the Constant brig was due, and how long the oil lasts in the lamps.]] Told him. God help me, he is my son.</p>
<p>Jan. 15th. Wind rising. Lamps lit. All w</p>
<p class="pr">The last line slopes off the ruling and runs into the margin. Pinned inside the front cover, in older, steadier ink:</p>
<p>[[cove|For the cove under Carn Du: keep the Mewstone on your right hand and go in at half-tide.]] Never at low water. J.P. 1809.</p>`},
 notice:{t:'A printed notice pinned to the store-room door',b:`
<p class="sc">CORPORATION OF TRINITY HOUSE<br>NOTICE TO KEEPERS</p>
<p class="pr">The light shall be exhibited from sunset to sunrise without fail. The Keeper shall trim the wicks every four hours and enter the same in the Journal.</p>
<p class="pr">Should a vessel be observed standing into danger, the Keeper shall [[rockets|fire two rockets from the gallery, which signify STAND OFF, YOU ARE RUNNING INTO DANGER]], and shall afterwards burn a blue light until the vessel has answered.</p>
<p class="pr">By order. Tower Hill, London, 1819.</p>`},
 letter:{t:'A letter folded small in Jory Penhale’s sea chest',b:`
<p>Saltcombe, Dec. 9th.</p>
<p>Father,</p>
<p>I owe Nat Treen forty pound and I cannot pay it, not if I fish till I am old. He says there is a way.</p>
<p>He says [[debt|if the Rock light were to fail one night when a ship is due, my debt is cleared]].</p>
<p>I told him I would sooner hang. He laughed, and said there are other ways to show a light. I don’t know what he means by it. I am frightened, Father, and I have no one else to tell.</p>
<p>Burn this.</p>
<p>D.</p>`},
 card:{t:'A scrap of oilcloth knotted round the mooring ring',b:`
<p>The writing is in tar, in a heavy, careless hand:</p>
<p class="sc">[[carn|TUES. CARN DU. THE STERN LANTERN<br>WHEN THE CONSTANT SHOWS. N.T.]]</p>
<p class="pr">It looks like a message passed from one boat to another, and lost.</p>`}
},

cover:`<svg viewBox="0 0 300 150" aria-hidden="true"><rect width="300" height="150" fill="#18232c"/><rect y="100" width="300" height="50" fill="#0e171c"/><polygon points="178,46 300,22 300,70" fill="url(#beamG)"/><path d="M120 108 C136 92 200 92 214 108Z" fill="#0b0f12"/><path d="M160 104 L166 50 L178 50 L184 104Z" fill="#cfc9bb"/><rect x="161" y="40" width="22" height="12" fill="#ffd98a"/><circle cx="172" cy="46" r="22" fill="url(#glow)"/><polygon points="158,40 172,30 186,40" fill="#2a2a2a"/><path d="M0 92 L40 70 L70 78 L96 98 L0 104Z" fill="#0b0f12"/><circle cx="54" cy="70" r="8" fill="url(#glow)"/><circle cx="54" cy="70" r="1.6" fill="#fff1c6"/><path d="M20 118 q12 -5 24 0 M120 128 q12 -5 24 0 M230 120 q12 -5 24 0" stroke="#5a7380" stroke-width="2" fill="none"/></svg>`,

svg:`<svg viewBox="0 0 800 400" class="gn">
<g data-if="k=ext">
 <rect width="800" height="400" fill="url(#skyN)"/>
 <rect data-if="dawn" width="800" height="400" fill="url(#skyD)"/>
 <rect data-if="dusk" width="800" height="400" fill="#4a3a3e" opacity=".55"/>
 <path d="M-20 60 C80 30 200 54 300 44 S480 26 560 52 L560 84 L-20 92Z" fill="#232733" opacity=".9"/>
 <path d="M420 112 C500 90 600 100 700 90 S800 98 820 104 L820 130 L420 134Z" fill="#262a35" opacity=".8"/>
 <g data-if="rockets"><circle cx="470" cy="70" r="40" fill="url(#redG)"/><circle cx="560" cy="44" r="34" fill="url(#redG)"/><path d="M548 128 Q540 90 560 46" stroke="#ff8a6a" stroke-width="2" fill="none" opacity=".6"/><path d="M552 128 Q500 100 470 72" stroke="#ff8a6a" stroke-width="2" fill="none" opacity=".6"/></g>
 <rect y="236" width="800" height="164" fill="url(#sea)"/>
 <rect data-if="dawn" y="236" width="800" height="164" fill="url(#seaD)"/>
 <g data-if="!cove">
  <path d="M0 236 L0 140 C30 132 60 120 100 118 C140 116 170 104 200 92 L226 96 C240 120 250 160 262 200 L280 236Z" fill="#0b0f12"/>
  <path d="M200 92 L226 96 C232 108 236 120 240 134 L214 120Z" fill="#1a2128"/>
  <g data-if="falsel"><circle cx="212" cy="96" r="30" fill="url(#glow)" class="dot" style="animation-duration:3s"/><g class="sway"><line x1="212" y1="78" x2="212" y2="92" stroke="#0b0f12" stroke-width="2"/><rect x="208" y="92" width="8" height="10" rx="1" fill="#ffd98a"/></g></g>
  <circle cx="60" cy="224" r="3" fill="#ffd98a" opacity=".7"/><circle cx="76" cy="228" r="2.5" fill="#ffd98a" opacity=".6"/><circle cx="96" cy="226" r="2.5" fill="#ffd98a" opacity=".5"/>
  <path d="M250 246 L276 236 L300 248 L320 240 L344 250 L330 256 L262 256Z" fill="#0b0f12"/>
  <path d="M256 252 q10 -6 20 0 M300 252 q10 -6 20 0" stroke="#d9e2e6" stroke-width="2" fill="none" opacity=".5"/>
  <path d="M470 262 C490 236 640 236 660 262Z" fill="#0b0f12"/>
  <path d="M470 262 C490 236 540 232 560 236 L548 262Z" fill="#161d22"/>
  <path d="M542 250 L552 120 L580 120 L590 250Z" fill="#c9c3b6"/>
  <path d="M566 250 L580 120 L580 120 L590 250Z" fill="#9c978c"/>
  <rect x="542" y="160" width="48" height="10" fill="#8f2f2a" opacity=".85"/><rect x="545" y="210" width="42" height="10" fill="#8f2f2a" opacity=".85"/>
  <rect x="546" y="118" width="40" height="6" fill="#2a2a2a"/>
  <rect x="550" y="96" width="32" height="22" fill="#2a2a2a"/>
  <g data-if="beam"><g class="sweep" style="transform-origin:566px 106px"><polygon points="566,104 820,40 820,170" fill="url(#beamG)"/><polygon points="566,104 300,48 300,150" fill="url(#beamG)" opacity=".6"/></g><circle cx="566" cy="106" r="46" fill="url(#glow)"/><rect x="552" y="98" width="28" height="18" fill="#ffe8a8"/></g>
  <g data-if="!beam"><rect x="552" y="98" width="28" height="18" fill="#3a3a3a"/></g>
  <polygon points="546,96 566,80 586,96" fill="#1a1a1a"/>
  <g data-if="ship"><path d="M664 270 L770 270 L758 286 L676 286Z" fill="#0a0d10"/><line x1="696" y1="270" x2="696" y2="196" stroke="#0a0d10" stroke-width="3"/><line x1="738" y1="270" x2="738" y2="206" stroke="#0a0d10" stroke-width="3"/><path d="M682 212 L712 212 L710 236 L684 236Z M682 240 L712 240 L710 262 L684 262Z M724 222 L752 222 L750 244 L726 244Z M724 248 L752 248 L750 266 L726 266Z" fill="#1d2329"/><circle cx="672" cy="270" r="10" fill="url(#glow)"/><rect x="670" y="266" width="4" height="5" fill="#ffd98a"/></g>
 </g>
 <g data-if="cove">
  <path d="M0 0 L250 0 C280 80 300 160 310 260 L0 300Z" fill="#0b0f12"/>
  <path d="M800 0 L560 0 C520 90 510 180 520 280 L800 300Z" fill="#0b0f12"/>
  <path d="M250 0 C280 80 300 160 310 260 L290 260 C280 170 262 90 236 0Z" fill="#1a2128"/>
  <path d="M330 300 C340 230 380 200 420 200 C460 200 494 232 500 300Z" fill="#050708"/>
  <rect x="300" y="168" width="230" height="14" fill="#141a1f"/>
  <path d="M404 166 C402 140 408 126 418 122 C428 126 432 140 432 166Z" fill="#050708"/><circle cx="418" cy="114" r="8" fill="#050708"/>
  <line x1="428" y1="140" x2="470" y2="70" stroke="#050708" stroke-width="3"/>
  <g data-if="falsel"><circle cx="472" cy="78" r="44" fill="url(#glow)"/><g class="sway" style="transform-origin:472px 68px"><rect x="466" y="70" width="12" height="15" rx="2" fill="#ffd98a"/></g></g>
  <path d="M352 220 C350 202 356 194 364 192 C372 194 376 204 374 220Z M378 222 C376 206 382 198 390 196 C398 198 400 208 398 222Z" fill="#050708"/>
 </g>
 <path d="M30 300 q16 -7 32 0 M180 330 q16 -7 32 0 M420 310 q16 -7 32 0 M640 340 q16 -7 32 0 M720 300 q16 -7 32 0 M90 370 q16 -7 32 0 M520 372 q16 -7 32 0" stroke="#5a7380" stroke-width="2.4" fill="none" opacity=".7"/>
 <g data-if="boat"><path d="M380 318 L440 318 L432 330 L388 330Z" fill="#0a0d10"/><path d="M404 318 C402 300 408 292 414 290 C420 292 424 300 422 318Z" fill="#0a0d10"/><line x1="384" y1="326" x2="356" y2="340" stroke="#0a0d10" stroke-width="2.5"/><line x1="436" y1="326" x2="464" y2="340" stroke="#0a0d10" stroke-width="2.5"/></g>
 <g data-if="!dawn" data-rain="0 0 840 420 60"></g>
</g>
<g data-if="k=int">
 <rect width="800" height="400" fill="#4a4740"/>
 <path d="M0 0 C200 30 600 30 800 0 V400 C600 370 200 370 0 400Z" fill="#5a564d"/>
 <rect y="312" width="800" height="88" fill="#2a2622"/><rect y="308" width="800" height="5" fill="#3d3832"/>
 <g data-if="room=lantern">
  <rect width="800" height="400" fill="#141c22"/>
  <rect y="230" width="800" height="170" fill="url(#sea)"/>
  <g data-rain="0 0 800 240 30"></g>
  <path d="M0 40 L800 40 M0 230 L800 230 M120 40 L80 400 M300 40 L290 400 M500 40 L510 400 M680 40 L720 400" stroke="#2b2f33" stroke-width="10"/>
  <rect y="300" width="800" height="100" fill="#222"/><rect y="296" width="800" height="6" fill="url(#brass)"/>
  <circle cx="400" cy="170" r="150" fill="url(#glow)"/>
  <rect x="366" y="210" width="68" height="90" fill="#3a3326"/>
  <g fill="none" stroke="url(#brass)" stroke-width="5"><path d="M300 170 a100 100 0 0 1 200 0"/><path d="M320 176 a80 80 0 0 1 160 0"/><path d="M340 182 a60 60 0 0 1 120 0"/></g>
  <g fill="#fff1c6"><path class="flame" d="M346 190 c-6 10 -5 18 0 20 c5 -2 6 -10 0 -20Z"/><path class="flame" d="M372 186 c-6 10 -5 18 0 20 c5 -2 6 -10 0 -20Z"/><path class="flame" d="M400 184 c-6 10 -5 18 0 20 c5 -2 6 -10 0 -20Z"/><path class="flame" d="M428 186 c-6 10 -5 18 0 20 c5 -2 6 -10 0 -20Z"/><path class="flame" d="M454 190 c-6 10 -5 18 0 20 c5 -2 6 -10 0 -20Z"/></g>
  <rect x="330" y="206" width="140" height="8" fill="url(#brass)"/>
  <g data-if="jory"><path d="M560 400 C556 330 570 290 600 278 C630 290 644 330 640 400Z" fill="#0d1014"/><circle cx="600" cy="262" r="17" fill="#0d1014"/><path d="M580 258 C580 240 620 240 620 258Z" fill="#0d1014"/></g>
 </g>
 <g data-if="room=watch">
  <rect x="520" y="70" width="150" height="150" rx="75" fill="#141c22"/><rect x="520" y="70" width="150" height="150" rx="75" fill="none" stroke="#2a2622" stroke-width="10"/>
  <g data-rain="530 70 130 150 12"></g>
  <path d="M595 70 V220 M520 145 H670" stroke="#2a2622" stroke-width="5"/>
  <rect x="80" y="230" width="300" height="16" fill="#5a3f2a"/><rect x="100" y="246" width="16" height="66" fill="#3e2c1e"/><rect x="344" y="246" width="16" height="66" fill="#3e2c1e"/>
  <rect x="150" y="216" width="110" height="16" fill="#e6ddcc"/><path d="M205 216 V232" stroke="#8a7a62"/>
  <rect x="290" y="196" width="10" height="36" fill="#d9cfb8"/><path class="flame" d="M295 184 c-4 6 -4 11 0 12 c4 -1 4 -6 0 -12Z" fill="#ffe8a8"/><circle cx="295" cy="196" r="44" fill="url(#glow)"/>
  <circle cx="140" cy="110" r="30" fill="#3e2c1e"/><circle cx="140" cy="110" r="24" fill="#e6ddcc"/><line x1="140" y1="110" x2="154" y2="98" stroke="#26314a" stroke-width="2"/>
  <g data-if="jory"><path d="M420 400 C416 330 430 290 460 278 C490 290 504 330 500 400Z" fill="#14171c"/><circle cx="460" cy="262" r="17" fill="#14171c"/><path d="M476 270 l22 -6" stroke="#14171c" stroke-width="4"/><circle cx="500" cy="262" r="4" fill="#d06a3a" opacity=".8"/></g>
 </g>
 <g data-if="room=store">
  <ellipse cx="140" cy="290" rx="60" ry="22" fill="#3e2c1e"/><rect x="80" y="200" width="120" height="90" fill="#5a3f2a"/><ellipse cx="140" cy="200" rx="60" ry="20" fill="#6b4b33"/><path d="M80 230 h120 M80 262 h120" stroke="#2a1d14" stroke-width="5"/>
  <ellipse cx="270" cy="296" rx="48" ry="18" fill="#3e2c1e"/><rect x="222" y="226" width="96" height="70" fill="#5a3f2a"/><ellipse cx="270" cy="226" rx="48" ry="16" fill="#6b4b33"/>
  <rect x="380" y="250" width="150" height="62" fill="#6b5a40"/><text x="455" y="288" font-family="IM Fell English,serif" font-size="18" text-anchor="middle" fill="#2a1d14">SIGNALS</text>
  <path d="M400 250 L412 200 M430 250 L438 196 M470 250 L466 198" stroke="#8f2f2a" stroke-width="6"/>
  <rect x="580" y="110" width="90" height="120" fill="#d9cfb8"/><path d="M596 136 h58 M596 152 h58 M596 168 h50 M596 184 h58 M596 200 h40" stroke="#6b5f55" stroke-width="3"/>
  <circle cx="680" cy="300" r="30" fill="none" stroke="#7a6a4a" stroke-width="7"/><circle cx="680" cy="300" r="18" fill="none" stroke="#7a6a4a" stroke-width="7"/>
  <circle cx="300" cy="120" r="70" fill="url(#glow)"/><rect x="292" y="100" width="16" height="24" fill="#ffe3a0"/><rect x="290" y="96" width="20" height="5" fill="url(#brass)"/>
 </g>
 <g data-if="room=living">
  <rect x="80" y="180" width="110" height="132" fill="#1a1a1a"/><rect x="104" y="226" width="62" height="40" fill="#2a0f08"/><circle cx="135" cy="246" r="60" fill="url(#fire)"/><rect x="108" y="236" width="54" height="24" fill="#ff8a3d" opacity=".7"/><rect x="124" y="60" width="22" height="120" fill="#1a1a1a"/>
  <rect x="300" y="250" width="200" height="62" fill="#4a3424"/><path d="M300 250 C300 226 500 226 500 250Z" fill="#5a3f2a"/><rect x="390" y="256" width="20" height="16" fill="url(#brass)"/>
  <rect x="560" y="200" width="200" height="40" fill="#3e2c1e"/><rect x="566" y="190" width="188" height="14" fill="#9a907e"/>
  <rect x="330" y="120" width="70" height="90" fill="#2a2622"/><rect x="338" y="128" width="54" height="74" fill="#e6ddcc"/><path d="M352 186 l14 -30 l14 30Z" fill="#26314a"/>
 </g>
</g>
</svg>`,

P:{
lStart:{sc:{k:'ext',dusk:1,beam:0},w:'Gannet Rock, at sunset',t:()=>`
Gannet Rock is a tooth of black granite a mile off the Cornish coast, and the lighthouse stands on it like a white finger raised for silence. You have been its assistant keeper for nine days.

The wind has been backing all afternoon. Now the sea is grey and heaving, and the sky over Saltcombe has gone the colour of a bruise.

At sunset Jory Penhale climbs to the lantern, as he has every evening for thirty years, and you climb behind him with the oil can.`,
ch:()=>[{t:'Follow him up the stair',to:'lLamp'}]},

lLamp:{sc:{k:'int',room:'lantern',jory:1},w:'The lantern room',t:()=>`
The lantern room is all glass and brass, and in the middle of it the great lamp stands in its ring of reflectors like a sun waiting to be born.

Jory lights the first wick by feel. You watch his fingers walk along the brass, find the wick, lose it, find it again. He misses the second wick entirely and puts his taper to the empty air beside it.

You light it for him. He says nothing. Neither do you.

When all twelve are burning he stands back, and the light goes out over the sea.

‘There’s a brig due,’ he says. ‘The Constant, out of Bristol, with a hold full of passengers bound for Halifax. She’ll raise the Rock about midnight if this wind holds.’ He turns his clouded eyes toward you. ‘The light never goes out, my handsome. Not for storm, not for sickness, not for God Almighty.’`,
ch:()=>[{t:'Begin the night watch',to:'lHub'}]},

lHub:{sc:{k:'int',room:'watch',jory:1},w:'The watch room',t:()=>{
 let a=S.first?`The tower is five rooms stacked like coins: the store at the bottom, then the living room, the bedroom, the watch room, and the lantern at the top, with an iron gallery running round outside it. Below the store are the landing stage and the boat.

Jory has settled in the watch room with his pipe, facing a sea he can no longer properly see.

Six hours, perhaps, until the brig.`:`The tower hums in the wind like a struck bell. Jory sits in the watch room with his pipe gone cold, listening to the sea.`;
 if(!S.first&&has('false'))a+=`\n\nOut on Carn Du, the false light swings.`;
 if(S.c===1)a+=`\n\nOne hour left. Somewhere out in the dark, the Constant is coming.`;
 return a},
ch:()=>[
 {t:'Go out on the gallery and look at the coast',to:'lGallery',c:1,if:()=>!V('@lGallery')},
 {t:'Read the logbook',to:'lLog',c:1,if:()=>!hd('log')},
 {t:'Search the store room',to:'lStore',c:1,if:()=>!V('@lStore')},
 {t:'Open Jory’s sea chest while he isn’t looking',to:'lChest',c:1,if:()=>!hd('letter')},
 {t:'Go down to the landing stage',to:'lLanding',c:1,if:()=>!hd('card')},
 {t:'Sit with Jory',to:'lJory'},
 {t:'Fire two rockets from the gallery',to:'endStand',if:()=>F('kit')&&has('rockets')&&has('false')},
 {t:'Take the boat to the cove under Carn Du',to:'lRow',c:2,if:()=>has('false')||has('carn')},
 {t:'Keep the watch and trust the light',to:'endWreck'}]},

lGallery:{sc:{k:'ext',beam:1,falsel:1},w:'The gallery',note:['false'],t:()=>`
The wind nearly takes you off your feet. You grip the rail and look east toward the mainland: the black wall of cliffs, the white thread of surf at their feet, and Saltcombe’s few lights huddled in the cove.

Then, on the headland they call Carn Du, a light. Not a window. It swings, slow and regular, the way a lantern swings at the stern of a ship riding at anchor.

But there is no anchorage under Carn Du. There is only the Teeth, a reef that has eaten more ships than anyone in Saltcombe likes to count.

Any captain who sees that light will think: there is a ship at anchor, so there is safe water, so I will steer for it.`,
ch:()=>[{t:'Go back inside out of the wind',to:'lHub'}]},

lLog:{sc:{k:'int',room:'watch',jory:1},w:'The watch room',doc:'log',t:()=>`
The logbook lies open on the watch-room table, its pages ruled in Jory’s careful columns: date, wind, weather, lamps lit, remarks. Jory hums to himself and does not turn round. You leaf back a few weeks.`,
ch:()=>[{t:'Close the logbook',to:'lHub'}]},

lStore:{sc:{k:'int',room:'store'},w:'The store room',doc:'notice',on:()=>{S.f.kit=1},t:()=>`
Oil casks, spare wicks, a coil of rope, the boat’s oars. Pinned to the door is a printed notice from Trinity House, brown with damp.

Beneath it stands a wooden case stencilled SIGNALS. Inside, packed in straw, are four rockets and two blue lights. You take two of the rockets and put them inside your coat, without quite knowing why.`,
ch:()=>[{t:'Climb back up to the watch room',to:'lHub'}]},

lChest:{sc:{k:'int',room:'living'},w:'The living room',doc:'letter',t:()=>`
Jory’s sea chest is not locked. You feel like a thief lifting the lid.

Inside: a Sunday coat, a Bible, a child’s carved boat with the paint worn off it, and a letter folded very small, read so many times the folds have split.`,
ch:()=>[{t:'Put everything back as it was',to:'lHub'}]},

lLanding:{sc:{k:'ext',beam:1,falsel:1,boat:1},w:'The landing stage',doc:'card',t:()=>`
The landing stage is slick and loud with spray. The boat knocks against its fenders like something that wants to be let in.

Something pale is caught round the iron mooring ring: a scrap of oilcloth, knotted tight, with writing on it.`,
ch:()=>[{t:'Climb back up out of the spray',to:'lHub'}]},

lJory:{sc:{k:'int',room:'watch',jory:1},w:'The watch room',t:()=>S.first?`
Jory turns his head when you sit down beside him. ‘That you, my handsome?’

The pipe glows and fades. Behind him the window is black, and every few seconds the beam goes over the water outside like a slow hand.`:`Jory waits, pipe in hand, the beam going over and over the water behind him.`,
ch:()=>[
 {t:'Ask him about the brig',to:'lJBrig',if:()=>!V('@lJBrig')},
 {t:'Ask him, gently, about his eyes',to:'lJEyes',if:()=>!has('eyes')},
 {t:'Ask him about his son',to:'lJDavey',if:()=>has('davey')&&!V('@lJDavey')},
 {t:'Read him Davey’s letter',to:'lJLetter',if:()=>hd('letter')&&has('false')},
 {t:'Leave him to his pipe',to:'lHub'}]},

lJBrig:{sc:{k:'int',room:'watch',jory:1},w:'The watch room',t:()=>`
‘Two hundred ton,’ says Jory. ‘Cap’n Ellery. A good seaman. He knows this coast, knows to give the Teeth a wide berth by day.’

He sucks on the pipe.

‘By night he steers by us. And by whatever else he sees.’`,
ch:()=>[{t:'Wait',to:'lJory'}]},

lJEyes:{sc:{k:'int',room:'watch',jory:1},w:'The watch room',note:['eyes'],t:()=>`
For a long time he says nothing, and you think he will not answer.

‘Two winters,’ he says at last. ‘Started like a fog on a window. Now I see the lamp as a blur, and you as a shadow, and the sea not at all.’ He taps the pipe on his knee. ‘If Trinity House knew, they’d put me ashore. Thirty years on this Rock. I’d die ashore inside a twelvemonth.’

He turns his face toward you.

‘You’ve been lighting the wicks I miss. Don’t think I haven’t heard you doing it.’`,
ch:()=>[{t:'Say you won’t tell anyone',to:'lJory'}]},

lJDavey:{sc:{k:'int',room:'watch',jory:1},w:'The watch room',t:()=>`
‘Davey’s a good lad who was never lucky,’ says Jory. ‘His boat leaks, his nets tear, and he owes money to the wrong man.’

‘Nat Treen?’

The pipe stops halfway to his mouth.

‘He came out Tuesday,’ Jory says slowly. ‘Asked about the brig. Asked how long the oil lasts. I told him, because he’s my son.’ He sets the pipe down. ‘I’m an old fool.’`,
ch:()=>[{t:'Wait',to:'lJory'}]},

lJLetter:{sc:{k:'int',room:'watch',jory:1},w:'The watch room',t:()=>`
He cannot read it himself. So you read it to him, by the candle, every word, while the beam goes round and round outside.

When you come to Burn this, he puts out his hand, and you give him the letter, and he holds it against his chest.

‘Other ways to show a light,’ he says. ‘A stern lantern on Carn Du. That’s Treen’s doing, and my boy holding the pole.’

He gets up. He is surer on his feet than you have ever seen him.

‘I know the way into that cove blind,’ he says. ‘I’ve rowed it blind these two winters. You keep the light.’`,
ch:()=>[
 {t:'Let him go, and keep the light yourself',to:'endKeeper'},
 {t:'Go in his place',to:'lRow',c:2}]},

lRow:{sc:{k:'ext',beam:1,falsel:1,boat:1},w:'Between the Rock and the shore',t:()=>`
You lower the boat into a sea that would like to kill you, and you row.

The Rock’s beam goes over your head every few seconds, lighting the spray like a shower of sparks. Ahead, the false light swings on Carn Du, patient and friendly.

Between you and it, somewhere, lie the Teeth.`,
ch:()=>[
 {t:'Steer straight for the swinging light',to:'endTeeth'},
 {t:'Keep the Mewstone on your right hand, and wait for half-tide',to:'lCove',if:()=>has('cove')}]},

lCove:{sc:{k:'ext',cove:1,falsel:1},w:'The cove under Carn Du',t:()=>`
You keep the Mewstone on your right hand and wait, rocking, until the water lifts. Then a gap opens in the white, and you slide through it into the cove under Carn Du, where the sea is suddenly, eerily still.

On a ledge above the cave mouth a man holds a long pole with a ship’s lantern hanging from the end, swinging it slow and steady. Others wait in the dark below with ropes and grappling hooks.

The man with the lantern is young and broad, with Jory’s jaw. Davey Penhale sees your face in the swinging light and goes white.`,
ch:()=>[
 {t:'Tell him his father is going blind, alone in the tower tonight',to:'endSon',if:()=>has('eyes')},
 {t:'Tell him his father kept his letter',to:'lCoveLetter',if:()=>hd('letter')&&!V('@lCoveLetter')},
 {t:'Threaten him with the Revenue men',to:'endCave'},
 {t:'Climb up and snatch the pole',to:'endCave'}]},

lCoveLetter:{sc:{k:'ext',cove:1,falsel:1},w:'The cove under Carn Du',t:()=>`
‘He kept it,’ you call up. ‘He didn’t burn it. It’s in his chest, next to a carved boat.’

Davey’s face twists.

‘Then he knows what I am,’ he says. ‘And he’ll never forgive it.’

But the lantern keeps swinging. Below, in the dark, someone laughs.`,
ch:()=>[
 {t:'Tell him his father is going blind, alone in the tower tonight',to:'endSon',if:()=>has('eyes')},
 {t:'Threaten him with the Revenue men',to:'endCave'},
 {t:'Climb up and snatch the pole',to:'endCave'}]},

/* endings */
endSon:{end:'son',sc:{k:'ext',dawn:1,beam:1},w:'Gannet Rock, at dawn',t:()=>`
‘He’s been lighting that lamp by feel for two winters,’ you tell him. ‘So that nobody would put him ashore. He’s up there now, on his own, keeping a light that you’re trying to make a liar of.’

For a moment Davey Penhale does not move.

Then he lifts the pole high and brings it down, lantern and all, into the black water. The light goes out with a hiss. Below, men curse and scatter into the cave.

Out at sea, Captain Ellery of the Constant sees one light only, the Rock’s, steady and white. He puts his helm over and gives the Teeth a wide berth, and never knows how close it was.

Davey rows you back. He does not say a word the whole mile. At dawn you find him in the lantern room with his father, trimming the wicks, and Jory is guiding his hands.

In the spring, Trinity House sends out a new assistant keeper to Gannet Rock. His name is Davey Penhale.`},

endKeeper:{end:'keeper',sc:{k:'int',room:'lantern'},w:'The lantern room, all night',t:()=>`
Jory goes down the ladder into the dark with the boat, and you are alone with the light.

Twelve wicks. Every hour you trim them, the way he showed you, your hands black with soot. The wind screams round the gallery. Twice you think the glass will go.

At half past twelve, far off on Carn Du, the swinging light goes out.

At one, a brig’s lights pass the Rock to seaward, well clear of the Teeth, and dwindle away toward Falmouth.

At dawn the boat comes back with two men in it. Jory never tells you what passed between them in the cove, and you never ask. But that night it is Davey who climbs to the lantern with the taper, and Jory who sits in the watch room with his pipe, listening to his son light every wick.`},

endStand:{end:'stand',sc:{k:'ext',beam:1,falsel:1,ship:1,rockets:1},w:'The gallery, a little before midnight',t:()=>`
You strike the match in the lee of the lantern. The first rocket goes up with a scream, bursts red over the sea; the second follows it, higher.

Stand off. You are running into danger.

Out in the dark the Constant’s lights hang still for a long moment. Then they swing, slowly, slowly, as she goes about and claws her way back out to sea.

By morning she is safe in Falmouth with every passenger aboard.

On the beach under Carn Du the Revenue men find a ship’s lantern on a long pole, and three men hiding in the cave. One of them is Davey Penhale.

${has('eyes')||hd('letter')?'Jory does not speak for a week. Then, one evening, lighting the wicks by feel, he says: ‘You did right, my handsome.’ And after a while: ‘The light never goes out. Not even for sons.’':'Jory does not speak for a week. You never find out why.'}`},

endCave:{end:'cave',sc:{k:'ext',cove:1,falsel:1},w:'The cave at Carn Du',t:()=>`
Hands seize you from the dark before you have taken three steps. Someone ties your wrists with wet rope and sits you at the back of the cave, among casks and stolen sails.

You hear everything. The shout from the cliff. The terrible grinding sound, far out, of a ship finding the Teeth. Men running down to the water with carts and lanterns.

By the grace of God and the Saltcombe gig, every soul aboard the Constant is brought ashore alive. The brig herself is matchwood by morning, and her cargo is gone up the cliff paths before the Revenue men arrive.

At dawn someone cuts your ropes. You look up and see Jory’s jaw, and Jory’s hands, and a face that will not meet your eyes.

Davey Penhale leaves Saltcombe that week. Nobody hears of him again.`},

endTeeth:{end:'teeth',sc:{k:'ext',beam:1,falsel:1},w:'The Teeth',t:()=>`
You steer for the friendly light, exactly as Nat Treen meant every captain to.

The Teeth take the boat out from under you without even slowing down.

You spend the rest of the night clinging to a spur of rock with the sea pulling at your legs, watching the false light swing, and later, much later, watching the lights of a brig come on toward it, and on, and on.

The Saltcombe gig takes you off at dawn, along with every passenger of the Constant, cold and soaked and alive. The brig is matchwood.

${has('eyes')?'Jory keeps the light all night alone, by feel. It never goes out. It was never the light that failed.':'The light on the Rock burns all night. It never goes out. It was never the light that failed.'}`},

endWreck:{end:'wreck',sc:{k:'ext',beam:1,falsel:1,ship:1},w:'The watch room, at midnight',t:()=>`
You sit with Jory and keep the watch, as the rules say, and the great lamp burns white and true above you.

At a little before midnight the Constant’s lights appear out of the rain to the west. She sees the Rock. She sees, too, a lantern swinging on Carn Du, like a ship riding safe at anchor. Captain Ellery sets his course between the two.

At half past twelve, she strikes the Teeth.

By the grace of God and the Saltcombe gig, every soul aboard is brought ashore alive. The brig is matchwood by morning, and her cargo is gone up the cliff paths long before the Revenue men arrive.

Jory blames himself. He is sure, to the end of his days, that his eyes failed and the light failed with them. You tell him it burned all night. He never quite believes you.`},

lTime:{end:'wreck',sc:{k:'ext',beam:1,falsel:1,ship:1},w:'Gannet Rock, at midnight',t:()=>`
You hear it before you see it: a shout carried on the wind, very faint, from somewhere out to the west.

You are too late. The Constant’s lights are already past the Rock, steering for the lantern swinging on Carn Du as if it were a harbour, and there is nothing in the world you can do now but watch.

At half past twelve, she strikes the Teeth.

By the grace of God and the Saltcombe gig, every soul aboard is brought ashore alive. The brig is matchwood by morning, and her cargo is gone up the cliff paths before the Revenue men arrive.

The light on Gannet Rock burned all night. It never went out. That was never the trouble.`}
}
});
