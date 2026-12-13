<script setup>
import { useIsSlideActive } from '@slidev/client'
const active = useIsSlideActive()
</script>

<template>
  <svg :class="['imap', { on: active }]" viewBox="0 0 800 460" xmlns="http://www.w3.org/2000/svg">
    <defs>
      <radialGradient id="sea" cx="55%" cy="55%" r="70%"><stop offset="0" stop-color="#16315c" stop-opacity=".55" /><stop offset="1" stop-color="#05060f" stop-opacity="0" /></radialGradient>
      <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#ffffff22" /></pattern>
    </defs>
    <rect width="800" height="460" rx="18" fill="url(#sea)" />
    <rect width="800" height="460" rx="18" fill="url(#dots)" />
    <path class="land" d="M0 0 L205 0 Q225 60 200 110 Q238 160 222 215 Q258 255 236 300 Q205 340 150 350 Q70 372 0 360 Z" />
    <text x="60" y="170" class="lbl big cn">КИТАЙ</text>
    <path class="land isl" d="M705 8 Q660 70 610 108 Q575 134 548 164" />
    <path class="land isl" d="M486 288 Q480 330 470 384" />
    <ellipse class="land" cx="472" cy="236" rx="11" ry="27" transform="rotate(14 472 236)" />
    <ellipse class="land" cx="392" cy="402" rx="40" ry="26" />
    <path class="chain c1" pathLength="1" d="M712 4 C660 78 604 118 548 166 L472 236 L486 290 L470 384 L396 402" />
    <path class="chain c2" pathLength="1" d="M720 96 L738 262 L694 340" />
    <path class="nine" pathLength="1" d="M236 222 Q345 246 358 330 Q362 378 334 414" />
    <g class="pts">
      <circle class="pulse" cx="472" cy="236" r="8" /><circle class="pulse p2" cx="352" cy="338" r="8" /><circle class="pulse p3" cx="548" cy="166" r="8" />
    </g>
    <circle cx="738" cy="262" r="6" class="us" /><circle cx="590" cy="122" r="6" class="us" /><circle cx="486" cy="300" r="6" class="us" />
    <text x="450" y="206" class="lbl red" text-anchor="end">Тайвань</text>
    <text x="368" y="346" class="lbl red">Спратли</text>
    <text x="556" y="152" class="lbl red">Сенкаку</text>
    <text x="620" y="112" class="lbl">Япония / Окинава</text>
    <text x="500" y="316" class="lbl">Филиппины</text>
    <text x="750" y="282" class="lbl" text-anchor="end">Гуам</text>
    <text x="660" y="40" class="lbl blue">1-я цепь островов</text>
    <text x="752" y="190" class="lbl blue" text-anchor="end">2-я цепь</text>
    <text x="250" y="418" class="lbl red">«линия девяти пунктиров»</text>
    <text x="14" y="448" class="lbl small">Схема, не в масштабе</text>
  </svg>
</template>

<style scoped>
.imap { width: 100%; height: auto; }
.land { fill: #ffffff14; stroke: #ffffff44; stroke-width: 1.5; }
.isl { fill: none; stroke: #ffffff2e; stroke-width: 15; stroke-linecap: round; }
.chain { fill: none; stroke-width: 3.5; stroke-dasharray: 1; stroke-dashoffset: 1; stroke-linecap: round; transition: stroke-dashoffset 2.4s ease; }
.c1 { stroke: var(--us); filter: drop-shadow(0 0 6px var(--us)); }
.c2 { stroke: #8fc0ff; stroke-dasharray: .03 .02; stroke-dashoffset: 0; opacity: 0; transition: opacity 1.2s ease 2.2s; }
.on .c1 { stroke-dashoffset: 0; }
.on .c2 { opacity: 1; }
.nine { fill: none; stroke: var(--cn); stroke-width: 4; stroke-dasharray: .028 .022; stroke-dashoffset: 0; opacity: 0; filter: drop-shadow(0 0 6px var(--cn)); transition: opacity 1.4s ease 1.4s; }
.on .nine { opacity: 1; }
.pts { opacity: 0; transition: opacity .8s ease 3s; }
.on .pts { opacity: 1; }
.pulse { fill: var(--cn); transform-box: fill-box; transform-origin: center; animation: pulse 1.8s ease-out infinite; }
.p2 { animation-delay: .5s; } .p3 { animation-delay: 1s; }
@keyframes pulse { 0% { transform: scale(.6); opacity: 1; } 100% { transform: scale(3.2); opacity: 0; } }
.us { fill: var(--us); opacity: 0; transition: opacity .6s ease 3s; }
.on .us { opacity: 1; }
.lbl { font-size: 17px; font-weight: 700; fill: #e9ecff; opacity: 0; transition: opacity .8s ease 1.2s; }
.on .lbl { opacity: .95; }
.lbl.big { font-size: 26px; letter-spacing: .25em; font-weight: 900; }
.lbl.red, .lbl.cn { fill: #ff7a7a; } .lbl.blue { fill: #8fc0ff; }
.lbl.small { font-size: 11px; font-weight: 500; opacity: .5 !important; }
</style>
