import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { University } from '@/types'
import { getUniversities } from '@/api/universities'

export const useUniversitiesStore = defineStore('universities', () => {
  const list = ref<University[]>([])
  const loading = ref(false)

  async function fetchAll() {
    loading.value = true
    try {
      list.value = await getUniversities()
    } finally {
      loading.value = false
    }
  }

  return { list, loading, fetchAll }
})