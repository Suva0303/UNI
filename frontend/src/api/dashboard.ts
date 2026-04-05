import api from './axios'
import type { DashboardFilters, WidgetsData, TrendPoint } from '@/types'

export async function getMainDashboard(): Promise<{
  total_universities: number
  avg_salary: number
  employment_rate: number
  total_graduates_current_year: number
  top_employer?: string
}> {
  const response = await api.get('/dashboard/main')
  return response.data
}

export async function getDashboardWidgets(filters: DashboardFilters): Promise<WidgetsData> {
  const response = await api.get('/dashboard/widgets', { params: filters })
  return response.data
}

export async function getTrends(filters: DashboardFilters): Promise<TrendPoint[]> {
  const response = await api.get('/dashboard/trends', { params: filters })
  return response.data
}

export async function getEmploymentByYear(filters: DashboardFilters): Promise<{ year: number; rate: number }[]> {
  const response = await api.get('/dashboard/employment-by-year', { params: filters })
  return response.data
}

export async function getIndustries(filters: DashboardFilters): Promise<{ name: string; percent: number }[]> {
  const response = await api.get('/dashboard/industries', { params: filters })
  return response.data
}

export async function getDashboardFilters(): Promise<{ regions: string[]; sectors: string[] }> {
  const response = await api.get('/dashboard/filters')
  return response.data
}