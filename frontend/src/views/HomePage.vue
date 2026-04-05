<template>
  <div class="container home">
    <div class="hero">
      <div class="hero__content">
        <h1>Отслеживайте успех выпускников по всей России</h1>
        <p class="hero__desc">
          Прозрачная аналитика трудоустройства вузов РФ. Сравнивайте университеты,
          изучайте зарплаты и находите лучшие программы.
        </p>
      </div>
      <div class="hero__widgets">
        <StatWidget title="Всего вузов" :value="totalUniversities" />
        <StatWidget title="Средняя зп выпускников" :value="avgSalary" suffix=" ₽" />
        <StatWidget title="Процент трудоустроенных" :value="employmentRate" suffix="%" />
        <StatWidget title="Выпускников в текущем году" :value="graduatesCurrentYear" />
      </div>
    </div>

    <div class="charts-row">
      <div class="card chart-card">
        <h3>Топ-10 вузов по количеству трудоустроенных</h3>
        <BarChart :options="topUniversitiesChart" />
      </div>
      <div class="card chart-card">
        <h3>Занятость по регионам</h3>
        <BarChart :options="regionalEmploymentChart" />
      </div>
    </div>

    <div class="articles-section">
      <h2>Свежие статьи</h2>
      <div class="articles-grid">
        <ArticleCard v-for="article in freshArticles" :key="article.id" :article="article" />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import StatWidget from '@/components/ui/StatWidget.vue'
import BarChart from '@/components/charts/BarChart.vue'
import ArticleCard from '@/components/ui/ArticleCard.vue'
import { getMainDashboard } from '@/api/dashboard'
import { getTopUniversities, getRegionalEmployment } from '@/api/universities'
import { getFreshArticles } from '@/api/articles'
import type { EChartsOption } from 'echarts'

const totalUniversities = ref(0)
const avgSalary = ref(0)
const employmentRate = ref(0)
const graduatesCurrentYear = ref(0)

const topUniversitiesChart = ref<EChartsOption>({})
const regionalEmploymentChart = ref<EChartsOption>({})
const freshArticles = ref<any[]>([])

onMounted(async () => {
  try {
    const dashboard = await getMainDashboard()
    totalUniversities.value = dashboard.total_universities
    avgSalary.value = dashboard.avg_salary
    employmentRate.value = dashboard.employment_rate
    graduatesCurrentYear.value = dashboard.total_graduates_current_year

    const topUnis = await getTopUniversities()
    topUniversitiesChart.value = {
      xAxis: { type: 'category', data: topUnis.map(u => u.name), axisLabel: { rotate: 45 } },
      yAxis: { type: 'value', name: 'Количество трудоустроенных' },
      series: [{ type: 'bar', data: topUnis.map(u => u.employed_count), itemStyle: { color: 'var(--primary)' } }]
    }

    const regions = await getRegionalEmployment()
    regionalEmploymentChart.value = {
      xAxis: { type: 'category', data: regions.map(r => r.region), axisLabel: { rotate: 45 } },
      yAxis: { type: 'value' },
      series: [{ type: 'bar', data: regions.map(r => r.employed_count), itemStyle: { color: 'var(--secondary)' } }]
    }

    freshArticles.value = await getFreshArticles()
  } catch (error) {
    console.error('Ошибка загрузки главной страницы:', error)
  }
})
</script>

<style scoped>
.home { padding: 2rem 0; }
.hero {
  display: flex;
  gap: 2rem;
  margin-bottom: 3rem;
  flex-wrap: wrap;
}
.hero__content { flex: 1; }
.hero__desc {
  font-size: 1.125rem;
  color: var(--text-muted);
  margin-top: 1rem;
}
.hero__widgets {
  flex: 1;
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 1rem;
}
.charts-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2rem;
  margin-bottom: 3rem;
}
.chart-card { padding: 1rem; }
.articles-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
  margin-top: 1rem;
}
</style>