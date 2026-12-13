<script setup>
const B = import.meta.env.BASE_URL.replace(/\/$/, '')
const u = (p) => (p && p.startsWith('/') ? B + p : p)
import { useIsSlideActive } from '@slidev/client'
defineProps({
  src: { type: String, required: true },
  dim: { type: Number, default: 0.6 },
  tint: { type: String, default: '#05060f' },
})
const active = useIsSlideActive()
</script>

<template>
  <div :class="['bgp', { on: active }]">
    <img :src="u(src)" />
    <div class="bgp-shade" :style="{ background: `linear-gradient(90deg, ${tint}f2 0%, ${tint}${Math.round(dim * 255).toString(16).padStart(2, '0')} 55%, ${tint}55 100%)` }"></div>
  </div>
</template>

<style>
.slidev-layout > .bgp { position: absolute !important; inset: 0; z-index: 0 !important; overflow: hidden; opacity: 0; transition: opacity 1.2s ease; }
.bgp.on { opacity: 1; }
.bgp img { width: 100%; height: 100%; object-fit: cover; animation: kbin 24s ease-in-out infinite alternate; animation-play-state: paused; }
.bgp.on img { animation-play-state: running; }
.bgp-shade { position: absolute; inset: 0; }
</style>
