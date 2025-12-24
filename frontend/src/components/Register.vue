<script setup>
import { reactive } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'

const router = useRouter()
const form = reactive({
  username: '',
  email: '',
  password: ''
})

const register = async () => {
  try {
    // Відправляємо дані на Djoser ендпоінт реєстрації
    await axios.post('/api/auth/users/', form)

    alert('Реєстрація успішна! Тепер ви можете увійти.')
    await router.push('/login')
  } catch (error) {
    console.error(error)

    let msg = 'Помилка реєстрації.'
    if (error.response && error.response.data) {
        // Перетворення об'єкту помилок у текст
        msg += ' ' + JSON.stringify(error.response.data)
    }
    alert(msg)
  }
}
</script>

<template>
  <div class="box">
    <div class="header">Реєстрація</div>
    <div class="pad">
      <form @submit.prevent="register">
         <div class="form-group">
            <label>Логін:</label>
            <input v-model="form.username" required>
         </div>

         <div class="form-group">
            <label>Email:</label>
            <input v-model="form.email" type="email" required>
         </div>

         <div class="form-group">
            <label>Пароль:</label>
            <input v-model="form.password" type="password" required>
         </div>

         <br>
         <button type="submit">Зареєструватися</button>
      </form>
    </div>
  </div>
</template>

<style scoped>
.box {
    border: 1px solid #336699;
    background: #fff;
    width: 350px;
    margin: 20px auto;
}
.header {
    background: #336699;
    color: #fff;
    padding: 5px;
    font-weight: bold;
}
.pad {
    padding: 20px;
    text-align: center;
}
.form-group {
    margin-bottom: 10px;
    text-align: left;
    padding-left: 20px;
}
label {
    display: inline-block;
    width: 80px;
    font-weight: bold;
}
input {
    border: 1px solid #999;
    padding: 2px;
    width: 180px;
}
button {
    background: #eee;
    border: 1px solid #336699;
    padding: 5px 15px;
    cursor: pointer;
    font-weight: bold;
}
</style>