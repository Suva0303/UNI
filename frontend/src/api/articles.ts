import api from './axios'
import type { Article } from '@/types'

export async function getArticles(): Promise<Article[]> {
  const response = await api.get('/articles')
  return response.data
}

export async function getArticleById(id: number): Promise<Article> {
  const response = await api.get(`/articles/${id}`)
  return response.data
}

export async function getFreshArticles(limit = 3): Promise<Article[]> {
  const response = await api.get('/articles/fresh', { params: { limit } })
  return response.data
}