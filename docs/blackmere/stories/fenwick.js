/* The Séance at Fenwick Square: a story for Tales by Candlelight */
(window.STORIES=window.STORIES||[]).push({
id:'fenwick',
title:'The Séance at Fenwick Square',
place:'London, in the fog, December 1862',
blurb:'You are the new housemaid to a famous medium. At nine o’clock tonight she will call up the spirit of a dead lord for his grieving widow. You have one hour to find out what the spirits really want.',
length:'About 30 minutes',
color:'#3b2433',
align:'xMidYMid',start:'sStart',hub:'sHub',
res:{icon:'clock',start:60,max:60,label:c=>`${c} minutes until the séance`,empty:'Nine o’clock. The séance begins.',sub:'Everything you do takes time',cost:k=>`${k} minutes`,risk:'there isn’t time',out:'sSeance'},

ends:{truth:'The medium’s confession',lavender:'Lavender',unmask:'Behind the curtain',knock:'Three knocks',signed:'The Society of the Open Door',caught:'Out into the fog'},

notes:{
 cabinet:'The spirit cabinet holds muslin painted to glow in the dark: the “ghost”.',
 tube:'Behind a curtain in the séance room, a speaking tube runs down to the cellar: the “spirit voice”.',
 deed:'Crewe has drawn up a deed for Lady Ashdown to sign, giving her house to his “Society”.',
 script:'The spirit’s words are written out in Crewe’s hand, ending: “Sign, my dear.”',
 hold:'Madame Vane owes Crewe three hundred pounds. He could send her to the debtors’ prison.',
 lavender:'Lord Ashdown called his wife “Lavender”. Nobody else knew.',
 alfie:'Alfie the boot boy does the spirit voice from the cellar, for a shilling.'},

docs:{
 deed:{t:'A paper with a red seal, on Mr. Crewe’s desk',b:`
<p class="sc">DEED OF GIFT</p>
<p class="pr">I, Margaret, Lady Ashdown, widow, of Ashdown House, Richmond, being of sound mind and moved by the comfort I have received from the world beyond, do hereby freely [[deed|give my house called Ashdown House, with all its lands and contents, to the Society of the Open Door]], to be held by its Secretary for the furtherance of its holy work.</p>
<p class="pr">Signed ________________</p>
<p class="pr">Secretary: Silas Crewe, Esq.</p>`},
 script:{t:'Two pages in Mr. Crewe’s handwriting, headed “Ashdown, Thurs.”',b:`
<p>At the first bell: muslin up from the cabinet. Slowly.</p>
<p>At the second bell, the Voice (A. in the cellar):</p>
<p>“Margaret. Margaret, it is Edward.” (Pause. Let her weep.)</p>
<p>“I am at peace. The Society of the Open Door has been my comfort on this side, as it shall be yours.”</p>
<p>[[script|“Sign, my dear. Do as Mr. Crewe asks of you. Sign.”]]</p>
<p>Three bells: Voice stops. O.V. to come out of trance, very tired.</p>`},
 ious:{t:'A bundle of papers in the desk drawer, tied with tape',b:`
<p class="pr">IOU. Received of Mr. Silas Crewe the sum of fifty pounds. O. Vane.</p>
<p class="pr">IOU. Received of Mr. Silas Crewe the sum of eighty pounds. O. Vane.</p>
<p class="pr">There are many more. On top, in Crewe’s hand, a total: [[hold|three hundred pounds, payable on demand]].</p>
<p class="pr">Underneath, in pencil, a note to himself: “Should O.V. grow difficult, demand.”</p>`}
},

cover:`<svg viewBox="0 0 300 150" aria-hidden="true"><rect width="300" height="150" fill="#3a3830"/><rect width="300" height="150" fill="url(#fogG)"/><path d="M0 120 V50 h40 v-10 h50 v10 h60 v-14 h50 v14 h50 v-8 h50 V120Z" fill="#1d1b17"/><g fill="#e8d48a"><rect x="20" y="66" width="10" height="14"/><rect x="110" y="62" width="10" height="14" opacity=".4"/><rect x="170" y="70" width="10" height="14"/><rect x="236" y="64" width="10" height="14" opacity=".5"/></g><circle cx="175" cy="77" r="20" fill="url(#gas)"/><line x1="80" y1="140" x2="80" y2="72" stroke="#0e0d0b" stroke-width="3"/><circle cx="80" cy="70" r="26" fill="url(#gas)"/><rect x="75" y="64" width="10" height="10" fill="#f4f0c8"/><rect y="110" width="300" height="16" fill="#bdb9a4" opacity=".25"/><rect y="128" width="300" height="22" fill="#141310"/><path d="M0 126 h300" stroke="#0e0d0b" stroke-width="2" stroke-dasharray="2 6"/></svg>`,

svg:`<svg viewBox="0 0 800 400" class="fw">
<g data-if="k=ext">
 <rect width="800" height="400" fill="#3a3830"/>
 <rect width="800" height="400" fill="url(#fogG)"/>
 <path d="M0 300 V120 h90 v-30 h20 v30 h120 v-40 h24 v40 h110 v-20 h120 v-30 h20 v30 h140 v-24 h20 v24 h136 V300Z" fill="#252320"/>
 <g fill="#e8d48a"><rect x="30" y="150" width="22" height="34" opacity=".35"/><rect x="80" y="150" width="22" height="34"/><rect x="160" y="150" width="22" height="34" opacity=".3"/><rect x="290" y="148" width="22" height="34" opacity=".4"/><rect x="420" y="160" width="22" height="34"/><rect x="470" y="160" width="22" height="34" opacity=".3"/><rect x="580" y="150" width="22" height="34" opacity=".45"/><rect x="700" y="150" width="22" height="34" opacity=".3"/><rect x="420" y="220" width="22" height="34" opacity=".6"/></g>
 <circle cx="91" cy="167" r="40" fill="url(#gas)" opacity=".6"/><circle cx="431" cy="177" r="40" fill="url(#gas)" opacity=".6"/>
 <rect x="400" y="246" width="60" height="54" fill="#141310"/><rect x="404" y="250" width="52" height="50" fill="#3a1d1a"/><circle cx="446" cy="276" r="3" fill="#c9a25d"/><text x="430" y="244" font-family="IM Fell English,serif" font-size="14" fill="#c9a25d" text-anchor="middle">9</text>
 <rect y="296" width="800" height="104" fill="#1a1915"/>
 <path d="M0 300 H800" stroke="#0e0d0b" stroke-width="4"/><path d="M0 312 H800" stroke="#0e0d0b" stroke-width="2"/>
 <path d="M10 300 v-40 M30 300 v-40 M50 300 v-40 M70 300 v-40 M90 300 v-40 M110 300 v-40 M130 300 v-40 M150 300 v-40 M170 300 v-40 M190 300 v-40 M210 300 v-40 M230 300 v-40 M250 300 v-40 M270 300 v-40 M290 300 v-40 M310 300 v-40 M330 300 v-40 M350 300 v-40 M370 300 v-40 M480 300 v-40 M500 300 v-40 M520 300 v-40 M540 300 v-40 M560 300 v-40 M580 300 v-40 M600 300 v-40 M620 300 v-40 M640 300 v-40 M660 300 v-40 M680 300 v-40 M700 300 v-40 M720 300 v-40 M740 300 v-40 M760 300 v-40 M780 300 v-40" stroke="#0e0d0b" stroke-width="3"/>
 <path d="M0 262 H380 M480 262 H800" stroke="#0e0d0b" stroke-width="3"/>
 <g><line x1="250" y1="380" x2="250" y2="220" stroke="#0e0d0b" stroke-width="6"/><path d="M236 222 L264 222 L258 196 L242 196Z" fill="#0e0d0b"/><rect x="243" y="200" width="14" height="20" fill="#f4f0c8"/><circle cx="250" cy="210" r="70" fill="url(#gas)"/></g>
 <g><line x1="640" y1="380" x2="640" y2="226" stroke="#0e0d0b" stroke-width="6"/><path d="M626 228 L654 228 L648 202 L632 202Z" fill="#0e0d0b"/><rect x="633" y="206" width="14" height="20" fill="#f4f0c8"/><circle cx="640" cy="216" r="70" fill="url(#gas)"/></g>
 <g data-if="carriage"><path d="M520 300 C520 262 540 250 580 250 L640 250 C660 250 668 266 668 300Z" fill="#0b0a09"/><circle cx="548" cy="320" r="24" fill="none" stroke="#0b0a09" stroke-width="5"/><circle cx="650" cy="320" r="24" fill="none" stroke="#0b0a09" stroke-width="5"/><rect x="560" y="262" width="30" height="24" fill="#3a3326"/><path d="M668 280 L720 270 L740 276 C748 262 762 260 766 270 L770 320 L756 320 L752 296 L720 300 L720 320 L706 320 L704 298Z" fill="#0b0a09"/></g>
 <g data-if="walk"><path d="M398 300 C400 270 404 254 412 248 C420 254 424 270 426 300Z" fill="#0b0a09"/><circle cx="412" cy="240" r="8" fill="#0b0a09"/><rect x="390" y="280" width="44" height="8" fill="#8b8573" opacity=".8"/></g>
 <g class="drift" opacity=".35"><rect x="-60" y="240" width="920" height="40" fill="#c9c4ac"/><rect x="-60" y="330" width="920" height="30" fill="#c9c4ac" opacity=".6"/><rect x="-60" y="150" width="920" height="24" fill="#c9c4ac" opacity=".4"/></g>
</g>
<g data-if="k=int">
 <g data-if="room=hall">
  <rect width="800" height="400" fill="#5a1f1f"/>
  <g fill="#4a1919"><circle cx="60" cy="60" r="10"/><circle cx="160" cy="60" r="10"/><circle cx="260" cy="60" r="10"/><circle cx="110" cy="130" r="10"/><circle cx="210" cy="130" r="10"/><circle cx="60" cy="200" r="10"/><circle cx="160" cy="200" r="10"/><circle cx="260" cy="200" r="10"/></g>
  <rect y="250" width="800" height="150" fill="#2a1712"/><rect y="246" width="800" height="6" fill="#7a5a3a"/>
  <path d="M380 400 L800 80 L800 130 L440 400Z" fill="#3a2418"/><path d="M380 400 L800 80" stroke="#7a5a3a" stroke-width="5"/>
  <path d="M440 360 v-60 M500 316 v-60 M560 270 v-60 M620 224 v-60 M680 178 v-60 M740 132 v-60" stroke="#7a5a3a" stroke-width="4"/>
  <rect x="60" y="120" width="70" height="230" fill="#3a2418"/><circle cx="95" cy="170" r="26" fill="#e6ddcc"/><line x1="95" y1="170" x2="95" y2="152" stroke="#26314a" stroke-width="2"/><line x1="95" y1="170" x2="108" y2="170" stroke="#26314a" stroke-width="2"/><rect x="88" y="220" width="14" height="80" fill="#2a1712"/><circle cx="95" cy="290" r="10" fill="url(#brass)"/>
  <rect x="200" y="110" width="110" height="200" fill="#2a1712"/><rect x="208" y="118" width="94" height="184" fill="#3a1d1a"/><circle cx="292" cy="214" r="4" fill="#c9a25d"/>
  <g><path d="M340 120 l18 0 l0 -20" stroke="url(#brass)" stroke-width="4" fill="none"/><circle cx="358" cy="94" r="60" fill="url(#gas)"/><path d="M352 98 C352 84 364 84 364 98Z" fill="#f4f0c8"/></g>
  <g data-if="guests"><path d="M540 400 C536 340 548 300 572 290 C596 300 606 340 604 400Z" fill="#0c0a0a"/><circle cx="572" cy="276" r="16" fill="#0c0a0a"/><path d="M552 270 C552 250 592 250 592 270Z" fill="#0c0a0a"/><line x1="606" y1="330" x2="616" y2="400" stroke="#0c0a0a" stroke-width="3"/><path d="M630 400 C628 360 636 336 652 330 C668 336 674 360 672 400Z" fill="#0c0a0a"/><circle cx="652" cy="318" r="12" fill="#0c0a0a"/></g>
 </g>
 <g data-if="room=seance">
  <rect width="800" height="400" fill="#141012"/>
  <path d="M0 0 C40 120 20 260 40 400 M120 0 C150 120 130 260 150 400 M640 0 C670 120 650 260 670 400 M740 0 C770 120 750 260 770 400" stroke="#1f181b" stroke-width="30" fill="none"/>
  <rect x="520" y="70" width="130" height="240" fill="#2a1d18"/><rect x="530" y="96" width="110" height="214" fill="#3a1220"/><path d="M585 96 V310" stroke="#2a0d17" stroke-width="4"/><rect x="516" y="62" width="138" height="14" fill="#3a2a1f"/>
  <g data-if="ghost"><circle cx="585" cy="170" r="90" fill="url(#ghostG)" opacity=".7"/><path d="M560 250 C552 200 566 150 585 136 C604 150 618 200 610 250 C600 240 594 256 585 244 C576 256 570 240 560 250Z" fill="#dff5ea" opacity=".75"/></g>
  <rect x="160" y="80" width="80" height="210" fill="#2a181c"/><path d="M168 80 C176 160 172 220 180 290 M232 80 C224 160 228 220 220 290" stroke="#3a2026" stroke-width="10" fill="none"/>
  <ellipse cx="380" cy="300" rx="190" ry="44" fill="#2a1d18"/><ellipse cx="380" cy="294" rx="190" ry="40" fill="#3a2a1f"/>
  <circle cx="380" cy="270" r="80" fill="url(#redG)" opacity=".5"/><rect x="370" y="258" width="20" height="30" rx="3" fill="#b8323a" opacity=".9"/><path class="flame" d="M380 254 c-4 6 -4 10 0 12 c4 -2 4 -6 0 -12Z" fill="#ffe8a8"/>
  <g data-if="sitters" fill="#070606"><path d="M200 400 C196 340 206 300 230 290 C254 300 262 340 258 400Z"/><circle cx="230" cy="276" r="16"/><path d="M300 400 C298 350 306 320 324 314 C342 320 348 350 346 400Z"/><circle cx="324" cy="300" r="13"/><path d="M420 400 C418 350 426 320 444 314 C462 320 468 350 466 400Z"/><circle cx="444" cy="300" r="15"/><path d="M500 400 C496 340 506 300 530 290 C554 300 562 340 558 400Z"/><circle cx="530" cy="274" r="17"/></g>
 </g>
 <g data-if="room=study">
  <rect width="800" height="400" fill="#2b1d17"/>
  <rect x="40" y="40" width="260" height="270" fill="#1d130f"/><g fill="#5a3a2a"><rect x="50" y="60" width="240" height="6"/><rect x="50" y="130" width="240" height="6"/><rect x="50" y="200" width="240" height="6"/><rect x="50" y="270" width="240" height="6"/></g>
  <g fill="#4a2a24"><rect x="56" y="70" width="14" height="58"/><rect x="72" y="76" width="12" height="52" fill="#2f3a3a"/><rect x="86" y="70" width="16" height="58"/><rect x="104" y="80" width="10" height="48" fill="#5a4330"/><rect x="60" y="142" width="16" height="56" fill="#3a3f4a"/><rect x="78" y="146" width="12" height="52"/><rect x="92" y="140" width="18" height="58" fill="#5a4330"/><rect x="60" y="212" width="12" height="56"/><rect x="74" y="216" width="18" height="52" fill="#2f3a3a"/></g>
  <rect x="380" y="100" width="120" height="150" fill="#3a2a1f"/><rect x="390" y="110" width="100" height="130" fill="#1c1a24"/><circle cx="440" cy="160" r="24" fill="#2e2a2a"/><path d="M410 240 C410 200 470 200 470 240Z" fill="#2e2a2a"/>
  <rect x="300" y="268" width="380" height="20" fill="#4d3627"/><rect x="320" y="288" width="24" height="90" fill="#3a2a1f"/><rect x="636" y="288" width="24" height="90" fill="#3a2a1f"/><rect x="360" y="288" width="140" height="50" fill="#3f2d21"/>
  <rect x="520" y="254" width="70" height="14" fill="#e6ddcc"/><circle cx="560" cy="262" r="6" fill="#b8323a"/><rect x="420" y="256" width="60" height="12" fill="#e6ddcc" transform="rotate(5 450 262)"/>
  <g><path d="M640 140 l0 120" stroke="url(#brass)" stroke-width="5"/><circle cx="640" cy="140" r="70" fill="url(#gas)"/><path d="M630 146 C630 126 650 126 650 146Z" fill="#f4f0c8"/></g>
  <g data-if="crewe"><path d="M700 400 C696 330 708 290 736 280 C764 290 774 330 770 400Z" fill="#0c0a0a"/><circle cx="736" cy="262" r="18" fill="#0c0a0a"/><rect x="718" y="236" width="36" height="12" fill="#0c0a0a"/><rect x="724" y="212" width="24" height="26" fill="#0c0a0a"/></g>
 </g>
 <g data-if="room=kitchen">
  <rect width="800" height="400" fill="#3a3329"/>
  <rect y="300" width="800" height="100" fill="#26211b"/>
  <rect x="60" y="130" width="280" height="170" fill="#151312"/><rect x="100" y="200" width="80" height="50" fill="#2a0f08"/><circle cx="140" cy="226" r="70" fill="url(#fire)"/><rect x="106" y="212" width="68" height="30" fill="#ff8a3d" opacity=".75"/><rect x="210" y="170" width="100" height="10" fill="#2e2a28"/>
  <g fill="#8a7a62"><circle cx="420" cy="80" r="16"/><circle cx="470" cy="76" r="20"/><circle cx="530" cy="80" r="14"/></g><path d="M400 64 H560" stroke="#5a4a36" stroke-width="4"/>
  <rect x="380" y="270" width="300" height="16" fill="#7a6248"/><rect x="396" y="286" width="16" height="80" fill="#5a4636"/><rect x="648" y="286" width="16" height="80" fill="#5a4636"/>
  <rect x="440" y="252" width="60" height="18" rx="6" fill="#e6ddcc"/>
  <path d="M540 290 C536 230 548 200 572 192 C596 200 606 230 604 290Z" fill="#0f0d0b"/><circle cx="572" cy="176" r="20" fill="#0f0d0b"/><path d="M550 172 C552 152 594 152 594 172Z" fill="#e6ddcc"/>
  <path d="M700 370 C698 330 704 306 718 300 C732 306 738 330 736 370Z" fill="#0f0d0b"/><circle cx="718" cy="290" r="12" fill="#0f0d0b"/><rect x="740" y="340" width="20" height="26" fill="#1a1612"/>
 </g>
 <g data-if="room=dressing">
  <rect width="800" height="400" fill="#3b2433"/>
  <rect y="300" width="800" height="100" fill="#22141d"/>
  <ellipse cx="400" cy="160" rx="110" ry="130" fill="#6b5442"/><ellipse cx="400" cy="160" rx="96" ry="116" fill="#8c8a8e"/><ellipse cx="400" cy="160" rx="96" ry="116" fill="#2a2430" opacity=".6"/>
  <circle cx="270" cy="140" r="60" fill="url(#glow)"/><rect x="264" y="126" width="12" height="30" fill="#efe6d3"/><path class="flame" d="M270 114 c-4 6 -4 11 0 12 c4 -1 4 -6 0 -12Z" fill="#ffe8a8"/>
  <circle cx="530" cy="140" r="60" fill="url(#glow)"/><rect x="524" y="126" width="12" height="30" fill="#efe6d3"/><path class="flame" d="M530 114 c-4 6 -4 11 0 12 c4 -1 4 -6 0 -12Z" fill="#ffe8a8"/>
  <rect x="250" y="286" width="300" height="18" fill="#4a3226"/>
  <path d="M350 400 C346 330 360 290 400 278 C440 290 454 330 450 400Z" fill="#0d0a0c"/><circle cx="400" cy="256" r="22" fill="#0d0a0c"/><path d="M376 246 C380 220 420 220 424 246 C430 230 446 230 440 250Z" fill="#0d0a0c"/>
  <circle cx="400" cy="160" r="16" fill="#1a1418" opacity=".7"/>
  <path d="M600 300 C600 240 640 230 660 250 C700 230 700 300 680 300Z" fill="#5a2a3a"/>
 </g>
 <g data-if="room=cellar">
  <rect width="800" height="400" fill="#1d1b18"/>
  <path d="M0 400 V140 C60 60 180 60 240 140 V400 M260 400 V140 C320 60 440 60 500 140 V400 M520 400 V140 C580 60 700 60 760 140 V400" fill="#2a2722" stroke="#14120f" stroke-width="10"/>
  <g fill="#3a2a1f"><ellipse cx="90" cy="330" rx="50" ry="40"/><ellipse cx="170" cy="340" rx="44" ry="34"/></g><path d="M50 330 h80 M130 340 h80" stroke="#1d140e" stroke-width="4"/>
  <path d="M600 0 V250 C600 270 610 280 630 280" stroke="url(#brass)" stroke-width="10" fill="none"/><path d="M630 268 C650 268 660 276 660 292 L630 292Z" fill="url(#brass)"/>
  <rect x="610" y="320" width="50" height="10" fill="#4a3424"/><rect x="616" y="330" width="6" height="40" fill="#4a3424"/><rect x="648" y="330" width="6" height="40" fill="#4a3424"/>
  <circle cx="700" cy="300" r="50" fill="url(#glow)"/><rect x="696" y="290" width="8" height="16" fill="#efe6d3"/><path class="flame" d="M700 280 c-3 5 -3 9 0 10 c3 -1 3 -5 0 -10Z" fill="#ffe8a8"/>
  <g data-if="plug"><path d="M630 276 C640 270 656 272 662 282 C654 290 640 292 630 286Z" fill="#e6ddcc"/></g>
 </g>
</g>
</svg>`,

sceneFix(d){if(d.room==='study'&&F('guests'))d.crewe=0},

P:{
sStart:{sc:{k:'ext'},w:'Fenwick Square, eight o’clock',t:()=>`
The fog came up the river at four o’clock and swallowed London whole. By eight, Fenwick Square is a bowl of yellow soup with gas lamps floating in it like drowned moons.

You have been a housemaid at Number Nine for three days. You have learned where the coal goes, which stair creaks, and that the lady of the house, Madame Ottoline Vane, talks to the dead for a living.

Tonight at nine o’clock she will talk to the late Lord Ashdown, on behalf of his widow. Mr. Crewe has told everyone the hour four times.

You are on the front step, scrubbing it for the guests, when the door opens behind you.`,
ch:()=>[{t:'Look up',to:'sCrewe'}]},

sCrewe:{sc:{k:'ext',walk:1},w:'The front step of Number Nine',t:()=>`
Mr. Silas Crewe is Madame’s manager. He is tall and smooth and smells of hair oil and peppermints, and he has a way of looking at you as though he were adding you up and finding the sum disappointing.

‘You there,’ he says. ‘The séance room is not to be entered. The cellar is not to be entered. My study is most certainly not to be entered. I shall be at my desk until her ladyship arrives. You will make up the fire in the hall, show her in, and keep out of the way.’

He goes back inside. Somewhere in the house a clock strikes eight.`,
ch:()=>[{t:'Go in and make up the fire',to:'sHub'}]},

sHub:{sc:{k:'int',room:'hall',guests:0},w:'The hall of Number Nine',t:()=>{
 let a=S.first?`The hall of Number Nine is red flock wallpaper and brass, and a staircase that climbs into shadow. There is the back parlour, where the séances happen. There is Mr. Crewe’s study, with a line of light under the door. There is the stair down to the kitchen and the cellar, and above you Madame’s dressing room.

The tall clock by the door ticks like someone tapping a finger.`:`The tall clock ticks. ${F('guests')?'From the drawing room comes Mr. Crewe’s voice, smooth as oil, and the clink of a sherry glass.':'The line of light still shows under Mr. Crewe’s study door.'}`;
 if(S.c===10)a+=`\n\nTen minutes to nine.`;
 return a},
ch:()=>[
 {t:'Slip into the séance room',to:'sRoom',c:10,if:()=>!(has('cabinet')&&has('tube'))},
 {t:'Go down to the kitchen',to:'sKitchen',c:10},
 {t:'Try Mr. Crewe’s study',to:'sStudy',c:10,if:()=>!(hd('deed')&&hd('script')&&hd('ious'))},
 {t:'Knock at Madame’s dressing room',to:'sMadame',c:10,if:()=>!F('madame')},
 {t:'Creep down to the cellar',to:'sCellar',c:10,if:()=>has('tube')&&!F('plug')},
 {t:'A carriage has stopped outside. Open the door.',to:'sGuests',c:10,if:()=>S.c<=40&&!F('guests')},
 {t:'Find Beatrice in the drawing room',to:'sBea',if:()=>F('guests')&&!F('bea')},
 {t:'Take your place by the séance room door',to:'sSeance'}]},

sRoom:{sc:{k:'int',room:'seance'},w:'The séance room',t:()=>S.first?`
The back parlour is hung all round with black velvet that drinks the light. A round table, seven chairs, a single candle in a glass of red. In one corner stands a tall wooden cabinet with curtains across the front, like a small theatre, or a large coffin.

By the fireplace, another curtain hangs where there is no window.`:`The velvet hangs still. The red candle burns.`,
ch:()=>[
 {t:'Open the cabinet',to:'sCab',if:()=>!has('cabinet')},
 {t:'Look behind the curtain where there is no window',to:'sTube',if:()=>!has('tube')},
 {t:'Slip out before anyone comes',to:'sHub'}]},

sCab:{sc:{k:'int',room:'seance',ghost:1},w:'The séance room',note:['cabinet'],t:()=>`
The cabinet has a false back that swings on oiled hinges. Folded on a hook inside is a length of fine muslin. When you lift it away from the candle, it glows, very faintly, a cold, sick green, like something drowned.

Beside it: a pair of black gloves, a tin trumpet, and a little hand-bell with a felt pad tied round the clapper.`,
ch:()=>[{t:'Put it all back',to:'sRoom'}]},

sTube:{sc:{k:'int',room:'seance'},w:'The séance room',note:['tube'],t:()=>`
Behind the curtain there is no window. There is a brass mouthpiece set into the wall, with a little hinged cap, like the speaking tubes they have on ships. A pipe runs from it straight down into the floor.

You lift the cap. From far below, faint and hollow, comes the sound of someone humming a music-hall song.`,
ch:()=>[{t:'Close the cap, very gently',to:'sRoom'}]},

sKitchen:{sc:{k:'int',room:'kitchen'},w:'The kitchen',t:()=>S.first?`
Cook is buttering bread for after the séance. ‘Ghosts make folk hungry,’ she says. ‘Never known why.’

In the corner by the boot rack sits Alfie, the boot boy, who is eleven and small for it. He is polishing the same boot he was polishing an hour ago, and he jumps when you come in.`:`Cook butters bread. Alfie polishes the same boot.`,
ch:()=>[
 {t:'Ask Cook about the maid before you',to:'sCookMaid',if:()=>!V('@sCookMaid')},
 {t:'Ask Alfie what is wrong',to:'sAlfie',if:()=>!has('alfie')},
 {t:'Show Alfie what Mr. Crewe has written for the spirit to say',to:'sAlfieTurn',if:()=>has('alfie')&&hd('script')&&!F('alfie')},
 {t:'Go back up',to:'sHub'}]},

sCookMaid:{sc:{k:'int',room:'kitchen'},w:'The kitchen',t:()=>`
‘Hetty,’ says Cook. ‘Dismissed a month back without a character. Said she’d gone down the cellar for coal in the middle of a séance and seen a lad sat on a stool, talking into a pipe in the wall.’

She slaps butter on bread.

‘Mr. Crewe said she was a wicked liar. Hetty was a lot of things. She wasn’t a liar.’

Behind you, Alfie drops the boot.`,
ch:()=>[{t:'Thank her',to:'sKitchen'}]},

sAlfie:{sc:{k:'int',room:'kitchen'},w:'The kitchen',note:['alfie'],t:()=>`
Alfie looks at Cook. Cook looks at the bread. Alfie looks at you.

‘Mr. Crewe gives me a shilling,’ he whispers. ‘When there’s a séance I sit in the cellar by the pipe, and when the bell rings twice I say what’s on the paper. He reads it me first, ’cause I can’t read proper. I does the voice deep, like a gentleman.’

His chin wobbles.

‘It’s only play-acting. That’s what Mr. Crewe says. It’s only play-acting, and it makes the poor ladies happy.’`,
ch:()=>[{t:'Tell him it’s all right',to:'sKitchen'}]},

sAlfieTurn:{sc:{k:'int',room:'kitchen'},w:'The kitchen',on:()=>{S.f.alfie=1},t:()=>`
You read it to him, quietly, by the range. When you get to Sign, my dear, he goes pale under the boot-black on his face.

‘Her house?’ he says. ‘Lady Ashdown give me a sixpence at Christmas. Wrapped up in paper, with a ribbon.’

He stands up.

‘I won’t say it. I’ll say summat else. ${has('lavender')?'You tell me what, and I’ll say it.’\n\nYou tell him one word. He says it over three times to learn it.':'Only she won’t believe me unless I say summat only he’d know. What would he say?’\n\nYou don’t know. Not yet.'}`,
ch:()=>[{t:'Go back up',to:'sHub'}]},

sStudy:{sc:{k:'int',room:'study',crewe:1},w:'Mr. Crewe’s study',t:()=>F('guests')?`
The study is empty. Mr. Crewe’s voice drifts across the hall from the drawing room, telling Lady Ashdown about the peace of the world beyond.

His desk is very tidy. On the blotter lies a paper with a red seal. Beside it, two pages in his own sloping hand. The drawer has a key in it.`:`
Mr. Crewe looks up from his desk. He does not say anything. He does not need to.

You mumble something about the fire, see to a fire that does not need seeing to, and back out of the room with your face burning. He watches you all the way to the door.`,
ch:()=>F('guests')?[
 {t:'Read the paper with the red seal',to:'sDeed',if:()=>!hd('deed')},
 {t:'Read the pages in his handwriting',to:'sScript',if:()=>!hd('script')},
 {t:'Open the drawer',to:'sIous',if:()=>!hd('ious')},
 {t:'Take the deed with you, as proof',to:'endCaughtDeed',if:()=>hd('deed')},
 {t:'Put everything back exactly as it was, and slip out',to:'sHub'}]:[
 {t:'Get out of his sight',to:'sHub'}]},

sDeed:{sc:{k:'int',room:'study'},w:'Mr. Crewe’s study',doc:'deed',t:()=>`
Thick paper, a lawyer’s copperplate, a red wax seal with nothing yet pressed into it, and a space at the bottom for a signature.`,
ch:()=>[{t:'Lay it back on the blotter',to:'sStudy'}]},

sScript:{sc:{k:'int',room:'study'},w:'Mr. Crewe’s study',doc:'script',t:()=>`
Two pages, written fast, with crossings-out. It reads like the part for a play.`,
ch:()=>[{t:'Lay them back exactly as they were',to:'sStudy'}]},

sIous:{sc:{k:'int',room:'study'},w:'Mr. Crewe’s study',doc:'ious',t:()=>`
The drawer slides out without a sound. Inside, a bundle of small papers tied with lawyer’s tape, all in the same round, careful hand.`,
ch:()=>[{t:'Tie the tape again and close the drawer',to:'sStudy'}]},

sMadame:{sc:{k:'int',room:'dressing'},w:'Madame Vane’s dressing room',t:()=>S.first?`
Madame Ottoline Vane sits before her looking-glass between two candles, painting shadows under her eyes to make them look haunted. Without the paint she looks like what she is: a tired woman of forty who has not slept well for years.

She smiles at you in the glass. She is the only person in the house who does.

‘Come in, child. You’ve a face full of questions.’`:`Madame Vane is still at her looking-glass. She meets your eyes in it.`,
ch:()=>[
 {t:'Ask her if she really talks to the dead',to:'sMGift',if:()=>!V('@sMGift')},
 {t:'Ask her about Mr. Crewe',to:'sMCrewe',if:()=>!V('@sMCrewe')},
 {t:'Show her the deed from Mr. Crewe’s desk',to:'sMDeed',if:()=>hd('deed')},
 {t:'Leave her to her paint',to:'sHub'}]},

sMGift:{sc:{k:'int',room:'dressing'},w:'Madame Vane’s dressing room',t:()=>`
She puts the brush down.

‘When I was a girl in Whitby, I heard things,’ she says. ‘Real things. My grandmother, the week after we buried her, telling me where she’d hidden her wedding ring. It was there.’

She looks at herself in the glass.

‘It went away when I was fifteen. Just went, like a tide. Mr. Crewe found me telling fortunes on the pier for pennies, and he said I didn’t need the gift. I only needed them to believe I had it.’

She picks the brush up again.

‘He was right. That’s the worst of it.’`,
ch:()=>[{t:'Say nothing',to:'sMadame'}]},

sMCrewe:{sc:{k:'int',room:'dressing'},w:'Madame Vane’s dressing room',t:()=>`
Her hand stops halfway to her face.

‘Mr. Crewe manages my affairs,’ she says, in a voice like a door closing. ‘He has been very generous to me.’

In the glass, behind her own reflection, she watches the door.`,
ch:()=>[{t:'Let it be',to:'sMadame'}]},

sMDeed:{sc:{k:'int',room:'dressing'},w:'Madame Vane’s dressing room',t:()=>`
She reads it twice. The colour goes out of her face, paint and all.

‘A house,’ she says. ‘He told me she would make a donation. A few pounds, for the Society. Not her house.’

${hd('script')?'You show her the pages in Crewe’s writing, too: the muslin, the bells, the voice in the cellar, and Sign, my dear.\n\n‘He wants me to put words into a dead man’s mouth,’ she says, ‘to rob his widow.’ She stands up. In the candlelight, without meaning to, she looks exactly like a medium. ‘No. Not this. Whatever he does to me after.’':has('hold')?'‘I owe him three hundred pounds,’ she says. ‘If I cross him he’ll have me in the debtors’ prison by Christmas.’ She sets the deed down. ‘I can’t. I’m sorry. I can’t.’':'She sets the deed down very carefully, as if it might go off. ‘I can’t cross him,’ she says. ‘You don’t know what he holds over me.’'}`,
on:()=>{if(hd('script'))S.f.madame=1},
ch:()=>[{t:'Leave her',to:'sHub'}]},

sCellar:{sc:{k:'int',room:'cellar'},w:'The cellar',t:()=>`
Coal, wine racks, the smell of damp and rats. On the far wall, the pipe from the séance room comes down through the ceiling and ends in a second brass mouthpiece, with a stool beside it and a candle stub ready on an upturned box.

This is where the dead speak from.`,
ch:()=>[
 {t:'Stuff your apron into the mouth of the pipe',to:'sPlug'},
 {t:'Leave it alone and go back up',to:'sHub'}]},

sPlug:{sc:{k:'int',room:'cellar',plug:1},w:'The cellar',on:()=>{S.f.plug=1},t:()=>`
You roll your apron tight and push it into the pipe as far as your arm will reach, and then further with the poker.

Whatever is said into that pipe tonight, it will go no further than your apron.`,
ch:()=>[{t:'Go back up, quickly',to:'sHub'}]},

sGuests:{sc:{k:'int',room:'hall',guests:1},w:'The hall of Number Nine',on:()=>{S.f.guests=1},t:()=>`
You open the door on a wall of fog and a carriage lamp.

Lady Ashdown is small and pale in deep mourning, leaning on a silver-topped stick. With her is a girl of about twelve in a black dress she keeps tugging at the collar of, with sharp grey eyes that go everywhere at once.

‘My granddaughter, Beatrice,’ says Lady Ashdown faintly. ‘She would come.’

Mr. Crewe sweeps out of his study, all smiles and peppermints, and bows them into the drawing room. The line of light under the study door goes out.

Beatrice looks back at you over her shoulder as she goes, as if she has already made up her mind about this house.`,
ch:()=>[
 {t:'Take a cup of chocolate in to Beatrice',to:'sBea'},
 {t:'Go back to your work',to:'sHub'}]},

sBea:{sc:{k:'int',room:'hall',guests:1},w:'The drawing room door',note:['lavender'],t:()=>`
Beatrice takes the chocolate and draws you into the window seat, away from the grown-ups.

‘Grandmama believes all of it,’ she whispers. ‘Every word. I don’t. Grandpapa would have hated this. He used to laugh at ghost stories, and then check under my bed anyway, so I wouldn’t be frightened.’

She turns the cup in her hands.

‘He called her Lavender. Because of her soap. Nobody else knew, not even Mamma. He only ever said it when he thought nobody was listening, and I always was.’

She looks at you with her sharp grey eyes.

‘If that thing in there is really Grandpapa, it’ll know that. Won’t it?’`,
ch:()=>[
 {t:'Tell her what you’ve found in the séance room',to:'sBeaAlly',if:()=>has('tube')||has('cabinet')},
 {t:'Leave her with her chocolate',to:'sHub'}]},

sBeaAlly:{sc:{k:'int',room:'hall',guests:1},w:'The drawing room door',on:()=>{S.f.bea=1},t:()=>`
You tell her about the ${has('tube')?'speaking tube behind the curtain':'glowing muslin in the cabinet'}. Beatrice’s eyes get bigger and bigger, and then very narrow.

‘Then we’ll catch him at it,’ she says. ‘When I squeeze Grandmama’s hand, you pull back the curtain. I’ll make sure she’s looking.’

She drinks her chocolate in one swallow, like a soldier.`,
ch:()=>[{t:'Go back to the hall',to:'sHub'}]},

sSeance:{sc:{k:'int',room:'seance',sitters:1,ghost:1},w:'The séance room, nine o’clock',t:()=>`
At nine o’clock they sit down in the dark: Lady Ashdown, Beatrice, Mr. Crewe, two of Madame’s regular ladies, and Madame Vane herself, her head already drooping as if in a trance. You stand by the door, as servants do.

They join hands. The red candle burns low. Somewhere a little bell rings once, muffled, and out of the cabinet rises a pale shape, glowing faintly green, swaying like weed under water.

Lady Ashdown gasps and grips Beatrice’s hand.

The bell rings a second time.`,
ch:()=>[
 {t:'Catch Madame Vane’s eye, and nod',to:'endTruth',if:()=>F('madame')},
 {t:'Tap twice on the floorboards, for Alfie',to:'endLavender',if:()=>F('alfie')&&has('lavender')&&!F('plug')},
 {t:'Pull back the curtain by the fireplace',to:F('bea')?'endUnmask':'endCaught',if:()=>has('tube')&&!F('plug')},
 {t:'Stand still, and watch',to:F('plug')?'endKnock':'endSigned'}]},

/* endings */
endTruth:{end:'truth',sc:{k:'int',room:'seance',sitters:1},w:'The séance room',t:()=>`
Madame Vane lifts her head. Her eyes are perfectly clear.

‘Stop,’ she says, in her own voice, not the trance voice. ‘Mr. Crewe, ring that bell a third time. Lady Ashdown, there is no one in this room but the living, and a boy in the cellar, and a man who wants your house.’

Mr. Crewe is on his feet. ‘Ottoline. You are unwell. You will—’

‘I owe you three hundred pounds,’ says Madame Vane. ‘Send me to prison for it, Silas. I would rather be in prison than in this room with you another night.’

Lady Ashdown does not sign anything. Beatrice, holding her hand, looks across the table at you and grins like a pirate.

Mr. Crewe is gone by morning, and Fenwick Square never sees him again. Lady Ashdown, it turns out, does not care to see a brave woman go to prison over three hundred pounds. Madame Vane goes home to Whitby and keeps a little school.

On the stairs, as the guests leave, she stops, as though someone has spoken behind her, and turns her head to listen. Then she shakes it and laughs at herself.

‘I thought I heard someone say lavender,’ she says. ‘Isn’t that odd.’`},

endLavender:{end:'lavender',sc:{k:'int',room:'seance',sitters:1,ghost:1},w:'The séance room',t:()=>`
You tap twice with your heel. Far below, a boy takes a breath.

The voice comes up the pipe, deep, hollow, unmistakably not Mr. Crewe’s idea:

‘Lavender. Don’t sign. Don’t you sign a thing, Lavender.’

Lady Ashdown makes a sound like a bird. Mr. Crewe goes the colour of the muslin. Beatrice laughs out loud and then claps both hands over her mouth.

The deed goes on the fire unsigned.

In the morning Mr. Crewe dismisses you and Alfie both, without a character, and puts you out into the fog. You have been standing on the step for perhaps a minute when Lady Ashdown’s carriage draws up, and Beatrice leans out of the window.

‘Grandmama says she needs a housemaid at Richmond,’ she says, ‘and a boot boy who can do voices.’`},

endUnmask:{end:'unmask',sc:{k:'int',room:'seance',sitters:1,ghost:1},w:'The séance room',t:()=>`
Beatrice squeezes her grandmother’s hand, hard. Lady Ashdown turns her head. You tear back the curtain by the fireplace.

There is the brass mouthpiece, cap open, and coming out of it, small and tinny and perfectly clear, a boy’s voice doing its best to sound like a lord:

‘Margaret. Margaret, it is Edward—’

For a long moment no one moves. Then Beatrice gets up, walks to the cabinet, and pulls the glowing muslin down off its wire. It falls in a heap on the carpet, just a rag that shines.

Mr. Crewe leaves by the back door, into the fog, without his hat.

Lady Ashdown sits a long time looking at the brass pipe in the wall. ‘Edward would have laughed,’ she says at last, and to everyone’s surprise, she does.`},

endKnock:{end:'knock',sc:{k:'int',room:'seance',sitters:1},w:'The séance room',t:()=>`
The bell rings twice. Nothing happens.

It rings again, sharply. Nothing. Somewhere far below, a muffled thump, as of a small boy kicking a pipe that will not work.

Mr. Crewe clears his throat. The muslin sags on its wire. Madame Vane, abandoned, starts to improvise in her trance voice, and falters, and stops.

In the silence, three knocks sound from the middle of the table. Not from under it. From inside the wood, between the joined hands, where no foot or knee could reach.

Knock. Knock. Knock.

Every hand at the table is visible. Every hand is still.

Lady Ashdown begins, very quietly, to cry. ‘He knocked like that on my door,’ she says. ‘Every morning for forty-one years. Three times, and then he’d say, “Up, Lavender.”’

She does not sign anything. Mr. Crewe sits staring at the table as if it had bitten him.

Nobody ever explains the knocks. You least of all, though you were standing by the door the whole time, and you saw.`},

endSigned:{end:'signed',sc:{k:'int',room:'seance',sitters:1,ghost:1},w:'The séance room',t:()=>`
The voice comes up from nowhere, deep and hollow and full of love.

‘Margaret. Margaret, it is Edward. I am at peace. Sign, my dear. Do as Mr. Crewe asks of you. Sign.’

Lady Ashdown signs. Her hand shakes so badly Mr. Crewe has to guide the pen.

Across the table, Beatrice looks straight at you in the red light. She knows. She knows, and she is twelve, and nobody will believe her.

In the spring the house at Richmond is sold. Mr. Crewe buys a carriage with yellow wheels. ${has('tube')||hd('deed')?'You leave Number Nine at Lady Day, with what you know folded up small inside you, like a letter you never posted.':'You stay at Number Nine another year, scrubbing the step for the guests.'}`},

endCaughtDeed:{end:'caught',sc:{k:'ext',walk:1},w:'Fenwick Square, in the fog',t:()=>`
You fold the deed inside your bodice and slip out. You have gone perhaps four steps across the hall when the study door opens behind you.

Mr. Crewe is a careful man. A careful man always looks at his desk.

He finds it on you in front of the whole household, and Cook, who likes you, has to look away. He does not send for a constable. He does not need to. He simply walks you to the front door and puts you out into the fog without your wages, your box or your coat.

At nine o’clock, behind the closed door of Number Nine, Lady Ashdown signs a fresh copy.

You walk all the way to your aunt’s in Southwark, thinking. Next time, you will put everything back exactly as it was.`},

endCaught:{end:'caught',sc:{k:'ext',walk:1},w:'Fenwick Square, in the fog',t:()=>`
You get the curtain halfway back before a hand closes round your wrist like a cold iron ring.

‘The girl is hysterical,’ says Mr. Crewe pleasantly, to the table. ‘The spirits sometimes affect the servants so. Do forgive us.’

He walks you to the front door without letting go, and puts you out into the fog without your wages, your box or your coat.

Behind the closed door of Number Nine, you suppose, the voice comes up the pipe at last, and Lady Ashdown signs.

You walk all the way to your aunt’s in Southwark in the fog, and you are nearly there before you notice that you are not crying at all. You are thinking. Mr. Crewe has not seen the last of you.`}
}
});
