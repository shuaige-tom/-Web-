<template>
  <div class="container">
    <div class="header">
      <h2>农产品管理</h2>
      <button class="btn-add" @click="openAddDialog">新增农产品</button>
    </div>
    <table class="table">
      <thead>
        <tr>
          <th>ID</th>
          <th>农产品名称</th>
          <th>产地</th>
          <th>单价(元/kg)</th>
          <th>存储类型</th>
          <th>操作</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="item in productList" :key="item.id">
          <td>{{ item.id }}</td>
          <td>{{ item.name }}</td>
          <td>{{ item.origin }}</td>
          <td>{{ item.price }}</td>
          <td>
            <span :class="item.category?.storage_type === 'perishable' ? 'tag-danger' : 'tag-success'">
              {{ item.category?.storage_type === 'perishable' ? '易腐' : '常温' }}
            </span>
          </td>
          <td>
            <button class="btn-edit" @click="openEditDialog(item)">编辑</button>
            <button class="btn-delete" @click="deleteProduct(item.id)">删除</button>
          </td>
        </tr>
      </tbody>
    </table>

    <div class="dialog" v-if="dialogVisible">
      <div class="dialog-content">
        <h3>{{ isEdit ? '编辑农产品' : '新增农产品' }}</h3>
        <form @submit.prevent="saveProduct">
          <label>农产品名称：</label>
          <input v-model="formData.name" required placeholder="如：丹东99草莓" />
          <label>产地：</label>
          <input v-model="formData.origin" required placeholder="如：辽宁丹东" />
          <label>单价：</label>
          <input v-model.number="formData.price" type="number" required min="0.01" step="0.01" />
          <label>存储类型：</label>
          <select v-model="formData.storage_type" required>
            <option value="perishable">易腐</option>
            <option value="normal">常温</option>
          </select>
          <div class="dialog-btn">
            <button type="button" @click="dialogVisible = false">取消</button>
            <button type="submit">保存</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const baseURL = 'http://127.0.0.1:8000'
const productList = ref([])
const dialogVisible = ref(false)
const isEdit = ref(false)
const formData = ref({
  id: '',
  name: '',
  origin: '',
  price: '',
  storage_type: 'normal'
})

const getProductList = async () => {
  try {
    const res = await axios.get(`${baseURL}/api/agriproduct/`)
    productList.value = res.data || []
  } catch (err) {
    alert('加载农产品失败：' + err.message)
    productList.value = []
  }
}

const openAddDialog = () => {
  formData.value = { id: '', name: '', origin: '', price: '', storage_type: 'normal' }
  isEdit.value = false
  dialogVisible.value = true
}

const openEditDialog = (item) => {
  formData.value = {
    id: item.id,
    name: item.name,
    origin: item.origin,
    price: item.price,
    storage_type: item.category?.storage_type || 'normal'
  }
  isEdit.value = true
  dialogVisible.value = true
}

const saveProduct = async () => {
  try {
    if (isEdit.value) {
      await axios.put(`${baseURL}/api/agriproduct/${formData.value.id}/`, formData.value)
      alert('修改成功！')
    } else {
      await axios.post(`${baseURL}/api/agriproduct/`, formData.value)
      alert('新增成功！')
    }
    dialogVisible.value = false
    getProductList()
  } catch (err) {
    alert('保存失败：' + err.message)
  }
}

const deleteProduct = async (id) => {
  if (confirm('确定删除该农产品吗？')) {
    try {
      await axios.delete(`${baseURL}/api/agriproduct/${id}/`)
      alert('删除成功！')
      getProductList()
    } catch (err) {
      alert('删除失败：' + err.message)
    }
  }
}

onMounted(() => {
  getProductList()
})
</script>

<style scoped>
.container { padding: 20px; }
.header { display: flex; justify-content: space-between; margin-bottom: 20px; }
.btn-add { background: #409eff; color: #fff; border: none; padding: 8px 16px; border-radius: 4px; cursor: pointer; }
.table { width: 100%; border-collapse: collapse; }
.table th, .table td { border: 1px solid #e6e6e6; padding: 10px; text-align: center; }
.table th { background: #f5f5f5; }
.tag-danger { background: #f56c6c; color: #fff; padding: 2px 8px; border-radius: 4px; font-size: 12px; }
.tag-success { background: #67c23a; color: #fff; padding: 2px 8px; border-radius: 4px; font-size: 12px; }
.btn-edit { background: #67c23a; color: #fff; border: none; padding: 4px 8px; border-radius: 4px; cursor: pointer; margin-right: 5px; }
.btn-delete { background: #f56c6c; color: #fff; border: none; padding: 4px 8px; border-radius: 4px; cursor: pointer; }
.dialog { position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0,0,0,0.5); display: flex; align-items: center; justify-content: center; }
.dialog-content { background: #fff; padding: 20px; border-radius: 8px; width: 400px; }
.dialog-content h3 { margin-bottom: 20px; }
.dialog-content form label { display: block; margin: 10px 0 5px; }
.dialog-content form input, .dialog-content form select { width: 100%; padding: 8px; border: 1px solid #e6e6e6; border-radius: 4px; }
.dialog-btn { margin-top: 20px; display: flex; justify-content: flex-end; gap: 10px; }
.dialog-btn button { padding: 8px 16px; border: none; border-radius: 4px; cursor: pointer; }
.dialog-btn button:first-child { background: #e6e6e6; }
.dialog-btn button:last-child { background: #409eff; color: #fff; }
</style>