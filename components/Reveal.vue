<script setup>
import { useIsSlideActive } from '@slidev/client'
defineProps({
  delay: { type: Number, default: 0 },
  from: { type: String, default: 'up' },
  tag: { type: String, default: 'div' },
})
const active = useIsSlideActive()
</script>

<template>
  <component :is="tag" :class="['rv', 'rv-' + from, { on: active }]" :style="{ transitionDelay: active ? delay + 'ms' : '0ms' }">
    <slot />
  </component>
</template>

<style>
.rv { opacity: 0; transition: opacity .7s ease, transform .9s cubic-bezier(.2,.9,.25,1.1), filter .8s ease; }
.rv-up { transform: translateY(50px); }
.rv-down { transform: translateY(-120px); }
.rv-left { transform: translateX(-160px); }
.rv-right { transform: translateX(160px); }
.rv-zoom { transform: scale(.3); }
.rv-blur { filter: blur(18px); transform: scale(1.08); }
.rv-flip { transform: perspective(700px) rotateX(-80deg); transform-origin: top; }
.rv.on { opacity: 1; transform: none; filter: none; }
span.rv { display: inline-block; }
</style>
