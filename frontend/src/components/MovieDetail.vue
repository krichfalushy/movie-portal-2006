<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'
import { useAuthStore } from '../stores/auth'

const route = useRoute(); const router = useRouter(); const auth = useAuthStore()
const movie = ref(null)

onMounted(async () => {
   try { movie.value = (await axios.get(`/api/movies/${route.params.id}/`)).data }
   catch { await router.push('/') }
})
const del = async () => {
   if(confirm('Видалити?')) { await axios.delete(`/api/movies/${route.params.id}/`); await router.push('/') }
}
</script>

<template>
  <div class="box" v-if="movie">
    <div class="header">Перегляд: {{ movie.title }}</div>
    <table width="100%" class="retro-table">
      <thead>
      <tr>
        <td width="150" valign="top" class="user-col">
           <b>ADMIN</b><br><small>Moderator</small>
        </td>
        <td valign="top" class="post-col">
           <h2>{{ movie.title }} ({{ movie.release_year }})</h2>
           <hr>
           <b>Жанр:</b> {{ movie.genre }} <br>
           <b>Режисер:</b> {{ movie.director }} <br><br>
           <p>{{ movie.description }}</p>
           <hr>
           <router-link to="/">« Назад</router-link>
          <div v-if="auth.isAdmin" style="float:right">
            <router-link :to="'/edit/' + movie.id">
              <button style="color: blue; margin-right: 5px;">[✎] Редагувати</button>
            </router-link>

            <button @click="del" style="color:red">[x] Видалити</button>
          </div>
        </td>
      </tr>
      </thead>
    </table>
  </div>
</template>

<style scoped>
.box { border: 1px solid #369; background: #fff; }
.header { background: #369; color: #fff; padding: 5px; }
.user-col { background: #eef; padding: 10px; border-right: 1px solid #ccc; }
.post-col { background: #fff; padding: 15px; }
</style>