<template>
  <div class="statistics">
    <h1>农产品物流数据统计</h1>
    <el-row :gutter="20" style="margin-top:20px">
      <el-col :span="6">
        <el-card header="总订单数">
          <div class="num">{{ stats.total_orders }}</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card header="易腐品订单数">
          <div class="num danger">{{ stats.perishable_orders }}</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card header="订单完成率">
          <div class="num success">{{ stats.completion_rate }}</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card header="异常订单数">
          <div class="num warning">{{ stats.exception_orders }}</div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import axios from 'axios'

const baseURL = 'http://127.0.0.1:8000'

// 统计数据
const stats = ref({
  total_orders: 0,
  perishable_orders: 0,
  completion_rate: '0.00%',
  exception_orders: 0
})

// 获取统计数据
const getStatistics = async () => {
  try {
    const res = await axios.get(`${baseURL}/api/statistics/`)
    stats.value = res.data
  } catch (err) {
    ElMessage.error('加载统计数据失败')
    console.error(err)
  }
}

// 初始化
onMounted(() => {
  getStatistics()
})
</script>

<style scoped>
.statistics {
  padding: 20px;
}
.num {
  font-size: 36px;
  text-align: center;
  margin: 20px 0;
}
.danger {
  color: #f56c6c;
}
.success {
  color: #67c23a;
}
.warning {
  color: #e6a23c;
}
</style>