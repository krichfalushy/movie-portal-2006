<script setup>
import { reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const auth = useAuthStore()

const form = reactive({
  title: '',
  description: '',
  release_year: '',
  genre: '',
  director: ''
})

onMounted(() => {
  // Захист: якщо не адмін - викидаємо на головну
  if (!auth.isAdmin) {
    alert("Тільки для адміністраторів!")
    router.push('/')
  }
})

const createMovie = async () => {
  try {
    await axios.post('/api/movies/', form)
    alert("Фільм успішно додано!")
    await router.push('/')
  } catch (e) {
    console.error(e)
    alert("Помилка при створенні. Перевірте дані.")
  }
}
</script>

<template>
  <div class="box">
    <div class="header">Додати новий фільм</div>
    <div class="pad">
      <form @submit.prevent="createMovie">
        <table width="100%" class="form-table">
          <tbody>
          <tr>
            <td width="100"><b>Назва:</b></td>
            <td><input v-model="form.title" required style="width: 100%" placeholder="Введіть назву..."></td>
          </tr>
          <tr>
            <td><b>Рік:</b></td>
            <td><input v-model="form.release_year" type="number" required placeholder="2006"></td>
          </tr>
          <tr>
            <td><b>Жанр:</b></td>
            <td><input v-model="form.genre" required placeholder="Drama, Action..."></td>
          </tr>
          <tr>
            <td><b>Режисер:</b></td>
            <td><input v-model="form.director" required placeholder="Прізвище режисера..."></td>
          </tr>
          <tr>
            <td valign="top"><b>Опис:</b></td>
            <td><textarea v-model="form.description" rows="10" style="width: 100%"></textarea></td>
          </tr>
          </tbody>
        </table>

        <br>
        <div style="text-align: center;">
          <button type="submit">💾 Створити запис</button>
          <button type="button" @click="router.push('/')">Скасувати</button>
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