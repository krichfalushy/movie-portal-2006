<script setup>
import { onMounted } from 'vue'
import { useAuthStore } from './stores/auth'

const auth = useAuthStore()

// Як тільки сайт відкривається - перевіряємо юзера
onMounted(() => {
  if (auth.token) {
    auth.fetchUser()
  }
})
</script>

<template>
  <div class="main">
    <div class="banner">KINO PORTAL 2006</div>
    <div class="nav">
      <router-link to="/">[ Головна ]</router-link>
      <router-link v-if="!auth.isAuthenticated" to="/register">[ Реєстрація ]</router-link>
      <router-link v-if="!auth.isAuthenticated" to="/login">[ Вхід ]</router-link>

      <span v-else style="float: right; font-weight: normal;">
        Привіт, <b>{{ auth.username }}</b>! &nbsp;
        <a href="#" @click.prevent="auth.logout()" style="color: #cc0000;">[ Вихід ]</a>
      </span>
    </div>
    <div class="content">
       <router-view />
    </div>
    <div class="footer">(c) 2006 - 2025</div>
  </div>
</template>

<style>
body { background: #ddd; font-family: Verdana, sans-serif; font-size: 11px; margin: 0; }
.main { width: 800px; margin: 0 auto; background: #fff; border: 1px solid #000; }
.banner { background: #369; color: #fff; padding: 20px; font-size: 20px; font-weight: bold; }
.nav { background: #eee; padding: 5px; border-bottom: 1px solid #ccc; }
.nav a { margin-right: 10px; color: #000; text-decoration: none; font-weight: bold; }
.content { padding: 10px; min-height: 450px; }
.footer { background: #ccc; text-align: center; padding: 5px; }
button { background: #eee; border: 1px solid #999; cursor: pointer; }
input { border: 1px solid #999; }
</style>