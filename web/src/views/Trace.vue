<template>
  <div class="container">
    <div class="header">
      <h2>农产品物流轨迹管理</h2>
      <button class="btn-add" @click="openAddDialog">新增轨迹</button>
    </div>

    <!-- 订单筛选 -->
    <div class="filter">
      <label>关联订单：</label>
      <select v-model="filterOrderId" @change="getTraceList">
        <option value="">全部订单</option>
        <option v-for="order in orderList" :key="order.id" :value="order.id">
          {{ order.order_no }} - {{ order.product?.name || '-' }}
        </option>
      </select>
    </div>

    <!-- 轨迹列表 -->
    <table class="table">
      <thead>
        <tr>
          <th>轨迹ID</th>
          <th>关联订单号</th>
          <th>物流节点</th>
          <th>节点时间</th>
          <th>操作人员</th>
          <th>操作</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="item in traceList" :key="item.id">
          <td>{{ item.id }}</td>
          <td>{{ item.order?.order_no || '-' }}</td>
          <td>{{ item.node }}</td>
          <td>{{ formatTime(item.create_time) }}</td>
          <td>{{ item.operator }}</td>
          <td>
            <button class="btn-edit" @click="openEditDialog(item)">编辑</button>
            <button class="btn-delete" @click="deleteTrace(item.id)">删除</button>
          </td>
        </tr>
      </tbody>
    </table>

    <!-- 新增/编辑轨迹弹窗 -->
    <div class="dialog" v-if="dialogVisible">
      <div class="dialog-content">
        <h3>{{ isEdit ? '编辑物流轨迹' : '新增物流轨迹' }}</h3>
        <form @submit.prevent="saveTrace">
          <label>选择订单：</label>
          <select v-model="formData.order_id" required>
            <option value="">请选择</option>
            <option v-for="order in orderList" :key="order.id" :value="order.id">
              {{ order.order_no }} - {{ order.product?.name || '-' }}
            </option>
          </select>
          <label>物流节点：</label>
          <input v-model="formData.node" required placeholder="如：仓库出库/运输中/派件中/已签收" />
          <label>操作人员：</label>
          <input v-model="formData.operator" required placeholder="请输入操作人员姓名" />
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
import { useRoute } from 'vue-router'

const baseURL = 'http://127.0.0.1:8000'
const route = useRoute()
const traceList = ref([])
const orderList = ref([])
const dialogVisible = ref(false)
const isEdit = ref(false)
const filterOrderId = ref(route.query.orderId || '')

const formData = ref({
  id: '',
  order_id: '',
  node: '',
  operator: '',
  create_time: ''
})

// 格式化时间
const formatTime = (time) => {
  if (!time) return '-'
  const date = new Date(time)
  return `${date.getFullYear()}-${(date.getMonth()+1).toString().padStart(2, '0')}-${date.getDate().toString().padStart(2, '0')} ${date.getHours().toString().padStart(2, '0')}:${date.getMinutes().toString().padStart(2, '0')}`
}

// 获取订单列表
const getOrderList = async () => {
  try {
    const res = await axios.get(`${baseURL}/api/logisticsorder/`)
    orderList.value = res.data || []
    if (filterOrderId.value) {
      formData.value.order_id = filterOrderId.value
    }
  } catch (err) {
    alert('加载订单失败：' + err.message)
    orderList.value = []
  }
}

// 获取轨迹列表
const getTraceList = async () => {
  try {
    let url = `${baseURL}/api/logisticstrace/`
    if (filterOrderId.value) {
      url += `?order_id=${filterOrderId.value}`
    }
    const res = await axios.get(url)
    traceList.value = res.data || []
  } catch (err) {
    alert('加载轨迹失败：' + err.message)
    traceList.value = []
  }
}

// 新增弹窗
const openAddDialog = () => {
  formData.value = {
    id: '',
    order_id: filterOrderId.value || '',
    node: '',
    operator: ''
  }
  isEdit.value = false
  dialogVisible.value = true
}

// 编辑弹窗
const openEditDialog = (item) => {
  formData.value = {
    id: item.id,
    order_id: item.order?.id || '',
    node: item.node,
    operator: item.operator,
    create_time: item.create_time
  }
  isEdit.value = true
  dialogVisible.value = true
}

// 保存轨迹
const saveTrace = async () => {
  try {
    const submitData = {
      order_id: formData.value.order_id,
      node: formData.value.node,
      operator: formData.value.operator
    }
    if (isEdit.value) {
      await axios.patch(`${baseURL}/api/logisticstrace/${formData.value.id}/`, submitData)
      alert('编辑轨迹成功！')
    } else {
      await axios.post(`${baseURL}/api/logisticstrace/`, submitData)
      alert('新增轨迹成功！')
    }
    dialogVisible.value = false
    getTraceList()
  } catch (err) {
    alert('保存失败：' + err.message)
  }
}

// 删除轨迹
const deleteTrace = async (id) => {
  if (confirm('确定删除该物流轨迹吗？')) {
    try {
      await axios.delete(`${baseURL}/api/logisticstrace/${id}/`)
      alert('删除成功！')
      getTraceList()
    } catch (err) {
      alert('删除失败：' + err.message)
    }
  }
}

onMounted(async () => {
  await getOrderList()
  await getTraceList()
})
</script>

<style scoped>
.container { padding: 20px; }
.header { display: flex; justify-content: space-between; margin-bottom: 20px; }
.btn-add { background: #409eff; color: #fff; border: none; padding: 8px 16px; border-radius: 4px; cursor: pointer; }
.filter { margin-bottom: 20px; display: flex; align-items: center; }
.filter label { margin-right: 10px; font-weight: 500; }
.filter select { padding: 8px; border: 1px solid #e6e6e6; border-radius: 4px; min-width: 200px; }
.table { width: 100%; border-collapse: collapse; }
.table th, .table td { border: 1px solid #e6e6e6; padding: 10px; text-align: center; }
.table th { background: #f5f5f5; }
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