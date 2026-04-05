<template>
  <div class="container universities">
    <div class="filters card">
      <input v-model="search" placeholder="Поиск вуза или города" class="search-input" />
      <select v-model="cityFilter">
        <option value="">Все города</option>
        <option v-for="c in cities" :key="c" :value="c">{{ c }}</option>
      </select>
      <select v-model="sortBy">
        <option value="rating">По рейтингу</option>
        <option value="salary">По зарплате</option>
        <option value="employment">По трудоустройству</option>
      </select>
    </div>
    <div class="table-wrapper card">
      <table class="universities-table">
        <thead>
          <tr><th>№</th><th>Название</th><th>Город</th><th>Ср. зарплата</th><th>Трудоустройство</th></tr>
        </thead>
        <tbody>
          <tr v-for="(uni, idx) in filteredUniversities" :key="uni.id">
            <td>{{ idx + 1 }}</td>
            <td>{{ uni.name }}</td>
            <td>{{ uni.city }}</td>
            <td>{{ uni.avg_salary ? uni.avg_salary.toLocaleString() + ' ₽' : '—' }}</td>
            <td>{{ uni.employment_rate ? uni.employment_rate + '%' : '—' }}</td>
          </tr>
        </tbody>
       </table>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { getUniversities, getCities } from '@/api/universities'
import type { University } from '@/types'

const allUniversities = ref<University[]>([])
const cities = ref<string[]>([])
const search = ref('')
const cityFilter = ref('')
const sortBy = ref<'rating' | 'salary' | 'employment'>('rating')

const filteredUniversities = computed(() => {
  let result = allUniversities.value.filter(u =>
    (!search.value || u.name.toLowerCase().includes(search.value.toLowerCase()) || u.city.toLowerCase().includes(search.value.toLowerCase())) &&
    (!cityFilter.value || u.city === cityFilter.value)
  )
  if (sortBy.value === 'salary') {
    result.sort((a, b) => (b.avg_salary || 0) - (a.avg_salary || 0))
  } else if (sortBy.value === 'employment') {
    result.sort((a, b) => (b.employment_rate || 0) - (a.employment_rate || 0))
  } else {
    result.sort((a, b) => (b.rating || 0) - (a.rating || 0))
  }
  return result
})

onMounted(async () => {
  try {
    allUniversities.value = await getUniversities()
    cities.value = [...new Set(allUniversities.value.map(u => u.city))]
  } catch (error) {
    console.error('Ошибка загрузки вузов:', error)
  }
})
</script>

<style scoped>
.universities { padding: 2rem 0; }
.filters { display: flex; gap: 1rem; margin-bottom: 1.5rem; flex-wrap: wrap; }
.search-input { padding: 0.5rem; border: 1px solid var(--gray-border); border-radius: 2rem; width: 250px; }
.universities-table { width: 100%; border-collapse: collapse; }
.universities-table th, .universities-table td { padding: 0.75rem; text-align: left; border-bottom: 1px solid var(--gray-border); }
.universities-table th { background-color: var(--gray-bg); font-weight: 600; }
.table-wrapper { overflow-x: auto; }
</style>