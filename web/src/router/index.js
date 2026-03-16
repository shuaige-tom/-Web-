import { createRouter, createWebHistory } from 'vue-router'
// 所有路径统一改成 ../views/ （回到src目录再找views）
import Login from '../views/Login.vue'
import AgriProductList from '../views/AgriProductList.vue'
import LogisticsOrderList from '../views/LogisticsOrderList.vue'
import Trace from '../views/Trace.vue'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', name: 'Login', component: Login },
  { path: '/product', name: 'AgriProduct', component: AgriProductList },
  { path: '/order', name: 'LogisticsOrder', component: LogisticsOrderList },
  { path: '/trace', name: 'Trace', component: Trace }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

// 登录守卫
router.beforeEach((to, from, next) => {
  const isLogin = localStorage.getItem('token')
  if (to.path !== '/login' && !isLogin) {
    next('/login')
  } else {
    next()
  }
})

export default router