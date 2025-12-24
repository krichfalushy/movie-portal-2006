<script setup>
import { ref, onMounted } from 'vue'
import { useAuthStore } from '../stores/auth'
import { useRouter } from 'vue-router'

const u = ref('')
const p = ref('')
const auth = useAuthStore()
const router = useRouter()

// Захист від повторного логіну
onMounted(() => {
  if (auth.isAuthenticated) {
    router.push('/')
  }
})

const submit = async () => {
  if(await auth.login(u.value, p.value)) {
    await router.push('/')
  }
}
</script>

<template>
  <div class="box">
    <div class="header">Вхід</div>
    <div class="pad">
      <form @submit.prevent="submit">
         Логін: <input v-model="u" required><br><br>
         Пароль: <input v-model="p" type="password" required><br><br>
         <button>Увійти</button>

        <div style="margin-top: 15px; font-size: 10px;">
          Немає акаунту? <router-link to="/register">Зареєструватися</router-link>
        </div>

      </form>
    </div>
  </div>
</template>

<style scoped>
.box { border: 1px solid #369; background: #fff; width: 300px; margin: 20px auto; }
.header { background: #369; color: #fff; padding: 5px; }
.pad { padding: 20px; text-align: center; }
</style>