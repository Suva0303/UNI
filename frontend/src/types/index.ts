export interface University {
  id: number
  name: string
  city: string
  rating?: number
  avg_salary?: number
  employment_rate?: number
}

export interface MainDashboard {
  total_universities: number
  avg_salary: number
  employment_rate: number
  total_graduates_current_year: number
  top_employer?: string
}

export interface TrendPoint {
  year: number
  graduates_count: number
}

export interface Article {
  id: number
  title: string
  summary: string
  content?: string
  published_at: string
  category: string
  image_url?: string
}

export interface DashboardFilters {
  year: number
  region: string
  sector: string
}

export interface WidgetsData {
  avgSalary: number
  employmentRate: number
  totalGraduates: number
  topEmployer: string
}