<script setup>
import { useIsSlideActive } from '@slidev/client'
defineProps({
  label: String,
  value: { type: Number, required: true },
  max: { type: Number, required: true },
  text: { type: String, default: '' },
  color: { type: String, default: 'var(--us)' },
  delay: { type: Number, default: 0 },
})
const active = useIsSlideActive()
</script>

<template>
  <div class="bar">
    <div class="bar-l">{{ label }}</div>
    <div class="bar-track">
      <div class="bar-fill" :style="{ width: active ? (value / max * 100) + '%' : '0%', background: color, transitionDelay: delay + 'ms' }">
        <span :class="{ out: value / max < 0.15 }" :style="{ opacity: active ? 1 : 0, transitionDelay: (delay + 1100) + 'ms' }">{{ text }}</span>
      </div>
    </div>
  </div>
</template>

<style>
.bar { display: flex; align-items: center; gap: .9rem; margin: .7rem 0; min-height: 3rem; }
.bar-l { width: 8.6rem; flex: none; font-size: 1rem; font-weight: 800; letter-spacing: .08em; text-transform: uppercase; opacity: .8; }
.bar-track { flex: 1; height: 3rem; background: #ffffff10; border-radius: 8px; overflow: hidden; }
.bar-fill { height: 100%; border-radius: 8px; display: flex; align-items: center; justify-content: flex-end; padding-right: .6rem; min-width: 0;
  transition: width 1.4s cubic-bezier(.2,.9,.2,1); box-shadow: 0 0 22px -4px currentColor; }
.bar-fill { position: relative; }
.bar-fill span.out { position: absolute; left: 100%; padding-left: .6rem; }
.bar-fill span { font-weight: 900; font-size: 1.2rem; color: #fff; white-space: nowrap; transition: opacity .5s ease; text-shadow: 0 1px 6px #0008; }
</style>
