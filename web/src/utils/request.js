// src/utils/request.js
import axios from 'axios'

// 创建axios实例
const service = axios.create({
  baseURL: 'http://127.0.0.1:8000', // 统一配置baseURL
  timeout: 5000 // 请求超时时间
})

// 请求拦截器：自动携带token
service.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}` // 按后端要求格式携带
    }
    return config
  },
  (error) => Promise.reject(error)
)

// 响应拦截器：统一错误处理
service.interceptors.response.use(
  (response) => {
    // 直接返回响应数据，组件中无需再写res.data
    return response.data
  },
  (error) => {
    // 统一错误提示（替换alert）
    const errMsg = error.response?.data?.message || error.message || '请求失败'
    alert(`【错误】${errMsg}`) // 后续可替换为UI库的Message组件
    return Promise.reject(error)
  }
)

export default service