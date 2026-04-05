<template>
  <div class="container articles">
    <h1>Новости и аналитика</h1>
    <p class="subtitle">Экспертные материалы о трудоустройстве выпускников и рынке труда</p>
    
    <div class="filters">
      <input v-model="searchQuery" placeholder="Поиск статей..." class="search-input" />
      <div class="category-filters">
        <button v-for="cat in categories" :key="cat" @click="selectedCategory = cat" :class="{ active: selectedCategory === cat }" class="category-btn">{{ cat }}</button>
      </div>
    </div>

    <div class="articles-grid">
      <ArticleCard v-for="article in filteredArticles" :key="article.id" :article="article" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import ArticleCard from '@/components/ui/ArticleCard.vue'
import { getArticles } from '@/api/articles'
import type { Article } from '@/types'

const allArticles = ref<Article[]>([])
const searchQuery = ref('')
const selectedCategory = ref('Все')

const categories = ['Все', 'Аналитика', 'Рейтинги', 'Советы', 'Новости', 'Тренды', 'Исследования']

const filteredArticles = computed(() => {
  let result = allArticles.value
  if (selectedCategory.value !== 'Все') {
    result = result.filter(a => a.category === selectedCategory.value)
  }
  if (searchQuery.value) {
    const q = searchQuery.value.toLowerCase()
    result = result.filter(a => a.title.toLowerCase().includes(q) || a.summary.toLowerCase().includes(q))
  }
  return result
})

onMounted(async () => {
  try {
    allArticles.value = await getArticles()
  } catch (error) {
    console.error('Ошибка загрузки статей:', error)
  }
})
</script>

<style scoped>
.articles { padding: 2rem 0; }
.subtitle { color: var(--text-muted); margin-bottom: 2rem; }
.filters { display: flex; flex-direction: column; gap: 1rem; margin-bottom: 2rem; }
.search-input { padding: 0.5rem 1rem; border: 1px solid var(--gray-border); border-radius: 2rem; max-width: 300px; }
.category-filters { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.category-btn { background: white; border: 1px solid var(--gray-border); padding: 0.3rem 1rem; border-radius: 2rem; cursor: pointer; transition: all 0.2s; }
.category-btn.active { background: var(--primary); color: white; border-color: var(--primary); }
.articles-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(300px, 1fr)); gap: 1.5rem; }
</style>