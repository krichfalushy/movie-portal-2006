import { defineStore } from 'pinia'
import axios from 'axios'

export const useMovieStore = defineStore('movies', {
  state: () => ({
    movies: [],
    count: 0,       // Загальна кількість фільмів
    next: null,     // Посилання на наступну сторінку
    previous: null, // Посилання на попередню
    loading: false
  }),
  actions: {
    async fetchMovies(params = {}, page = 1) {
      this.loading = true
      try {
        // Додаємо номер сторінки до параметрів запиту
        const queryParams = { ...params, page }

        const res = await axios.get('/api/movies/', { params: queryParams })

        // Тепер фільми лежать в res.data.results
        this.movies = res.data.results
        this.count = res.data.count
        this.next = res.data.next
        this.previous = res.data.previous

      } catch (e) {
        console.error(e)
        this.movies = []
      } finally {
        this.loading = false
      }
    }
  }
})
