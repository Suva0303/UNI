<template>
  <div class="article-card card" @click="goToArticle">
    <img v-if="article.image_url" :src="article.image_url" class="article-card__image" />
    <div class="article-card__content">
      <div class="article-card__category">{{ article.category }}</div>
      <h3 class="article-card__title">{{ article.title }}</h3>
      <p class="article-card__summary">{{ article.summary }}</p>
      <div class="article-card__date">{{ formattedDate }}</div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import type { Article } from '@/types'

const props = defineProps<{ article: Article }>()
const router = useRouter()

const formattedDate = computed(() => {
  return new Date(props.article.published_at).toLocaleDateString('ru-RU')
})

const goToArticle = () => {
  router.push(`/articles/${props.article.id}`)
}
</script>

<style scoped>
.article-card {
  cursor: pointer;
  transition: transform 0.2s, box-shadow 0.2s;
  overflow: hidden;
}
.article-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1);
}
.article-card__image {
  width: 100%;
  height: 160px;
  object-fit: cover;
  margin-bottom: 1rem;
}
.article-card__category {
  font-size: 0.75rem;
  color: var(--primary);
  text-transform: uppercase;
  margin-bottom: 0.5rem;
}
.article-card__title {
  font-size: 1.125rem;
  font-weight: 600;
  margin-bottom: 0.5rem;
}
.article-card__summary {
  font-size: 0.875rem;
  color: var(--text-muted);
  margin-bottom: 1rem;
}
.article-card__date {
  font-size: 0.75rem;
  color: var(--text-muted);
}
</style>