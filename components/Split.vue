<script setup>
const B = import.meta.env.BASE_URL.replace(/\/$/, '')
const u = (p) => (p && p.startsWith('/') ? B + p : p)
import { useIsSlideActive } from '@slidev/client'
defineProps({ left: String, right: String })
const active = useIsSlideActive()
</script>

<template>
  <div :class="['split', { on: active }]">
    <div class="half hl"><img :src="u(left)" /></div>
    <div class="half hr"><img :src="u(right)" /></div>
    <div class="slash"></div>
    <div class="split-shade"></div>
  </div>
</template>

<style>
.slidev-layout > .split { position: absolute !important; inset: 0; z-index: 0 !important; overflow: hidden; }
.half { position: absolute; inset: 0; transition: transform 1.4s cubic-bezier(.2,.9,.2,1), opacity 1s ease; opacity: 0; }
.half img { width: 100%; height: 100%; object-fit: cover; animation: kbin 22s ease-in-out infinite alternate; }
.hl { clip-path: polygon(0 0, 57% 0, 43% 100%, 0 100%); transform: translateX(-60%); }
.hr { clip-path: polygon(58% 0, 100% 0, 100% 100%, 44% 100%); transform: translateX(60%); }
.split.on .half { transform: none; opacity: 1; }
.slash { position: absolute; top: -10%; bottom: -10%; left: 50%; width: 4px; transform: translateX(-50%) rotate(14deg) scaleY(0); background: linear-gradient(var(--us), #fff, var(--cn)); box-shadow: 0 0 30px 6px #ffffff55; transition: transform 1s ease .9s; }
.split.on .slash { transform: translateX(-50%) rotate(14deg) scaleY(1); }
.split-shade { position: absolute; inset: 0; background: radial-gradient(ellipse at center, #05060fd8 20%, #05060f77 70%, #05060fbb 100%); }
</style>
