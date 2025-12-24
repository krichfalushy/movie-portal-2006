<script setup>
import { ref, onMounted, reactive } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'

const route = useRoute()
const router = useRouter()
const auth = useAuthStore()

const form = reactive({
  title: '',
  description: '',
  release_year: '',
  genre: '',
  director: ''
})

onMounted(async () => {
  // 1. Якщо не залогінений, викидаємо
  if (!auth.isAuthenticated) {
    alert("Доступ заборонено")
    await router.push('/')
    return
  }

  // 2. Завантажуємо поточні дані фільму
  try {
    const res = await axios.get(`/api/movies/${route.params.id}/`)
    Object.assign(form, res.data) // Заповнюємо форму даними з бази
  } catch (e) {
    alert("Помилка завантаження")
    await router.push('/')
  }
})

const updateMovie = async () => {
  try {
    await axios.put(`/api/movies/${route.params.id}/`, form)
    alert("Зміни збережено!")
    await router.push(`/movie/${route.params.id}`) // Повертаємось на перегляд
  } catch (e) {
    alert("Помилка збереження (можливо, ви не Адмін)")
  }
}
</script>

<template>
  <div class="box">
    <div class="header">>> Редагування фільму</div>
    <div class="pad">
      <form @submit.prevent="updateMovie">
        <table width="100%" class="form-table">
          <tbody>
          <tr>
            <td width="100"><b>Назва:</b></td>
            <td><input v-model="form.title" required style="width: 100%"></td>
          </tr>
          <tr>
            <td><b>Рік:</b></td>
            <td><input v-model="form.release_year" type="number" required></td>
          </tr>
          <tr>
            <td><b>Жанр:</b></td>
            <td><input v-model="form.genre" required placeholder="Drama, Action..."></td>
          </tr>
          <tr>
            <td><b>Режисер:</b></td>
            <td><input v-model="form.director" required></td>
          </tr>
          <tr>
            <td valign="top"><b>Опис:</b></td>
            <td><textarea v-model="form.description" rows="10" style="width: 100%"></textarea></td>
          </tr>
          </tbody>
        </table>

        <br>
        <div style="text-align: center;">
          <button type="submit">💾 Зберегти зміни</button>
          <button type="button" @click="router.back()">Скасувати</button>
        </div>
      </form>
    </div>
  </div>
</template>

<style scoped>
.box { border: 1px solid #336699; background: #fff; }
.header { background: #336699; color: #fff; padding: 5px; font-weight: bold; }
.pad { padding: 15px; }
.form-table td { padding: 5px; }
button { margin: 5px; padding: 5px 15px; cursor: pointer; font-weight: bold; }
</style>