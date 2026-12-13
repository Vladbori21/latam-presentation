<script setup>
import { watch } from 'vue'
import { useNav } from '@slidev/client'
const { currentPage } = useNav()
const variants = ['zoom', 'rise', 'wipe', 'zoom', 'flash', 'rise', 'wipe', 'zoom', 'rise', 'flash']
watch(currentPage, (p) => { document.documentElement.dataset.vt = variants[(p - 1) % variants.length] }, { immediate: true })
</script>
<template>
  <div class="film"><div class="grain"></div><div class="vignette"></div></div>
</template>
<style>
.film { position: absolute; inset: 0; pointer-events: none; z-index: 100; overflow: hidden; }
.grain { position: absolute; inset: -50%; opacity: .08; mix-blend-mode: overlay; animation: grain .6s steps(6) infinite;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"); }
@keyframes grain { 0%{transform:translate(0,0)} 20%{transform:translate(-4%,3%)} 40%{transform:translate(3%,-5%)} 60%{transform:translate(-5%,-2%)} 80%{transform:translate(4%,4%)} 100%{transform:translate(0,0)} }
.vignette { position: absolute; inset: 0; background: radial-gradient(ellipse at center, transparent 60%, #0008 100%); }
</style>
