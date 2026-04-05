<template>
  <div class="stat-widget card">
    <div class="stat-widget__title">{{ title }}</div>
    <div class="stat-widget__value">{{ formattedValue }}</div>
    <div v-if="subtext" class="stat-widget__sub">{{ subtext }}</div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps<{
  title: string
  value: number | string
  subtext?: string
  suffix?: string
}>()

const formattedValue = computed(() => {
  console.log('StatWidget', props.title, props.value)
  if (typeof props.value === 'number') {
    return props.value.toLocaleString('ru-RU') + (props.suffix || '')
  }
  return props.value
})
</script>

<style scoped>
.stat-widget {
  text-align: center;
}
.stat-widget__title {
  font-size: 0.875rem;
  color: var(--text-muted);
  margin-bottom: 0.5rem;
}
.stat-widget__value {
  font-size: 2rem;
  font-weight: 700;
  color: var(--primary-dark);
}
.stat-widget__sub {
  font-size: 0.75rem;
  color: var(--text-muted);
  margin-top: 0.25rem;
}
</style>