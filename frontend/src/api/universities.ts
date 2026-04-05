import api from './axios'
import type { University } from '@/types'

export async function getUniversities(): Promise<University[]> {
  const response = await api.get('/universities')
  return response.data
}

export async function getTopUniversities(): Promise<{ name: string; employed_count: number }[]> {
  const response = await api.get('/universities/top')
  return response.data
}

export async function getRegionalEmployment(): Promise<{ region: string; employed_count: number }[]> {
  const response = await api.get('/universities/regional-employment')
  return response.data
}

export async function getCities(): Promise<string[]> {
  const response = await api.get('/universities/cities')
  return response.data
}