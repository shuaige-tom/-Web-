import { createApp } from 'vue'
import App from './App.vue'
import router from './router/index.js'
import axios from 'axios'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
// 引入Element Plus图标
import * as ElementPlusIconsVue from '@element-plus/icons-vue'

const app = createApp(App)

// 注册所有Element Plus图标
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, component)
}

// 全局配置axios
axios.defaults.baseURL = 'http://127.0.0.1:8000'
axios.defaults.timeout = 10000
// 请求拦截器（添加token，公司展示可扩展登录逻辑）
axios.interceptors.request.use(
  config => {
    // 可添加token逻辑：config.headers.Authorization = localStorage.getItem('token')
    return config
  },
  error => Promise.reject(error)
)
// 响应拦截器（统一错误处理）
axios.interceptors.response.use(
  response => response,
  error => {
    ElMessage.error('接口请求失败：' + (error.response?.data?.detail || error.message))
    return Promise.reject(error)
  }
)

app.use(router)
app.use(ElementPlus)
app.config.globalProperties.$axios = axios
app.mount('#app')