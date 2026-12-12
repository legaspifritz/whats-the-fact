/* The Lantern at Blackmere: a story for Tales by Candlelight */
(window.STORIES=window.STORIES||[]).push({
id:'blackmere',
title:'The Lantern at Blackmere',
place:'The Yorkshire moors, November 1847',
blurb:'You are sent to value a dead man’s library before the house is sold at noon. A lantern burns in the west window, and you are told not to touch it. Out on the moor, something answers.',
length:'About 40 minutes',
color:'#5b2a26',
start:'trap',hub:'library',
res:{icon:'candle',start:6,max:9,label:c=>`${c} inch${c>1?'es':''} of candle`,empty:'Your candle is out',sub:'Each place you search burns some',cost:k=>`${k} inch${k>1?'es':''}`,risk:'the candle won’t last',out:'endDark'},

ends:{home:'The lantern home',two:'Two for come',knock:'A knock at the door',law:'An inheritance',xmas:'Perhaps at Christmas',ash:'Ash in the grate',mere:'The bright grass',cat:'A fair catalogue',dark:'The candle gutters'},

notes:{
 curlew:'Edmund kept his desk key at the curlew’s page in Bewick.',
 alive:'Rosamund Varley did not drown.',
 lantern:'Rosamund asked her father to set the lantern in the west window if she might come home.',
 crook:'She is at Crook Farm, under Hollin Clough, with Ann Garside.',
 wall:'On the moor, keep the wall on your left hand. Never the bright grass.',
 three:'Three flashes mean “I am here.” Two mean “come.” One means “goodnight.”',
 two:'Two flashes of the lantern mean “come.”',
 answer:'Something out on the moor answers the lantern, three flashes at a time.'},

docs:{
 stone:{t:'The two newest stones in the Blackmere graveyard',b:`
<p class="sc">EDMUND VARLEY<br>of Blackmere<br>died 9th October 1847, aged 63 years</p>
<p>Beside it, older, greener with lichen:</p>
<p class="sc">ROSAMUND<br>only child of Edmund Varley<br>drowned in Blackmere<br>12th November 1839, aged 17 years</p>
<p>Underneath, cut deep: “And the sea gave up the dead which were in it.”</p>`},
 margins:{t:'Bewick’s History of British Birds, the margins, in Edmund Varley’s hand',b:`
<p>Beside the lapwing. Nov. 1839. The coffin was light. Hartley the joiner said nothing. I paid him for his silence and he took it.</p>
<p>Beside the fieldfare. March 1840. A letter from Liverpool, in her hand. Alive. I have told the county she is drowned and the county has wept for her. I cannot now unsay it. I will not.</p>
<p>Beside the wren. 1843. Her fourth letter. She teaches mill girls their letters. She asks nothing but my blessing. I have put it with the others, in the sermons, where H. will never look.</p>
<p>Beside the curlew. I keep the key of my desk here, because the curlew cries on the moor like a lost child and I am owed the reminder. [[curlew|The key sleeps with the curlew.]]</p>
<p>Beside the barn owl. Sept. 1847. Tonight I carried the lantern to the west window and could not set it down. Pride is a kind of stone. I have sat on it eight years.</p>
<p>Beside the snipe. Oct. 3rd. Ann Garside writes that she has come north. An hour’s walk. I am too ill to walk it. I have done what I can with ink. God forgive me, [[alive|she did not drown]].</p>`},
 letter:{t:'The eleventh letter, found in a hollowed book of sermons',b:`
<p>Ancoats, Manchester. 14th March 1846.</p>
<p>Dear Father,</p>
<p>This is my eleventh letter, and I think it must be the last, because I cannot keep writing into silence and calling it hope.</p>
<p>I am well. I have forty girls from the mills in my schoolroom. Some of them can write their names now, and one writes poems which are better than mine ever were. You would not approve of her spelling.</p>
<p>I do not ask to be forgiven for refusing Mr. Cawthorne. I would refuse him again. I ask only to know whether I may come home.</p>
<p>When I was small and lost on the moor you set the lantern in the west window and I walked toward it. If ever you would have me back, [[lantern|set the lantern in the west window again]], and I will know, wherever I am, because Ann Garside will write and tell me.</p>
<p>Your daughter, [[alive|who did not drown]],<br>Rosamund</p>`},
 map:{t:'A map of Blackmere parish, pencilled over, folded into the Gazetteer',svg:`<svg viewBox="0 0 400 200" aria-label="Pencil map: the Hall, a wall running west to Crook Farm, and the mere shaded dark below it"><g fill="none" stroke="#3a3f52" stroke-width="1.6"><rect x="318" y="96" width="44" height="22"/><path d="M318 104 L250 100 L180 92 L110 86 L64 78" stroke-dasharray="5 3" stroke-width="2.4"/><path d="M40 60 l18 0 0 18 -18 0Z"/><path d="M60 30 C90 10 130 18 150 40"/></g><ellipse cx="190" cy="140" rx="64" ry="20" fill="#3a3f52" opacity=".55"/><ellipse cx="190" cy="140" rx="84" ry="30" fill="none" stroke="#3a3f52" stroke-dasharray="2 3"/><g font-family="IM Fell English,serif" font-size="14" fill="#2a3047" font-style="italic"><text x="322" y="134">the Hall</text><text x="12" y="96">Crook</text><text x="70" y="26">Hollin Clough</text><text x="160" y="178">Blackmere</text><text x="186" y="84">wall</text></g></svg>`,b:`
<p>A line runs west from the Hall along a field wall to a farm under Hollin Clough. Beside the farm, in Edmund’s hand: [[crook|A.G. Crook Farm. She is there.]]</p>
<p>Along the line, pressed hard: [[wall|Keep the wall on your left hand. Never the bright grass.]]</p>
<p>Over the hollow called Blackmere, the mere itself, someone has shaded the paper dark until the pencil went through.</p>`},
 sampler:{t:'A sampler in red wool, “R.V. aged 9 years, 1831”',b:`
<p class="sc">WHEN LOST UPON THE MOOR<br>[[wall|KEEP THE WALL ON YOUR LEFT HAND]]<br>NEVER THE BRIGHT GRASS<br>LOOK FOR THE LIGHT<br>[[three|THREE FOR I AM HERE]]</p>
<p>Underneath, smaller, in a man’s hand, inked onto the linen: Two for come. One for goodnight. Papa.</p>`},
 unsent:{t:'An unfinished letter on the writing slope by Edmund Varley’s bed',b:`
<p>Blackmere, 8th October 1847.</p>
<p>My dear Ros,</p>
<p>I have begun this letter every night for eight years and finished it never. Pride is a poor scholar. It never learns.</p>
<p>Ann Garside tells me you are at Crook. An hour’s walk. I cannot walk across this room.</p>
<p>So I shall do the only thing I can. Tomorrow I shall have Hartley’s boy carry the lantern to the west window, and he shall cover it with his hand and uncover it, [[two|twice. Two for come.]] You will remember. You always remembered.</p>
<p>If you come, and I am</p>
<p class="pr">The letter stops there. The pen lies across it, dry.</p>`},
 will:{t:'Found in the locked drawer of Edmund Varley’s desk',b:`
<p>This is the last will of me, Edmund Varley of Blackmere, made the 2nd day of October 1847. I revoke all former wills.</p>
<p>I leave Blackmere Hall, its lands and all it contains, to my daughter [[alive|Rosamund Varley, who is living]], and who was never drowned, whatever the stone in Blackmere churchyard says.</p>
<p>To my sister Honora, the use of the house for her lifetime, two hundred pounds a year, and my apology, which she will not understand until she has read this.</p>
<p>Witnessed: Thos. Hartley, joiner. Ann Garside, widow.</p>`}
},

cover:`<svg viewBox="0 0 300 150" aria-hidden="true"><rect width="300" height="150" fill="#1b1d26"/><circle cx="236" cy="34" r="30" fill="url(#moonGlow)"/><path d="M0 96 C60 82 120 92 180 84 S260 76 300 86 V150H0Z" fill="#2c2a33"/><path d="M0 118 C80 104 160 122 300 108 V150H0Z" fill="#17151a"/><rect x="40" y="82" width="90" height="34" fill="#0e0c0d"/><polygon points="34,84 58,66 112,66 136,84" fill="#141113"/><circle cx="50" cy="96" r="24" fill="url(#glow)"/><rect x="46" y="90" width="8" height="12" fill="#ffd98a"/><circle cx="244" cy="90" r="9" fill="url(#glow)"/><circle cx="244" cy="90" r="1.6" fill="#fff1c6"/></svg>`,

svg:`<svg viewBox="0 0 800 400" class="bm">
<style>.bm{--far:#2d2b35;--mid:#211f26;--near:#151317;--house:#0e0c0d;--roof:#141113;--pane:#0f1016}.bm[data-dawn="1"]{--far:#7d7480;--mid:#5c5560;--near:#3e3840;--house:#2a2428;--roof:#332c31;--pane:#c9bcae}</style>
<g data-if="k=ext">
 <rect width="800" height="400" fill="url(#skyN)"/>
 <rect data-if="dawn" width="800" height="400" fill="url(#skyD)"/>
 <g data-if="!dawn"><circle cx="618" cy="78" r="56" fill="url(#moonGlow)"/><circle cx="618" cy="78" r="17" fill="#cfcbc2" opacity=".55"/></g>
 <path d="M-20 70 C60 40 150 60 210 52 S330 30 400 58 S520 42 560 66 L560 90 L-20 96Z" fill="#232530" opacity=".85"/>
 <path d="M480 120 C540 96 620 104 680 96 S780 104 820 112 L820 140 L480 142Z" fill="#262733" opacity=".8"/>
 <path d="M0 246 C110 222 220 238 330 226 S560 204 800 230 V400 H0Z" fill="var(--far)"/>
 <g data-if="ans !dawn"><circle cx="566" cy="218" r="22" fill="url(#glow)" class="dot"/><circle cx="566" cy="218" r="2.6" fill="#fff1c6" class="dot"/></g>
 <path d="M0 282 C150 260 300 278 430 268 S650 252 800 272 V400H0Z" fill="var(--mid)"/>
 <ellipse cx="540" cy="298" rx="128" ry="14" fill="#55613f" opacity=".55"/>
 <ellipse cx="540" cy="298" rx="88" ry="8" fill="#8794a0" opacity=".38"/>
 <path d="M292 300 L360 296 L430 300 L500 292 L560 284 L640 280 L720 276 L800 274" fill="none" stroke="#3b342e" stroke-width="5" stroke-dasharray="7 2"/>
 <path d="M292 297 L360 293 L430 297 L500 289 L560 281 L640 277 L720 273 L800 271" fill="none" stroke="#5b5048" stroke-width="1"/>
 <rect x="96" y="228" width="200" height="80" fill="var(--house)"/>
 <rect x="96" y="228" width="200" height="4" fill="#2c2729"/>
 <polygon points="88,231 136,194 256,194 304,231" fill="var(--roof)"/>
 <polyline points="88,231 136,194 256,194" fill="none" stroke="#3b3640" stroke-width="2"/>
 <rect x="146" y="176" width="14" height="22" fill="var(--roof)"/><rect x="236" y="176" width="14" height="22" fill="var(--roof)"/>
 <rect x="276" y="250" width="14" height="20" fill="var(--pane)"/><rect x="232" y="250" width="14" height="20" fill="var(--pane)"/>
 <rect x="188" y="250" width="14" height="20" fill="var(--pane)"/><rect x="152" y="276" width="14" height="20" fill="var(--pane)"/>
 <rect x="190" y="282" width="18" height="26" fill="#1c1719"/>
 <rect x="112" y="246" width="16" height="24" fill="var(--pane)"/>
 <g data-if="lit"><circle cx="120" cy="258" r="60" fill="url(#glow)"/><rect x="112" y="246" width="16" height="24" fill="#ffd98a"/><line x1="120" y1="246" x2="120" y2="270" stroke="#7a5a2a" stroke-width="1.5"/></g>
 <g data-if="grave"><rect x="320" y="296" width="12" height="20" rx="5" fill="#3a3740"/><rect x="340" y="292" width="14" height="24" rx="6" fill="#4a4652"/><path d="M370 316 C366 290 380 270 384 250 C390 272 402 292 396 316Z" fill="#0d1110"/></g>
 <path d="M0 330 C200 308 380 340 560 320 S760 316 800 322 V400H0Z" fill="var(--near)"/>
 <path d="M40 340 l6 -12 M48 342 l-2 -14 M56 340 l-7 -10 M160 328 l5 -12 M168 330 l-3 -13 M330 334 l6 -11 M338 336 l-2 -13 M612 322 l5 -12 M620 324 l-3 -13 M700 326 l7 -11 M708 327 l-2 -12" stroke="#2c2530" stroke-width="2" fill="none"/>
 <g data-if="trap"><circle cx="560" cy="330" r="34" fill="url(#glow)"/><path d="M500 352 L600 352 L592 324 L512 324Z" fill="#0b0a0b"/><circle cx="520" cy="356" r="16" fill="none" stroke="#0b0a0b" stroke-width="4"/><circle cx="584" cy="356" r="16" fill="none" stroke="#0b0a0b" stroke-width="4"/><path d="M530 324 C530 304 548 300 552 318Z M560 324 C560 302 580 300 584 320Z" fill="#0b0a0b"/><path d="M600 340 L660 330 L700 334 C706 320 720 316 726 324 L730 352 L712 352 L708 340 L664 344 L664 354 L650 354 L648 344Z" fill="#0b0a0b"/><rect x="596" y="322" width="6" height="8" fill="#ffd98a"/></g>
 <g data-if="walk"><circle cx="438" cy="312" r="26" fill="url(#glow)"/><path d="M418 334 C420 312 424 300 428 294 C431 290 437 290 440 294 C444 300 446 316 448 334Z" fill="#0b0a0b"/><circle cx="434" cy="286" r="6" fill="#0b0a0b"/><line x1="445" y1="308" x2="451" y2="314" stroke="#0b0a0b" stroke-width="2"/><rect x="448" y="313" width="7" height="9" rx="1" fill="#ffd98a"/></g>
 <g data-if="two"><circle cx="470" cy="316" r="28" fill="url(#glow)"/><rect x="467" y="311" width="7" height="9" rx="1" fill="#ffd98a"/><circle cx="430" cy="320" r="22" fill="url(#glow)"/><rect x="427" y="316" width="6" height="8" rx="1" fill="#ffe7b0"/></g>
 <g data-if="!dawn" data-rain="0 0 840 420 70"></g>
</g>
<g data-if="k=int">
 <rect width="800" height="400" fill="#2b221e"/>
 <rect y="300" width="800" height="100" fill="#1b1512"/>
 <rect y="296" width="800" height="6" fill="#3d322b"/>
 <rect x="560" y="58" width="164" height="206" fill="#120e0d"/>
 <rect x="570" y="68" width="144" height="186" fill="url(#skyN)"/>
 <rect data-if="dawn" x="570" y="68" width="144" height="186" fill="url(#skyD)"/>
 <path d="M570 206 C610 196 650 202 714 192 V254 H570Z" fill="var(--far)"/>
 <g data-if="ans !dawn"><circle cx="668" cy="200" r="16" fill="url(#glow)" class="dot"/><circle cx="668" cy="200" r="2.2" fill="#fff1c6" class="dot"/></g>
 <g data-if="!dawn" data-rain="570 60 150 190 18"></g>
 <rect x="639" y="68" width="6" height="186" fill="#120e0d"/><rect x="570" y="158" width="144" height="5" fill="#120e0d"/>
 <rect x="552" y="262" width="180" height="10" fill="#4a3b31"/><rect x="552" y="262" width="180" height="2" fill="#6b5847"/>

 <g data-if="room=library">
  <rect x="28" y="30" width="480" height="270" fill="#1d1512"/>
  <g class="books"></g>
  <rect x="250" y="276" width="230" height="16" fill="#4d3627"/><rect x="250" y="276" width="230" height="3" fill="#7a5a40"/>
  <rect x="262" y="292" width="20" height="80" fill="#3a2a1f"/><rect x="448" y="292" width="20" height="80" fill="#3a2a1f"/>
  <rect x="296" y="292" width="140" height="34" fill="#3f2d21"/><circle cx="366" cy="309" r="3" fill="#c9a25d"/>
  <rect x="300" y="262" width="60" height="14" fill="#e6ddcc" transform="rotate(-4 330 269)"/>
  <g data-if="!dark"><rect x="404" y="244" width="8" height="32" fill="#efe6d3"/><path class="flame" d="M408 232 C404 238 404 244 408 246 C412 244 412 238 408 232Z" fill="#ffe8a8"/><circle cx="408" cy="244" r="60" fill="url(#glow)"/></g>
 </g>
 <g data-if="room=bedroom">
  <rect x="40" y="40" width="480" height="258" fill="#251d1a"/>
  <path d="M60 140 L60 300 L380 300 L380 180 L340 180 L340 140Z" fill="#3a2c24"/><rect x="90" y="190" width="280" height="100" fill="#cfc6b4"/><path d="M90 190 h280" stroke="#a89e8c" stroke-width="2" stroke-dasharray="10 6"/>
  <rect x="60" y="100" width="20" height="200" fill="#4a382c"/><rect x="360" y="120" width="20" height="180" fill="#4a382c"/>
  <rect x="400" y="230" width="90" height="70" fill="#3a2a1f"/><rect x="404" y="214" width="82" height="16" fill="#4d3627" transform="rotate(-6 445 222)"/><rect x="412" y="206" width="50" height="10" fill="#e6ddcc" transform="rotate(-6 437 211)"/>
  <rect x="408" y="200" width="7" height="22" fill="#6b8a7a" opacity=".8"/><rect x="420" y="204" width="6" height="18" fill="#8a6b5a" opacity=".8"/>
 </g>
 <g data-if="room=kitchen">
  <rect x="60" y="120" width="300" height="178" fill="#1a1716"/>
  <rect x="80" y="160" width="250" height="138" fill="#141212"/><rect x="80" y="160" width="250" height="4" fill="#3c3735"/>
  <rect x="120" y="214" width="70" height="44" fill="#2a0f08"/><circle cx="155" cy="240" r="60" fill="url(#fire)"/><rect x="126" y="232" width="58" height="22" fill="#ff8a3d" opacity=".75"/>
  <path d="M232 150 C232 128 280 128 280 150Z" fill="#2e2a28"/><rect x="230" y="148" width="52" height="12" fill="#2e2a28"/><path d="M280 146 l18 -8" stroke="#2e2a28" stroke-width="5"/>
  <path d="M410 360 C406 300 420 262 446 248 C470 236 498 250 506 290 L512 360Z" fill="#0e0c0b"/>
  <circle cx="460" cy="232" r="22" fill="#0e0c0b"/><path d="M436 228 C440 206 482 204 486 228Z" fill="#d8d0c2"/>
  <path d="M470 300 L520 282" stroke="#bfb5a6" stroke-width="2"/>
  <rect x="380" y="352" width="160" height="10" fill="#2a201a"/>
 </g>
 <g data-if="room=room">
  <rect x="40" y="40" width="470" height="258" fill="#2f2621"/>
  <rect x="112" y="84" width="140" height="110" fill="#5a4636"/><rect x="120" y="92" width="124" height="94" fill="#e3dccd"/>
  <path d="M134 108 h40 M182 108 h44 M140 124 h86 M134 140 h56 M198 140 h28 M146 156 h72 M160 172 h46" stroke="#a3302b" stroke-width="2.4"/>
  <rect x="60" y="250" width="290" height="62" fill="#c9c0b0"/><rect x="60" y="250" width="290" height="8" fill="#e2d9c8"/>
  <rect x="48" y="210" width="18" height="110" fill="#3b2c22"/><rect x="344" y="236" width="14" height="84" fill="#3b2c22"/>
  <rect x="72" y="234" width="76" height="22" rx="8" fill="#e8e0d0"/>
  <rect x="392" y="196" width="80" height="102" fill="#3a2c22"/><rect x="392" y="196" width="80" height="3" fill="#5e4a3a"/>
  <rect x="412" y="180" width="40" height="16" rx="3" fill="#6b5442"/><rect x="420" y="170" width="24" height="10" fill="#1a1412"/>
 </g>
 <g data-if="room=sitting">
  <rect x="60" y="130" width="240" height="170" fill="#3d3029"/><rect x="50" y="122" width="260" height="14" fill="#55443a"/>
  <rect x="100" y="176" width="160" height="122" fill="#120d0b"/><circle cx="180" cy="290" r="70" fill="url(#fire)" opacity=".6"/><rect x="120" y="282" width="120" height="12" fill="#a8401c" opacity=".7"/>
  <path d="M340 380 L338 240 C338 200 350 186 378 186 L440 186 C468 186 480 200 480 240 L478 380Z" fill="#1a1013"/>
  <path d="M326 300 C326 280 340 274 352 280 L352 380 L326 380Z M466 280 C478 274 492 280 492 300 L492 380 L466 380Z" fill="#241519"/>
  <circle cx="410" cy="232" r="20" fill="#0c0a0a"/><path d="M376 330 C378 280 390 258 410 254 C430 258 442 280 444 330Z" fill="#0c0a0a"/>
  <rect x="392" y="300" width="36" height="22" fill="#2a2320"/>
 </g>
 <g data-if="room=farm">
  <rect width="550" height="298" fill="#4a4038"/>
  <path d="M0 40 L550 30 M0 120 L550 128 M0 210 L550 204" stroke="#3c332d" stroke-width="3"/>
  <rect x="40" y="150" width="190" height="148" fill="#2b2420"/><circle cx="135" cy="270" r="80" fill="url(#fire)"/><rect x="70" y="250" width="130" height="30" fill="#e0782f" opacity=".7"/>
  <path d="M330 380 C326 320 336 286 362 272 C388 262 410 280 414 320 L418 380Z" fill="#0f0c0b"/>
  <circle cx="374" cy="252" r="17" fill="#0f0c0b"/><path d="M357 248 C356 232 392 230 392 250Z" fill="#0f0c0b"/>
  <rect x="420" y="300" width="18" height="24" fill="#8b8c8c"/><rect x="424" y="306" width="10" height="12" fill="#2a2a2a"/>
 </g>
 <rect data-if="dark" width="800" height="400" fill="#050404" opacity=".82"/>
 <g data-if="lit">
  <circle cx="604" cy="236" r="90" fill="url(#glow)"/>
  <rect x="592" y="218" width="24" height="44" rx="2" fill="#ffe3a0"/>
  <rect x="589" y="212" width="30" height="7" rx="2" fill="url(#brass)"/>
  <rect x="589" y="258" width="30" height="5" fill="url(#brass)"/>
  <path d="M598 212 Q604 196 610 212" fill="none" stroke="url(#brass)" stroke-width="2.5"/>
  <path class="flame" d="M604 228 C599 238 600 248 604 250 C608 248 609 238 604 228Z" fill="#fff4d0"/>
 </g>
</g>
</svg>`,

decorate(svg){
 const bk=svg.querySelector('.books');if(!bk)return;
 const cols=['#5b2a26','#3d4a33','#5a4330','#3a3f4a','#6b5a3a','#442a2e','#2f3a3a'];let h='';
 for(let r=0;r<4;r++){let x=40;const y=44+r*62;h+=`<rect x="36" y="${y+52}" width="464" height="6" fill="#3a2a1f"/>`;
  while(x<490){const w=8+Math.random()*12|0,ht=38+Math.random()*14|0,c=cols[Math.random()*cols.length|0];if(x+w>494)break;
   h+=`<rect x="${x}" y="${y+52-ht}" width="${w}" height="${ht}" fill="${c}"/><rect x="${x}" y="${y+52-ht}" width="2" height="${ht}" fill="#fff" opacity=".08"/><rect x="${x+1}" y="${y+58-ht}" width="${w-2}" height="2" fill="#c9a25d" opacity=".35"/>`;x+=w+1}}
 bk.innerHTML=h;
},
sceneFix(d){
 if(d.k==='int'&&has('answer')&&!d.dawn)d.ans=1;
 if(d.k==='int'&&d.room!=='library')d.lit=0;
},

P:{
trap:{sc:{k:'ext',lit:1,trap:1},w:'The road from Skelderby',t:()=>S.first?`
The trap jolts up out of the valley and onto the moor, and the world goes wide and brown and empty. The driver, a broad young man called Joss Hartley, has not said a word in four miles.

Now, as the first rain comes slanting at you, he points with his whip.

‘Blackmere,’ he says.

Far off, low in the heather, a house. One window lit.`:`The trap rocks on. Joss Hartley watches the road between the horse’s ears. The house comes slowly nearer.`,
ch:()=>[
 {t:'Ask him about the family at the Hall',to:'trapFamily',if:()=>!V('@trapFamily')},
 {t:'Ask him about the moor',to:'trapMoor',if:()=>!V('@trapMoor')},
 {t:'Ask why only one window is lit',to:'trapLight',if:()=>!V('@trapLight')},
 {t:'Sit quietly for the rest of the way',to:'arrive'}]},

trapFamily:{sc:{k:'ext',lit:1,trap:1},w:'The road from Skelderby',t:()=>`
‘Varleys,’ says Joss. ‘Old Mr. Varley died a month back. There’s his sister left, Miss Honora, and Mrs. Pell that keeps house.’

He is quiet for a long stretch of road.

‘There was a daughter. Miss Rosamund. Went in the mere eight year since, in a storm like this one’s fixing to be. My father made her coffin.’ He spits over the wheel. ‘He never would talk about it after. Not even in drink.’

Another stretch of road.

‘Funny thing. Old man sent for me the day before he died. Said he’d a job for me in the morning. Never said what. By the morning he was gone.’`,
ch:()=>[{t:'Let him drive',to:'trap'}]},

trapMoor:{sc:{k:'ext',lit:1,trap:1},w:'The road from Skelderby',t:()=>`
‘Keep to the road and the walls,’ says Joss. ‘Out there, where the grass grows bright and soft and green, that’s the mere’s lawn. Looks like a bowling green. It’s ten foot of black water with a skin on.’

He flicks the reins.

‘Folk walk on it once.’`,
ch:()=>[{t:'Let him drive',to:'trap'}]},

trapLight:{sc:{k:'ext',lit:1,trap:1},w:'The road from Skelderby',t:()=>`
‘That’s the lantern,’ says Joss. ‘Miss Honora lights it. Every night since the old man died, and never once in the eight year before.’

He glances at you sideways.

‘Folk say something answers it, some nights. Out Hollin Clough way.’ He shrugs his big shoulders. ‘Folk say a lot.’`,
ch:()=>[{t:'Let him drive',to:'trap'}]},

arrive:{sc:{k:'ext',lit:1},w:'The gate of Blackmere Hall, at dusk',t:()=>`
The trap sets you down at the gate as the light goes. Rain has been walking toward you across the moor all afternoon, and now it arrives, sideways, smelling of peat.

Blackmere Hall sits low in the heather with its back to the wind, like something that has been struck before and expects to be struck again. Every window is dark but one. High on the west side, a lantern burns behind the glass, steady as a held breath.

You came to value a dead man’s books. That is all.`,
ch:()=>[
 {t:'Look at the little graveyard inside the gate',to:'grave',if:()=>!hd('stone')},
 {t:'Lift the knocker',to:'honora1'}]},

grave:{sc:{k:'ext',lit:1,grave:1},w:'The graveyard inside the gate',doc:'stone',t:()=>`
A low wall, three yews bent double by the wind, and a handful of stones. Two are newer than the rest. One is so new the letters are still sharp.

You remember, reading them, what day it is. The twelfth of November. Eight years to the night.`,
ch:()=>[{t:'Go up to the door',to:'honora1'}]},

honora1:{sc:{k:'int',room:'library',lit:1},w:'The library',t:()=>`
Miss Honora Varley opens the door herself. She is past sixty, in mourning silk gone brown at the seams, and she looks at your satchel of pencils and ledgers as though it carried an infection.

‘Mr. Rawe’s clerk. You’re late.’ She leads you up a stair that smells of wax and damp. ‘My brother’s library. Mr. Cawthorne buys the house and everything in it at noon tomorrow, and he wants a figure for the books. You will have one for him by morning.’

At the library door she stops. Across the long room, in the west window, the lantern burns.

‘You will not touch that,’ she says. ‘It is not yours to touch.’

Then she is gone, and you have a single candle, a hand’s width of wax, and the rain.`,
ch:()=>[{t:'Light your candle and look about you',to:'library'}]},

library:{sc:{k:'int',room:'library',lit:1},w:'The library',t:()=>{
 let a=S.first?`The library is long and cold and lined to the ceiling. Your candle makes a small room of light inside the large dark one. Beyond it: the shelves, a desk with a locked drawer, the west window with the lantern in it, the door to the stair.

Somewhere below, a kettle. Somewhere above, a door that someone keeps shut, and another where a man died a month ago.

Your candle will not last the night. Choose what to spend it on.`
 :`You come back to the library. The lantern burns in the west window and the rain goes on against the glass. ${S.docs.length>=3?'The house has begun to feel like a sentence with a word missing.':'The books wait, patient as stones.'}`;
 if(S.c<=2&&S.c>0)a+=`\n\nThe candle is a stub now. Its flame leans and gutters whenever the house breathes.`;
 if(S.c<=0)a+=`\n\nThe candle is out. You have only the lantern in the window to see by, and you promised not to touch it.`;
 return a},
ch:()=>[
 {t:'Search the shelves',to:'shelves',if:()=>!(hd('margins')&&hd('letter')&&hd('map'))},
 {t:'Try the locked desk',to:'desk',c:1,if:()=>!hd('will')},
 {t:'Stand at the west window and watch',to:'window',c:1,if:()=>!V('window')},
 {t:'Go back to the west window. You know the old signals now.',to:'window2',c:1,if:()=>V('window')&&(has('two')||has('three'))},
 {t:'Go down to the kitchen, where the kettle is',to:'kitchen',c:1,if:()=>!V('kitchen')},
 {t:'Go back down to Mrs. Pell. You know what she will not say.',to:'pellAgain',c:1,if:()=>V('kitchen')&&has('alive')&&!F('confessed')},
 {t:'Climb to the shut door at the head of the stair',to:'room',c:2,if:()=>!V('room')},
 {t:'Look into the room where Edmund Varley died',to:'bedroom',c:2,if:()=>!V('bedroom')},
 {t:'Knock at Miss Varley’s sitting room',to:'honora2',c:1},
 {t:'Go out onto the moor, toward the light that answers',to:'moorOut',if:()=>has('answer')||has('crook')},
 {t:'Finish the catalogue and wait for morning',to:'endCat'}]},

shelves:{sc:{k:'int',room:'library',lit:1},w:'The shelves',t:()=>`
Most of the books are what any squire’s library holds: sermons, sporting calendars, agricultural reports bound in calf and never opened. Three are different. They are worn and out of order, as if someone took them down every night and put them back in a hurry.`,
ch:()=>[
 {t:'Bewick’s History of British Birds, two volumes, much handled',to:'bewick',c:1,if:()=>!hd('margins')},
 {t:'A volume of sermons, far too heavy for its size',to:'sermons',c:1,if:()=>!hd('letter')},
 {t:'A Gazetteer of the West Riding, swollen with damp',to:'gazetteer',c:1,if:()=>!hd('map')},
 {t:'Leave the shelves',to:'library'}]},

bewick:{sc:{k:'int',room:'library',lit:1},w:'Bewick’s Birds',doc:'margins',t:()=>`
Two volumes of Bewick, the engravings small and exact: a wren on a twig, a heron in the reeds. The margins are full. The hand is a man’s, steady in the early pages and ragged at the end, with dates beside the birds, years of them, as though he could say these things nowhere else.`,
ch:()=>[{t:'Put Bewick back on the shelf',to:'shelves'}]},

sermons:{sc:{k:'int',room:'library',lit:1},w:'Sermons on Several Occasions, volume the third',doc:'letter',t:()=>`
When you open it, there are no sermons. The pages have been cut away inside to make a box, and in the box are letters. Eleven of them, tied with black thread. Every seal is broken. Every page is soft from being folded and unfolded and folded again.

The newest lies on top.`,
ch:()=>[{t:'Close the box of letters',to:'shelves'}]},

gazetteer:{sc:{k:'int',room:'library',lit:1},w:'A Gazetteer of the West Riding',doc:'map',t:()=>`
The Gazetteer is dull and damp, but a folded map of the parish has been tucked inside the back board and worked over in pencil, again and again, by someone who did not trust himself to remember the way.`,
ch:()=>[{t:'Fold the map back into the Gazetteer',to:'shelves'}]},

desk:{sc:{k:'int',room:'library',lit:1},w:'The desk',t:()=>`
The desk is oak, ink-stained, and its drawer has a good Sheffield lock. Through the gap at the top you can see folded paper and a ribbon of red wax.${V('deskFail')?'\n\nThe scratch from your paper knife is still bright on the brass.':''}`,
ch:()=>[
 {t:'Turn to the curlew in Bewick',to:'deskOpen',if:()=>has('curlew')},
 {t:'Prise the drawer with the paper knife',to:'deskFail',if:()=>!V('deskFail')},
 {t:'Leave the desk',to:'library'}]},

deskFail:{sc:{k:'int',room:'library',lit:1},w:'The desk',on:()=>{S.v.deskFail=1},t:()=>`
The knife bends. The lock does not. Somewhere below, a door closes, and you stand very still until the house is quiet again.`,
ch:()=>[{t:'Leave the desk',to:'library'}]},

deskOpen:{sc:{k:'int',room:'library',lit:1},w:'The desk',doc:'will',t:()=>`
The key is where he said it would be, pressed flat on the engraving of the curlew, the long bill curving down like a question.

The drawer opens without a sound. Under the ribbon of wax lies a single folded document, witnessed and sealed, dated a week before Edmund Varley died.`,
ch:()=>[{t:'Close the drawer',to:'library'}]},

window:{sc:{k:'int',room:'library',lit:1,ans:1},w:'The west window',note:['answer'],on:()=>{S.v.window=1},t:()=>`
The lantern is old brass, its glass smoked on one side. The oil is fresh. Someone fills it every day.

Beyond the glass there is nothing: rain, and the moor, and the dark.

Then, far out and low down, a light. It shows, and hides, and shows, and hides, and shows. Three times. Then nothing.${has('three')?'\n\nThree for I am here.':''}

You wait a long while. It does not come again.`,
ch:()=>[
 {t:'Cover the lantern with your hand, and uncover it, twice',to:'signal',if:()=>has('two')||has('three')},
 {t:'Turn from the window',to:'library'}]},

window2:{sc:{k:'int',room:'library',lit:1,ans:1},w:'The west window',t:()=>`
You go back to the window. The lantern burns, steady and patient, the way it has burned for thirty-one nights. Out on the moor, the dark.

You know now what the old signals meant. Three for I am here. Two for come. One for goodnight.

Miss Varley told you not to touch it.`,
ch:()=>[
 {t:'Cover the lantern with your hand, and uncover it, twice',to:'signal'},
 {t:'Leave it alone',to:'library'}]},

signal:{sc:{k:'int',room:'library',lit:1,ans:1},w:'The west window',t:()=>`
The brass is warm. You lay your hand over the glass, and the library goes dark around you, and you take it away again.

Once.

Hand over the glass. Dark. Away.

Twice.

For a long moment nothing happens at all, and you feel foolish, a clerk playing at signals with a dead man’s lamp.

Then, far out on the moor: show, hide, show, hide, show. And then something new. The little light does not go out. It begins, slowly, to move.`,
ch:()=>[{t:'Wait at the window',to:'endKnock'}]},

kitchen:{sc:{k:'int',room:'kitchen'},w:'The kitchen',t:()=>S.first?`
The kitchen is the only warm room in the house. Mrs. Pell, the housekeeper, sits by the range darning a stocking she does not seem to be looking at. She is very old and very small, and she watches you the way the moor watches the house.

‘You’ll be wanting more light,’ she says before you can ask, and puts a candle-end in your hand. ‘Don’t tell her I gave you it.’`
:`Mrs. Pell’s needle goes in and out. The range ticks as it cools.`,
on:()=>{if(!V('kitchen')){S.v.kitchen=1;S.c+=3;toast('Mrs. Pell gives you a candle-end: three more inches of light.')}},
ch:()=>[
 {t:'Ask her about the lantern',to:'pellLantern',if:()=>!V('@pellLantern')},
 {t:'Ask her about the family',to:'pellRos',if:()=>!V('@pellRos')},
 {t:'Ask her about Mr. Cawthorne',to:'pellCaw',if:()=>!V('@pellCaw')},
 {t:'Ask her about the locked desk',to:'pellDesk',if:()=>!V('@pellDesk')&&!hd('will')},
 {t:'Tell her you know Rosamund did not drown',to:'pellConfess',if:()=>has('alive')&&!F('confessed')},
 {t:'Go back up to the library',to:'library'}]},

pellAgain:{sc:{k:'int',room:'kitchen'},w:'The kitchen',t:()=>`
Mrs. Pell has not moved. She looks up when you come in, and sees something in your face, and lays the stocking down.`,
ch:()=>[{t:'Tell her you know Rosamund did not drown',to:'pellConfess'},{t:'Lose your nerve and go back up',to:'library'}]},

pellLantern:{sc:{k:'int',room:'kitchen'},w:'The kitchen',t:()=>`
‘Miss Honora’s lit that since the master died. Thirty-one nights. He’d not have it lit while he lived. Said there’d be no lights for the dead in his house.’ She bites off the thread.

‘Is it for the dead, then?’ you ask.

Mrs. Pell does not answer.`,
ch:()=>[{t:'Let it be',to:'kitchen'}]},

pellRos:{sc:{k:'int',room:'kitchen'},w:'The kitchen',t:()=>`
‘There was the master, and Miss Honora, and Miss Rosamund, his girl. Miss Rosamund drowned in the mere,’ says Mrs. Pell, ‘eight year since, in the November storms.’

She says it quickly and smoothly, like a thing said many times. She does not look up from the stocking. Her needle has stopped.`,
ch:()=>[{t:'Let it be',to:'kitchen'}]},

pellCaw:{sc:{k:'int',room:'kitchen'},w:'The kitchen',t:()=>`
‘Him.’ Mrs. Pell’s needle stabs. ‘Owns half of Skelderby and wants the other half. He came courting Miss Rosamund when she was seventeen and he was older than the master’s brandy. The master was all for it. Miss Rosamund was not.’

She bites the thread.

‘Now he’s buying the house instead. Some men will have something of yours, one way or another.’`,
ch:()=>[{t:'Let it be',to:'kitchen'}]},

pellDesk:{sc:{k:'int',room:'kitchen'},w:'The kitchen',t:()=>`
‘The master kept his keys among his birds,’ she says. ‘He liked birds better than people. Most do, as get old enough.’`,
ch:()=>[{t:'Thank her',to:'kitchen'}]},

pellConfess:{sc:{k:'int',room:'kitchen'},w:'The kitchen',note:['crook'],on:()=>{S.f.confessed=1},t:()=>`
You tell her what you have read. Mrs. Pell listens without moving. When you have finished she sits a long time, holding the stocking in both hands.

‘I drove her to the Skelderby coach,’ she says. ‘Eight year ago tonight, in the storm. She was to be married to Ralph Cawthorne on the Thursday. The master told the county she’d gone in the mere, and by the time I knew what he’d done there was a coffin in the churchyard and I’d have hanged for my part.’

She looks at you at last.

‘She’s at my sister’s. Ann Garside, at Crook Farm, under Hollin Clough. She came when she heard he was dying. She’s watched that lantern every night since, and every night she answers it, and every night nobody comes.’`,
ch:()=>[{t:'Go back up to the library',to:'library'}]},

room:{sc:{k:'int',room:'room'},w:'The shut room',doc:'sampler',on:()=>{S.v.room=1},t:()=>`
The door at the head of the stair is not locked. It is only shut, the way a mouth is shut.

A girl’s room, kept as it was: a narrow bed, a shelf of schoolbooks, a hairbrush with dark hair still in it. Everything dusted. Someone comes here.

Over the bed hangs a sampler, worked in red wool by a child who was not good at it and did it anyway.`,
ch:()=>[{t:'Close the door gently behind you',to:'library'}]},

bedroom:{sc:{k:'int',room:'bedroom'},w:'Edmund Varley’s bedroom',doc:'unsent',on:()=>{S.v.bedroom=1},t:()=>`
The bed has been stripped to the ticking. Everything else is as he left it: medicine bottles in a row, a pair of spectacles folded on the Bible, a dressing gown on its hook that still holds the shape of a man’s shoulders.

On the writing slope beside the bed lies a sheet of paper, and a pen laid across it as though he meant to come back in a moment and finish.`,
ch:()=>[{t:'Leave the room as you found it',to:'library'}]},

honora2:{sc:{k:'int',room:'sitting'},w:'Miss Varley’s sitting room',t:()=>S.first?`
Miss Varley’s sitting room is lit by a fire nobody has fed for an hour. She sits beside it, upright, awake, with a Bible in her lap that she is not reading.

‘Well?’ she says. ‘Have you a figure?’`:`Miss Varley has not moved from beside the fire. ‘Well?’`,
ch:()=>[
 {t:'Ask her about the lantern',to:'honoraLantern',if:()=>!V('honoraLantern')},
 {t:'Ask her about Mr. Cawthorne',to:'honoraCaw',if:()=>!V('@honoraCaw')},
 {t:'Show her Rosamund’s letter',to:'honoraLetter',if:()=>hd('letter')},
 {t:'Show her the letter you found by her brother’s bed',to:'honoraUnsent',if:()=>hd('unsent')},
 {t:'Give her the will from the desk',to:'endAsh',if:()=>hd('will')},
 {t:'Say goodnight and go',to:'library'}]},

honoraLantern:{sc:{k:'int',room:'sitting'},w:'Miss Varley’s sitting room',on:()=>{S.v.honoraLantern=1},t:()=>`
‘When she was a child she was lost on the moor in a fog,’ says Miss Varley. ‘Seven years old. My brother set that lantern in the window and she walked home to it, soaked to the waist, with her shoes in her hand.’

She looks at the fire.

‘When she went into the mere he would not have it lit. Not once, in eight years. The night we buried him I filled it myself.’ A pause. ‘It is foolish. I know it is foolish. One light, for a girl who cannot see it.’`,
ch:()=>[{t:'Say nothing',to:'honora2'}]},

honoraCaw:{sc:{k:'int',room:'sitting'},w:'Miss Varley’s sitting room',t:()=>`
‘Mr. Cawthorne has wanted Blackmere for twenty years,’ she says. ‘He wanted it when he wanted my niece. Now there is no niece, and no brother, and I am too old to keep a house that is all doors I cannot bear to open.’

She looks at you sharply.

‘You think me heartless, selling it to him.’

You say nothing.

‘I cannot spend another winter listening for her on the stairs.’`,
ch:()=>[{t:'Say nothing',to:'honora2'}]},

honoraLetter:{sc:{k:'int',room:'sitting',ans:1},w:'Miss Varley’s sitting room',t:()=>`
She reads it standing, by the dying fire. You watch her come to the date, 1846, and read it again, and again, as if the numbers might rearrange themselves into something she can bear.

‘He knew,’ she says. ‘Eight years. He let me lay flowers on an empty box.’

Then she does something you do not expect. She goes to the window that faces west and pulls back the curtain. Far out on the moor, low down, a small light shows, and hides, and shows, and hides, and shows.

‘Three,’ says Honora Varley. ‘She always did three.’`,
ch:()=>[{t:'Go with her',to:'endTwo'}]},

honoraUnsent:{sc:{k:'int',room:'sitting',ans:1},w:'Miss Varley’s sitting room',t:()=>`
‘My dear Ros,’ she reads aloud, and stops, and reads it again under her breath.

‘He was writing to her. Not to her grave. To her.’ Her hand is shaking now, the paper rattling like a leaf. ‘An hour’s walk. He knew where she was, and he let me fill that lantern every night for a ghost.’

She goes to the west window and pulls back the curtain. Far out on the moor, low down, a small light shows, and hides, and shows, and hides, and shows.

‘Three,’ says Honora Varley. ‘She always did three.’`,
ch:()=>[{t:'Go with her',to:'endTwo'}]},

moorOut:{sc:{k:'ext',lit:1,ans:1},w:'The door of Blackmere Hall',t:()=>`
You go down through the sleeping house and draw the bolt. The wind takes the door out of your hand.

Out there, somewhere, is the light that answers. Between you and it lie a mile of heather, a field wall, and Blackmere, the mere that gave the house its name.`,
ch:()=>[
 {t:'Go back up and take the lantern from the west window, though she forbade it',to:'moorLantern'},
 {t:'Go as you are, shielding your candle',to:'moorCandle'},
 {t:'Bolt the door and go back to the library',to:'library'}]},

moorLantern:{sc:{k:'ext',lit:0,walk:1,ans:1},w:'The moor',on:()=>{S.f.took=1},t:()=>`
The lantern is heavy and its light is good, a steady yellow circle the rain cannot get into. Behind you, the west window of Blackmere goes dark for the first time in thirty-one nights.

You walk. ${has('wall')?'You keep the wall on your left hand, as you were told, and the bright grass stays on your right, flat and green and lying.':'The lantern shows you a field wall and you follow it, because it is the only straight thing in the world, and you never learn how close the bright grass came.'}

After an hour a farm comes up out of the dark, with one window lit.`,
ch:()=>[{t:'Knock at the farm door',to:'farm'}]},

moorCandle:{sc:{k:'ext',lit:1},w:'The moor',t:()=>`
The wind finds your candle before you are past the gate. One breath, and the world is gone.

${has('wall')?'But you know what to do. You put out your left hand and find the wet stones of the wall, and you walk with your fingers on them the whole long mile, past the soft hiss of the mere on your right, until a farm window shows ahead, lit.':'You walk on, because turning back would mean finding the gate again in the dark. The heather drags at you. The ground begins, very gently, to go soft.'}`,
ch:()=>has('wall')?[{t:'Knock at the farm door',to:'farm'}]:[{t:'Keep walking',to:'lost'}]},

lost:{sc:{k:'ext',lit:1},w:'Somewhere on the moor',t:()=>`
The dark is complete. The rain is the only thing that tells you which way is down. Ahead, the ground goes flat and smooth and pale: a sweet green lawn of grass in the middle of the moor, almost glowing.

Behind you, the lantern in the west window is too far off to matter. Ahead there is nothing at all.`,
ch:()=>[
 {t:'Walk out onto the bright, flat grass. At least it is level.',to:'endMere'},
 {t:'Stand still in the heather and wait for the other light',to:'lostWait'}]},

lostWait:{sc:{k:'ext',lit:1,ans:1},w:'Somewhere on the moor',t:()=>`
You stand in the heather with the rain running down your collar, and you wait. A long time. Long enough to be sure you were a fool to come.

Then, ahead and to the right, a light. It shows, and hides, and shows, and hides, and shows.

You walk toward it with your arms out. Twice the ground sucks at your boots, and twice you pull free. When you reach the farm, its door is already open.`,
ch:()=>[{t:'Go in',to:'farm'}]},

farm:{sc:{k:'int',room:'farm'},w:'Crook Farm, under Hollin Clough',t:()=>S.first?`
Crook Farm is one long room with a fire at the end of it. A widow with a lamp, Ann Garside she must be, lets you in without a word, as if strangers come out of the storm every night.

By the window sits a young woman of five-and-twenty, dark hair cut short like a schoolmistress’s, ink on her second finger. She has a tin lantern in her lap with a shutter on it, and she has been watching the moor.

${F('took')?'‘The light went out,’ she says, without turning. ‘Half an hour since. So it wasn’t for me after all.’ Then she sees what you are carrying, and goes white.':'‘Still burning,’ she says, without turning. ‘Every night since he died. I don’t know who lights it. I don’t know who it’s for.’'}

‘You’ve come from the Hall,’ says Rosamund Varley. ‘Why?’`:`Rosamund Varley waits by the window, the tin lantern in her lap, the fire ticking behind her.`,
ch:()=>[
 {t:'Ask her why she ran away',to:'farmWhy',if:()=>!V('@farmWhy')},
 {t:'Ask her why she never came home before',to:'farmBefore',if:()=>!V('@farmBefore')},
 {t:'Tell her what her father wrote beside the birds',to:'endHome',if:()=>hd('margins')},
 {t:'Give her the letter her father never finished',to:'endHome2',if:()=>hd('unsent')},
 {t:'Give her the will from the desk',to:'endLaw',if:()=>hd('will')},
 {t:'Tell her the lantern is lit for her',to:'endXmas'}]},

farmWhy:{sc:{k:'int',room:'farm'},w:'Crook Farm',t:()=>`
‘Because my father had promised me to Ralph Cawthorne,’ she says, ‘who owns three mills in Skelderby and has never read a book he didn’t keep accounts in. I was seventeen. He was forty-four. My father thought it a fine match, and I thought I would rather drown.’

A small, dry smile.

‘So I let them think I had. Mrs. Pell drove me to the coach. I have never been so frightened in my life. I have never been so happy, either.’

You tell her that Mr. Cawthorne is buying Blackmere at noon.

She closes her eyes. ‘Of course he is.’`,
ch:()=>[{t:'Wait',to:'farm'}]},

farmBefore:{sc:{k:'int',room:'farm'},w:'Crook Farm',t:()=>`
‘I wrote,’ she says. ‘Eleven times. Nothing came back. Not one word.’

She turns the tin lantern over in her hands.

‘When Ann wrote that he was ill, I came as far as this farm, and then I couldn’t walk the last mile. What if he sent me away? What if he looked at me the way he looked at me the night I told him no?’

She watches the moor.

‘Then he died, and it was too late. And the very next night, somebody lit the lantern.’`,
ch:()=>[{t:'Wait',to:'farm'}]},

/* endings */
endHome:{end:'home',sc:{k:'ext',dawn:1,lit:0},w:'Dawn',t:()=>`
You tell her about the lapwing and the fieldfare, the wren and the barn owl. About a man who carried a lantern to a window and could not set it down. She does not cry. She asks you to tell the barn owl again, and you do.

At first light you walk back across the moor together, the wall on your left hand. Blackmere comes up out of the heather, grey and ordinary in the morning.

Miss Honora Varley is standing at the open door. She has not slept. She looks at her niece for a long time, the way you look at a word you thought you had forgotten.

‘You’re soaked to the waist,’ she says at last. ‘You always were.’

Mr. Cawthorne’s carriage arrives at noon. Nobody lets him in.`},

endHome2:{end:'home',sc:{k:'ext',dawn:1,lit:0},w:'Dawn',t:()=>`
She reads it by the fire. When she comes to the words two for come, she makes a small sound and puts her hand over her mouth, and Ann Garside looks away to give her privacy.

‘He was going to send Joss Hartley with the lantern,’ she says. ‘The very next morning. And he died in the night.’ She folds the letter along its single fold. ‘He was going to say come.’

At first light you walk back across the moor together, the wall on your left hand. Blackmere comes up out of the heather, grey and ordinary in the morning.

Miss Honora Varley is standing at the open door. She has not slept. She looks at her niece for a long time, the way you look at a word you thought you had forgotten.

‘You’re soaked to the waist,’ she says at last. ‘You always were.’

Mr. Cawthorne’s carriage arrives at noon. Nobody lets him in.`},

endTwo:{end:'two',sc:{k:'ext',lit:0,two:1,ans:1},w:'The moor, past midnight',t:()=>`
Honora Varley does not wait for her cloak. She takes the lantern from the west window herself, her hands quite steady, and you go after her into the storm.

She knows the moor better than you know your own handwriting. She keeps the wall on her left without seeming to think of it, and once, near the mere, she puts out an arm and stops you, and you hear the bright grass whispering ahead.

Out on the moor the small light shows again, three times. Honora lifts her lantern and covers it with her hand, and uncovers it. Twice.

Two for come.

By the time you reach Crook Farm the door is open and someone is running toward you through the heather. You hang back, and look at the sky, and let them have the moment to themselves.

The catalogue is never finished. Nobody asks for it.`},

endKnock:{end:'knock',sc:{k:'ext',lit:1,walk:1},w:'The door of Blackmere Hall, at two in the morning',t:()=>`
It takes her an hour and a half. You spend it at the window, watching the small light come bobbing across the moor, vanishing in the hollows and coming back, keeping always, you notice, to the line of the wall.

At a little after two there is a knock at the door below. Not loud. Three times.

You are halfway down the stairs before you realise you are not the only one awake. Miss Varley is ahead of you in her nightgown, a shawl clutched at her throat, her face the colour of candle wax.

‘Who made that signal?’ she whispers. ‘Who knew it?’

She does not wait for your answer. She draws the bolts herself.

On the step, soaked to the waist, a tin lantern in her hand, stands a young woman with her hair cut short like a schoolmistress’s.

For a long moment neither of them says anything at all. Then Honora Varley, who did not weep at two funerals, makes a sound you will remember all your life, and pulls her niece in out of the rain.

Mr. Cawthorne’s carriage arrives at noon. The door is bolted. Nobody hears him knock.`},

endLaw:{end:'law',sc:{k:'int',room:'farm'},w:'Crook Farm, and after',t:()=>`
Rosamund reads the will by Ann Garside’s fire, once, without expression. Then she folds it and puts it inside her dress.

‘So he could write it to a lawyer,’ she says, ‘but not to me.’

She thanks you. She is very civil. In the morning she walks to Skelderby with the will, and Mr. Rawe does what lawyers do, and by Christmas Mr. Cawthorne’s purchase is void and Blackmere Hall belongs to a schoolmistress from Ancoats.

She lets her aunt live there. She sends money for the lantern oil. She does not come home.

Some doors are opened by law, and stay open, and nobody walks through them.`},

endXmas:{end:'xmas',sc:{k:'ext',lit:1,ans:1},w:'The road to Skelderby',t:()=>`
‘It’s lit for you,’ you say. ‘Every night since he died.’

‘By whom?’

${V('honoraLantern')?'You tell her: by her aunt, who believes she is lying in Blackmere churchyard. Rosamund goes very still. ‘Then she’s lighting it for a grave,’ she says. ‘Not for me. She doesn’t know.’':'You find you cannot tell her. You never asked Miss Varley why she lights it. You only know you were forbidden to touch it.'}

She thanks you for coming so far in the rain. She says she will think on it. She says perhaps at Christmas.

You walk back at dawn alone. At noon Mr. Cawthorne’s men begin carrying out the books, and your catalogue goes with them, every volume priced and correct.

In the west window the lantern is still burning. Perhaps at Christmas.`},

endAsh:{end:'ash',sc:{k:'int',room:'sitting'},w:'Miss Varley’s sitting room',t:()=>`
Miss Varley reads the will by the fire. You watch her come to the words <i>who is living</i>, and stop.

‘My brother was not in his right mind at the end,’ she says. ‘He saw her everywhere. He talked to her.’ Her voice is perfectly level. ‘This is the paper of a sick old man, and I will not have her name made a joke of in Skelderby.’

She puts it on the fire and holds it down with the poker until it is gone.${hd('letter')||hd('unsent')?'\n\nThe other letter is still in your satchel. You think of it too late, the way one always thinks of the right word on the stairs.':''}

At noon Mr. Cawthorne buys the house and everything in it. That night, for the first time in thirty-one nights, nobody lights the lantern. Out on the moor a small light shows three times, and waits, and waits, and goes out.`},

endMere:{end:'mere',sc:{k:'ext',lit:1},w:'Blackmere',t:()=>`
The bright grass takes your first step kindly, and your second. On the third it opens like a mouth.

Blackmere is not deep, the shepherds say. It does not need to be.

In March, when the water drops, they find your satchel in the reeds, and in it a catalogue of the Blackmere library, the ink run to blue clouds.${S.docs.length?' Folded inside it are papers nobody in Skelderby can make sense of, and Mr. Rawe burns them, to be tidy.':''}`},

endCat:{end:'cat',sc:{k:'ext',dawn:1,lit:1},w:'Morning',t:()=>`
You spend what is left of the night on the catalogue. Sermons, sporting calendars, agricultural reports, Bewick’s Birds in two volumes, a Gazetteer of the West Riding, swollen. You price them fairly. It is what you were sent to do.

At noon Mr. Cawthorne buys the house and everything in it, and you ride back to Skelderby in the trap with the ledger on your knees.${S.docs.length>1?'\n\nYou never tell anyone what you found between the pages. It was not yours to touch.':''}

Behind you, in the west window, the lantern is still burning. Far out on the moor, something answers it three times, and nobody sees.`},

endDark:{end:'dark',sc:{k:'int',room:'library',lit:1,dark:1},w:'The library, in the dark',t:()=>`
The candle drowns in its own wax with a small, final sound, and the dark of Blackmere comes in from every side at once.

You reach for the door and find a shelf. You reach for the shelf and find the floor. You sit with your back to the books and listen to the house breathe until, at some hour without a number, a light comes up the stair: Mrs. Pell, with a lamp, in her nightcap.

She looks at you, and at what you have in your hands, and says nothing at all. In the morning she gives you breakfast and sees you to the trap.

At noon Mr. Cawthorne buys the house and everything in it.`}
}
});
