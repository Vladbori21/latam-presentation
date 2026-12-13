<script setup>
const B = import.meta.env.BASE_URL.replace(/\/$/, '')
const u = (p) => (p && p.startsWith('/') ? B + p : p)
import { useIsSlideActive } from '@slidev/client'
defineProps({
  src: { type: String, required: true },
  caption: { type: String, default: '' },
  delay: { type: Number, default: 0 },
  from: { type: String, default: 'left' },
  pos: { type: String, default: 'center' },
  kb: { type: String, default: 'in' },
  morph: { type: String, default: '' },
})
const active = useIsSlideActive()
</script>

<template>
  <figure :class="['ph', 'ph-' + from, { on: active || !!morph }]" :style="{ transitionDelay: active ? delay + 'ms' : '0ms', viewTransitionName: morph || 'none' }">
    <img :src="u(src)" :class="'kb-' + kb" :style="{ objectPosition: pos }" />
    <figcaption v-if="caption" :style="{ transitionDelay: active ? (delay + 700) + 'ms' : '0ms' }">{{ caption }}</figcaption>
  </figure>
</template>

<style>
.ph { position: relative; margin: 0; overflow: hidden; border-radius: 14px; box-shadow: 0 18px 50px #000a, 0 0 0 1px #ffffff22;
  transition: clip-path 1.1s cubic-bezier(.77,0,.18,1), transform 1.1s cubic-bezier(.2,.9,.25,1); }
.ph-left { clip-path: inset(0 100% 0 0); }
.ph-right { clip-path: inset(0 0 0 100%); }
.ph-up { clip-path: inset(100% 0 0 0); }
.ph-down { clip-path: inset(0 0 100% 0); }
.ph-circle { clip-path: circle(0% at 50% 50%); }
.ph.on { clip-path: inset(0 0 0 0 round 14px); }
.ph-circle.on { clip-path: circle(80% at 50% 50%); }
.ph img { width: 100%; height: 100%; object-fit: cover; display: block; animation: kbin 20s ease-in-out infinite alternate; animation-play-state: paused; }
.ph.on img { animation-play-state: running; }
.ph img.kb-out { animation-name: kbout; }
@keyframes kbin { from { transform: scale(1.02); } to { transform: scale(1.16) translate(-1.5%, -1%); } }
@keyframes kbout { from { transform: scale(1.18) translate(1.5%, 1%); } to { transform: scale(1.02); } }
.ph figcaption { position: absolute; left: 0; right: 0; bottom: 0; padding: 1.6rem .8rem .5rem; font-size: .62rem; font-weight: 600; letter-spacing: .03em;
  background: linear-gradient(transparent, #000c); opacity: 0; transform: translateY(14px); transition: opacity .6s ease, transform .6s ease; }
.ph.on figcaption { opacity: .95; transform: none; }
</style>
