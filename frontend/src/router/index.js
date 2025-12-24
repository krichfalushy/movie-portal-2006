import { createRouter, createWebHistory } from 'vue-router'
import Catalog from '../components/MovieCatalog.vue'
import Detail from '../components/MovieDetail.vue'
import Login from '../components/Login.vue'
import Register from '../components/Register.vue'
import EditMovie from '../components/EditMovie.vue'
import AddMovie from '../components/AddMovie.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    { path: '/', component: Catalog },
    { path: '/movie/:id', component: Detail },
    { path: '/edit/:id', component: EditMovie },
    { path: '/login', component: Login },
    { path: '/register', component: Register },
    { path: '/add', component: AddMovie },
  ]
})
export default router
