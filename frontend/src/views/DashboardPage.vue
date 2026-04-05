<template>
  <div class="container dashboard">
    <div class="filters card">
      <select v-model="filters.year">
        <option v-for="y in years" :key="y" :value="y">{{ y }}</option>
      </select>
      <select v-model="filters.region">
        <option value="">Все регионы</option>
        <option v-for="r in regions" :key="r" :value="r">{{ r }}</option>
      </select>
      <select v-model="filters.sector">
        <option value="">Все секторы</option>
        <option v-for="s in sectors" :key="s" :value="s">{{ s }}</option>
      </select>
      <button class="btn-primary" @click="loadData">Применить</button>
    </div>

    <div class="widgets-row">
      <StatWidget title="Ср. зп выпускников" :value="widgets.avgSalary" suffix=" ₽" />
      <StatWidget title="Процент трудоустройства" :value="widgets.employmentRate" suffix="%" />
      <StatWidget title="Всего выпускников" :value="widgets.totalGraduates" />
      <StatWidget title="Топ работодатель" :value="widgets.topEmployer" />
    </div>

    <div class="tabs">
      <button v-for="tab in tabs" :key="tab.key" @click="activeTab = tab.key" :class="{ active: activeTab === tab.key }">{{ tab.label }}</button>
    </div>

    <div v-if="activeTab === 'trends'" class="card">
      <LineChart :options="trendsChart" />
    </div>
    <div v-else-if="activeTab === 'employmentByYear'" class="card">
      <BarChart :options="employmentByYearChart" />
    </div>
    <div v-else-if="activeTab === 'industries'" class="card">
      <PieChart :options="industriesChart" />
    </div>
    <div v-else-if="activeTab === 'directions'" class="card">
      <div class="directions-placeholder">Таблица направлений подготовки (в разработке)</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue'
import StatWidget from '@/components/ui/StatWidget.vue'
import LineChart from '@/components/charts/LineChart.vue'
import BarChart from '@/components/charts/BarChart.vue'
import PieChart from '@/components/charts/PieChart.vue'
import { getDashboardFilters, getDashboardWidgets, getTrends, getEmploymentByYear, getIndustries } from '@/api/dashboard'
import type { DashboardFilters, WidgetsData } from '@/types'

const filters = reactive<DashboardFilters>({ year: 2024, region: '', sector: '' })
const years = [2020, 2021, 2022, 2023, 2024]
const regions = ref<string[]>([])
const sectors = ref<string[]>([])
const widgets = ref<WidgetsData>({ avgSalary: 0, employmentRate: 0, totalGraduates: 0, topEmployer: '' })
const activeTab = ref('trends')
const tabs = [
  { key: 'trends', label: 'Динамика выпускников' },
  { key: 'employmentByYear', label: 'Трудоустройство по годам' },
  { key: 'industries', label: 'Отрасли' },
  { key: 'directions', label: 'Направления' }
]

// Используем any для опций графиков, чтобы избежать конфликта типов ECharts
const trendsChart = ref<any>({})
const employmentByYearChart = ref<any>({})
const industriesChart = ref<any>({})

async function loadData() {
      const widgetsData = await getDashboardWidgets(filters)
      console.log('📊 widgetsData from API:', widgetsData)
      widgets.value = widgetsData
  try {
    const widgetsData = await getDashboardWidgets(filters)
    widgets.value = widgetsData

    const trendsData = await getTrends(filters)
    trendsChart.value = {
      xAxis: { type: 'category', data: trendsData.map(t => t.year) },
      yAxis: { type: 'value', name: 'Количество выпускников' },
      series: [{ type: 'line', data: trendsData.map(t => t.graduates_count), smooth: true, lineStyle: { color: 'var(--primary)' } }]
    }

    const empData = await getEmploymentByYear(filters)
    employmentByYearChart.value = {
      xAxis: { type: 'category', data: empData.map(e => e.year) },
      yAxis: { type: 'value', name: 'Трудоустройство (%)' },
      series: [{ type: 'bar', data: empData.map(e => e.rate), itemStyle: { color: 'var(--primary-light)' } }]
    }

    const indData = await getIndustries(filters)
    industriesChart.value = {
      tooltip: { trigger: 'item' },
      series: [{ type: 'pie', data: indData.map(i => ({ name: i.name, value: i.percent })), radius: '50%' }]
    }
  } catch (error) {
    console.error('Ошибка загрузки дашборда:', error)
  }
}

onMounted(async () => {
  try {
    const { regions: regs, sectors: secs } = await getDashboardFilters()
    regions.value = regs
    sectors.value = secs
    await loadData()
  } catch (error) {
    console.error('Ошибка загрузки фильтров:', error)
  }
})
</script>

<style scoped>
.dashboard { padding: 2rem 0; }
.filters { display: flex; gap: 1rem; margin-bottom: 1.5rem; flex-wrap: wrap; align-items: center; }
.widgets-row { display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; margin-bottom: 2rem; }
.tabs { display: flex; gap: 1rem; margin-bottom: 1.5rem; border-bottom: 1px solid var(--gray-border); }
.tabs button { background: none; border: none; padding: 0.5rem 1rem; cursor: pointer; font-weight: 500; color: var(--text-muted); }
.tabs button.active { color: var(--primary); border-bottom: 2px solid var(--primary); }
.directions-placeholder { text-align: center; padding: 2rem; color: var(--text-muted); }
</style>