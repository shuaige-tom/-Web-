<template>
  <div class="login-container">
    <div class="login-box">
      <h2>农产品物流管理系统</h2>
      <form @submit.prevent="login">
        <div class="form-item">
          <label>用户名：</label>
          <input v-model="form.username" type="text" required placeholder="请输入用户名" />
        </div>
        <div class="form-item">
          <label>密码：</label>
          <input v-model="form.password" type="password" required placeholder="请输入密码" />
        </div>
        <div class="form-item">
          <label>角色：</label>
          <select v-model="form.role" required>
            <option value="admin">管理员</option>
            <option value="logistics">物流员</option>
            <option value="customer">客户</option>
          </select>
        </div>
        <button type="submit" class="login-btn">登录</button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const form = ref({
  username: '',
  password: '',
  role: 'admin'
})

const login = () => {
  if (form.value.username && form.value.password) {
    localStorage.setItem('token', 'mock-token')
    localStorage.setItem('role', form.value.role)
    router.push('/product')
  } else {
    alert('请输入用户名和密码！')
  }
}
</script>

<style scoped>
.login-container {
  display: flex;
  align-items: center;
  justify-content: center;
  height: 100vh;
  background: #f5f7fa;
}
.login-box {
  background: #fff;
  padding: 40px;
  border-radius: 8px;
  box-shadow: 0 2px 12px rgba(0,0,0,0.1);
  width: 400px;
}
.login-box h2 {
  text-align: center;
  margin-bottom: 30px;
  color: #409eff;
}
.form-item {
  margin-bottom: 20px;
}
.form-item label {
  display: block;
  margin-bottom: 5px;
  font-weight: 500;
}
.form-item input, .form-item select {
  width: 100%;
  padding: 10px;
  border: 1px solid #e6e6e6;
  border-radius: 4px;
}
.login-btn {
  width: 100%;
  padding: 10px;
  background: #409eff;
  color: #fff;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
}
.login-btn:hover {
  background: #66b1ff;
}
</style>