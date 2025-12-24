import { defineStore } from 'pinia'
import axios from 'axios'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    token: localStorage.getItem('token') || null,
    username: localStorage.getItem('username') || null,
    isAdmin: false // За замовчуванням false
  }),
  getters: {
    isAuthenticated: (state) => !!state.token
  },
  actions: {
    async fetchUser() {
      if (!this.token) return

      try {
        axios.defaults.headers.common['Authorization'] = `JWT ${this.token}`

        const res = await axios.get('/api/profile/')

        this.isAdmin = res.data.is_staff
        this.username = res.data.username

        localStorage.setItem('isAdmin', this.isAdmin)

      } catch (e) {
        console.error("Помилка перевірки юзера", e)

        this.logout()
      }
    },

    async login(username, password) {
      try {
        const res = await axios.post('/api/auth/jwt/create/', { username, password })
        this.token = res.data.access

        localStorage.setItem('token', this.token)
        axios.defaults.headers.common['Authorization'] = `JWT ${this.token}`

        await this.fetchUser()

        return true
      } catch (e) { return false }
    },

    logout() {
      this.token = null
      this.username = null
      this.isAdmin = false
      localStorage.removeItem('token')
      localStorage.removeItem('isAdmin')
      delete axios.defaults.headers.common['Authorization']
    }
  }
})
