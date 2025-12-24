<script setup>
import { ref, onMounted } from 'vue'
import { useMovieStore } from '../stores/movies'
import { useAuthStore } from '../stores/auth'

const store = useMovieStore()
const auth = useAuthStore()

// Поля фільтрів
const search = ref('')
const genre = ref('')
const director = ref('')
const currentPage = ref(1)

// Функція для завантаження конкретної сторінки
const load = (page) => {
    store.fetchMovies({
        title: search.value,
        genre: genre.value,
        director: director.value
    }, page)
    currentPage.value = page
}

// Коли тиснемо "Шукати" - завжди йдемо на 1 сторінку
const searchFirstPage = () => {
    load(1)
}

// Перемикання сторінок
const changePage = (newPage) => {
    if (newPage > 0) load(newPage)
}

const reset = () => {
    search.value = ''
    genre.value = ''
    director.value = ''
    load(1)
}

onMounted(() => load(1))
</script>

<template>
  <table width="100%" border="0" cellspacing="0" cellpadding="5">
    <tbody>
      <tr>
        <td width="200" valign="top" class="sidebar">

          <div class="box" v-if="auth.isAdmin" style="margin-bottom: 15px; border-color: red;">
            <div class="header" style="background: #cc0000;">>> Адмін-панель</div>
            <div class="menu-content" style="text-align: center; padding: 10px;">
              <router-link to="/add">
                <button style="width: 100%; font-weight: bold; color: darkred;">
                  [ + ] Додати новий фільм
                </button>
              </router-link>
            </div>
          </div>

          <div class="box">
            <div class="header">📂 Категорії</div>
            <div class="menu-content">
               <input v-model="genre" placeholder="Введіть жанр..." class="side-input">
               <button @click="searchFirstPage" style="width:100%">Фільтрувати</button>
            </div>
          </div>

          <br>

          <div class="box">
              <div class="header">👤 Режисери</div>
              <div class="menu-content">
                  <input v-model="director" placeholder="Введіть прізвище..." class="side-input">
                  <button @click="searchFirstPage" style="width:100%">Фільтрувати</button>
              </div>
          </div>
        </td>

        <td valign="top">

          <div class="box">
              <div class="header">🔍 Пошук по каталогу</div>
              <div class="search-bar">
                Назва: <input v-model="search" placeholder="Термінатор...">
                <button @click="searchFirstPage">Знайти</button>
                <button @click="reset">Скинути все</button>
              </div>
          </div>

          <br>

          <div class="box">
              <div class="header">
                  Список релізів (Всього: {{ store.count }})
              </div>
              <table width="100%" cellspacing="1" class="retro-table">
                <thead>
                  <tr class="thead">
                     <th>Назва</th><th>Рік</th><th>Жанр</th><th>Режисер</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="m in store.movies" :key="m.id" class="row">
                     <td>
                        <router-link :to="'/movie/'+m.id" class="link">🎥 {{ m.title }}</router-link>
                     </td>
                     <td align="center">{{ m.release_year }}</td>
                     <td align="center">{{ m.genre }}</td>
                     <td align="center">{{ m.director }}</td>
                  </tr>
                </tbody>
              </table>

              <div v-if="!store.movies.length" class="pad">Фільмів не знайдено...</div>

              <div class="pagination-bar" v-if="store.count > 0">
                 <button @click="changePage(currentPage - 1)" :disabled="!store.previous">
                    &laquo; Попередня
                 </button>

                 <span class="page-num">Сторінка {{ currentPage }}</span>

                 <button @click="changePage(currentPage + 1)" :disabled="!store.next">
                    Наступна &raquo;
                 </button>
              </div>

          </div>
        </td>
      </tr>
    </tbody>
  </table>
</template>

<style scoped>
.box { border: 1px solid #336699; background: #fff; }
.header { background: #336699; color: #fff; padding: 4px; font-weight: bold; font-size: 12px; }
.search-bar { padding: 10px; background: #f0f5fa; border-bottom: 1px solid #ccc; }

.sidebar { padding-right: 10px; }
.menu-content { padding: 5px; background: #f7f7f7; }
.side-input { width: 90%; margin-bottom: 5px; box-sizing: border-box; }

.retro-table { background: #ccc; font-size: 11px; }
.thead th { background: #5c87b2; color: #fff; padding: 4px; }
.row td { background: #fff; padding: 4px; }
.row:hover td { background: #ffffe0; }
.link { font-weight: bold; color: #003366; text-decoration: none; }
.pad { padding: 15px; text-align: center; }

/* Стилі для пагінації */
.pagination-bar {
    background: #eef;
    padding: 8px;
    text-align: center;
    border-top: 1px solid #ccc;
}
.page-num {
    font-weight: bold;
    margin: 0 15px;
    color: #336699;
}
button { cursor: pointer; }
button:disabled { color: #999; cursor: default; }
</style>