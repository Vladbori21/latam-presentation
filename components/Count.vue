<script setup>
import { ref, watch } from 'vue'
import { useIsSlideActive } from '@slidev/client'
const props = defineProps({
  to: { type: Number, required: true },
  from: { type: Number, default: 0 },
  dur: { type: Number, default: 1800 },
  delay: { type: Number, default: 0 },
  decimals: { type: Number, default: 0 },
  prefix: { type: String, default: '' },
  suffix: { type: String, default: '' },
})
const active = useIsSlideActive()
const val = ref(props.from)
let raf = 0, t0 = 0, timer = 0
function run() {
  cancelAnimationFrame(raf); clearTimeout(timer)
  val.value = props.from
  timer = setTimeout(() => {
    t0 = performance.now()
    const step = (t) => {
      const k = Math.min(1, (t - t0) / props.dur)
      const e = 1 - Math.pow(1 - k, 4)
      val.value = props.from + (props.to - props.from) * e
      if (k < 1) raf = requestAnimationFrame(step)
    }
    raf = requestAnimationFrame(step)
  }, props.delay)
}
watch(active, (a) => { if (a) run(); else { cancelAnimationFrame(raf); clearTimeout(timer); val.value = props.from } }, { immediate: true })
const fmt = () => props.prefix + val.value.toFixed(props.decimals).replace('.', ',') + props.suffix
</script>

<template><span class="count">{{ fmt() }}</span></template>
