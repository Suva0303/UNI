<template>
  <div class="container article-page" v-if="article">
    <div class="card">
      <h1>{{ article.title }}</h1>
      <div class="meta">{{ article.category }} • {{ formattedDate }}</div>
      <div class="content" v-html="article.content"></div>
    </div>
  </div>
  <div v-else class="container">Загрузка...</div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRoute } from 'vue-router'
import { getArticleById } from '@/api/articles'
import type { Article } from '@/types'

const route = useRoute()
const article = ref<Article | null>(null)

const formattedDate = computed(() => {
  if (!article.value) return ''
  return new Date(article.value.published_at).toLocaleDateString('ru-RU')
})

onMounted(async () => {
  const id = Number(route.params.id)
  try {
    article.value = await getArticleById(id)
  } catch (error) {
    console.error('Ошибка загрузки статьи:', error)
  }
})
</script>

<style scoped>
.article-page { padding: 2rem 0; }
.meta { color: var(--text-muted); margin-bottom: 1rem; font-size: 0.875rem; }
.content { margin-top: 1.5rem; line-height: 1.6; }
</style>