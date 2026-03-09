<template>
  <div class="schools">
    <h2 class="page-title">院校库（共 {{ total }} 所）</h2>

    <el-card class="filter-card" shadow="never">
      <el-form :inline="true" :model="filters">
        <el-form-item label="地区">
          <el-select v-model="filters.region" placeholder="全部" clearable>
            <el-option label="A区" value="A" />
            <el-option label="B区" value="B" />
          </el-select>
        </el-form-item>
        <el-form-item label="层次">
          <el-select v-model="filters.level" placeholder="全部" clearable>
            <el-option label="985" value="985" />
            <el-option label="211" value="211" />
            <el-option label="双非" value="双非" />
          </el-select>
        </el-form-item>
        <el-form-item label="搜索">
          <el-input v-model="filters.keyword" placeholder="输入学校名称" clearable @keyup.enter="onSearch" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="onSearch">查询</el-button>
          <el-button @click="resetFilters">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-table :data="schools" stripe v-loading="loading" style="width: 100%; margin-top: 16px">
      <el-table-column prop="name" label="学校名称" min-width="200" />
      <el-table-column prop="code" label="代码" width="90" />
      <el-table-column prop="province" label="省份" width="90" />
      <el-table-column prop="city" label="城市" width="100" />
      <el-table-column prop="region" label="地区" width="70">
        <template #default="{ row }">
          <el-tag :type="row.region === 'A' ? 'primary' : 'success'" size="small">{{ row.region }}区</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="level" label="层次" width="80">
        <template #default="{ row }">
          <el-tag :type="row.level === '985' ? 'danger' : row.level === '211' ? 'warning' : 'info'" size="small">{{ row.level }}</el-tag>
        </template>
      </el-table-column>
    </el-table>

    <div class="pagination">
      <el-pagination
        v-model:current-page="page"
        v-model:page-size="pageSize"
        :total="total"
        :page-sizes="[20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        @current-change="fetchSchools"
        @size-change="onSizeChange"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue'
import { getSchools } from '../api'

const schools = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(20)
const total = ref(0)
const filters = reactive({ region: '', level: '', keyword: '' })

const fetchSchools = async () => {
  loading.value = true
  try {
    const params = { page: page.value, page_size: pageSize.value }
    if (filters.region) params.region = filters.region
    if (filters.level) params.level = filters.level
    if (filters.keyword) params.keyword = filters.keyword
    const res = await getSchools(params)
    schools.value = res.data.data || []
    total.value = res.data.total || 0
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}

const onSearch = () => { page.value = 1; fetchSchools() }
const onSizeChange = () => { page.value = 1; fetchSchools() }
const resetFilters = () => {
  filters.region = ''; filters.level = ''; filters.keyword = ''
  page.value = 1; fetchSchools()
}

onMounted(fetchSchools)
</script>

<style scoped>
.page-title { margin-bottom: 16px; font-size: 22px; }
.pagination { margin-top: 16px; display: flex; justify-content: center; }
</style>
