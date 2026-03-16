<template>
  <div class="container">
    <div class="header">
      <h2>农产品物流订单管理</h2>
      <button class="btn-add" @click="openAddDialog">新增订单</button>
    </div>
    <table class="table">
      <thead>
        <tr>
          <th>订单ID</th>
          <th>订单号</th>
          <th>农产品名称</th>
          <th>数量(kg)</th>
          <th>总价(元)</th>
          <th>订单状态</th>
          <th>操作</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="item in orderList" :key="item.id">
          <td>{{ item.id }}</td>
          <td>{{ item.order_no }}</td>
          <td>{{ item.product?.name || '-' }}</td>
          <td>{{ item.quantity }}</td>
          <td>{{ item.total_price }}</td>
          <td>
            <span :class="getStatusClass(item.status)">
              {{ getStatusText(item.status) }}
            </span>
          </td>
          <td>
            <button class="btn-edit" @click="changeStatus(item)">修改状态</button>
            <button class="btn-view" @click="goToTrace(item.id)">查看轨迹</button>
          </td>
        </tr>
      </tbody>
    </table>

    <!-- 新增订单弹窗 -->
    <div class="dialog" v-if="dialogVisible">
      <div class="dialog-content">
        <h3>新增订单</h3>
        <form @submit.prevent="saveOrder">
          <label>选择农产品：</label>
          <select v-model="formData.product_id" required>
            <option value="">请选择</option>
            <option v-for="product in productList" :key="product.id" :value="product.id">
              {{ product.name }} ({{ product.price }}元/kg)
            </option>
          </select>
          <label>数量(kg)：</label>
          <input v-model.number="formData.quantity" type="number" required min="1" step="1" />
          <label>订单号：</label>
          <input v-model="formData.order_no" required placeholder="如：ORDER20260312001" />
          <label>收件地址：</label>
          <input v-model="formData.receiver_addr" required placeholder="请输入收件地址" />
          <div class="dialog-btn">
            <button type="button" @click="dialogVisible = false">取消</button>
            <button type="submit">保存</button>
          </div>
        </form>
      </div>
    </div>
  </div> <!-- 补充这行：闭合最外层 container -->
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'

const router = useRouter()
const baseURL = 'http://127.0.0.1:8000'
const orderList = ref([])
const productList = ref([])
const dialogVisible = ref(false)
const formData = ref({
  product_id: '',
  quantity: 1,
  order_no: '',
  receiver_addr: ''
})

// 获取订单列表
const getOrderList = async () => {
  try {
    const res = await axios.get(`${baseURL}/api/logisticsorder/`)
    orderList.value = res.data || []
  } catch (err) {
    alert('加载订单失败：' + err.message)
    orderList.value = []
  }
}

// 获取农产品列表
const getProductList = async () => {
  try {
    const res = await axios.get(`${baseURL}/api/agriproduct/`)
    productList.value = res.data || []
  } catch (err) {
    alert('加载农产品失败：' + err.message)
    productList.value = []
  }
}

// 新增订单弹窗
const openAddDialog = () => {
  formData.value = { product_id: '', quantity: 1, order_no: '', receiver_addr: '' }
  dialogVisible.value = true
}

// 保存订单
const saveOrder = async () => {
  try {
    const product = productList.value.find(p => p.id === formData.value.product_id)
    if (!product) {
      alert('请选择有效的农产品！')
      return
    }
    const total_price = product.price * formData.value.quantity
    await axios.post(`${baseURL}/api/logisticsorder/`, {
      ...formData.value,
      total_price,
      status: 'created'
    })
    alert('新增订单成功！')
    dialogVisible.value = false
    getOrderList()
  } catch (err) {
    alert('保存订单失败：' + err.message)
  }
}

// 状态文本转换
const getStatusText = (status) => {
  const statusMap = {
    created: '待揽收',
    picked: '已揽收',
    transit: '运输中',
    signed: '已签收',
    exception: '异常（易腐超时）'
  }
  return statusMap[status] || '未知状态'
}

// 状态样式
const getStatusClass = (status) => {
  const classMap = {
    created: 'tag-info',
    picked: 'tag-primary',
    transit: 'tag-warning',
    signed: 'tag-success',
    exception: 'tag-danger'
  }
  return classMap[status] || 'tag-info'
}

// 修改订单状态
const changeStatus = async (item) => {
  const newStatus = prompt(`当前状态：${getStatusText(item.status)}\n请输入新状态：\ncreated=待揽收\npicked=已揽收\ntransit=运输中\nsigned=已签收\nexception=异常`, item.status)
  if (newStatus && confirm(`确定将订单${item.order_no}改为${getStatusText(newStatus)}吗？`)) {
    try {
      await axios.patch(`${baseURL}/api/logisticsorder/${item.id}/`, { status: newStatus })
      alert('状态修改成功！')
      getOrderList()
    } catch (err) {
      alert('修改失败：' + err.message)
    }
  }
}

// 跳转到轨迹页
const goToTrace = (orderId) => {
  router.push({ path: '/trace', query: { orderId } })
}

onMounted(() => {
  getOrderList()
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
.tag-info { background: #909399; color: #fff; padding: 2px 8px; border-radius: 4px; font-size: 12px; }
.tag-primary { background: #409eff; color: #fff; padding: 2px 8px; border-radius: 4px; font-size: 12px; }
.tag-warning { background: #e6a23c; color: #fff; padding: 2px 8px; border-radius: 4px; font-size: 12px; }
.tag-success { background: #67c23a; color: #fff; padding: 2px 8px; border-radius: 4px; font-size: 12px; }
.tag-danger { background: #f56c6c; color: #fff; padding: 2px 8px; border-radius: 4px; font-size: 12px; }
.btn-edit { background: #67c23a; color: #fff; border: none; padding: 4px 8px; border-radius: 4px; cursor: pointer; margin-right: 5px; }
.btn-view { background: #409eff; color: #fff; border: none; padding: 4px 8px; border-radius: 4px; cursor: pointer; }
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