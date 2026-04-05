import { createRouter, createWebHistory } from 'vue-router'
import HomePage from '../views/HomePage.vue'
import DashboardPage from '../views/DashboardPage.vue'
import UniversitiesPage from '../views/UniversitiesPage.vue'
import ArticlesPage from '../views/ArticlesPage.vue'
import ArticlePage from '../views/ArticlePage.vue'
import AboutPage from '../views/AboutPage.vue'

const routes = [
  { path: '/', name: 'home', component: HomePage },
  { path: '/dashboard', name: 'dashboard', component: DashboardPage },
  { path: '/universities', name: 'universities', component: UniversitiesPage },
  { path: '/articles', name: 'articles', component: ArticlesPage },
  { path: '/articles/:id', name: 'article', component: ArticlePage, props: true },
  { path: '/about', name: 'about', component: AboutPage }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router