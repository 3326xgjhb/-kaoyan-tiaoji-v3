<template>
  <div class="tiaoji">
    <h2 class="page-title">调剂信息（共 {{ totalCount }} 条）</h2>

    <el-card class="filter-card" shadow="never">
      <el-form :inline="true" :model="filters" size="default">
        <el-form-item label="年份">
          <el-select v-model="filters.year" placeholder="全部" clearable style="width:90px">
            <el-option :label="2026" :value="2026" />
            <el-option :label="2025" :value="2025" />
            <el-option :label="2024" :value="2024" />
          </el-select>
        </el-form-item>
        <el-form-item label="地区">
          <el-select v-model="filters.region" placeholder="全部" clearable style="width:80px">
            <el-option label="A区" value="A" />
            <el-option label="B区" value="B" />
          </el-select>
        </el-form-item>
        <el-form-item label="层次">
          <el-select v-model="filters.level" placeholder="全部" clearable style="width:80px">
            <el-option label="985" value="985" />
            <el-option label="211" value="211" />
            <el-option label="双非" value="双非" />
          </el-select>
        </el-form-item>
        <el-form-item label="学位">
          <el-select v-model="filters.degree_type" placeholder="全部" clearable style="width:80px">
            <el-option label="学硕" value="学硕" />
            <el-option label="专硕" value="专硕" />
          </el-select>
        </el-form-item>
        <el-form-item label="数学">
          <el-select v-model="filters.math_type" placeholder="全部" clearable style="width:90px">
            <el-option label="数学一" value="数学一" />
            <el-option label="数学二" value="数学二" />
            <el-option label="数学三" value="数学三" />
            <el-option label="无" value="无" />
          </el-select>
        </el-form-item>
        <el-form-item label="英语">
          <el-select v-model="filters.english_type" placeholder="全部" clearable style="width:90px">
            <el-option label="英语一" value="英语一" />
            <el-option label="英语二" value="英语二" />
          </el-select>
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="filters.status" placeholder="全部" clearable style="width:90px">
            <el-option label="开放中" value="open" />
            <el-option label="已关闭" value="closed" />
          </el-select>
        </el-form-item>
        <el-form-item label="搜索">
          <el-input v-model="filters.keyword" placeholder="学校名称" clearable style="width:140px" @keyup.enter="onSearch" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="onSearch">查询</el-button>
          <el-button @click="resetFilters">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>

    <el-table :data="list" stripe v-loading="loading" style="width: 100%; margin-top: 16px" size="small">
      <el-table-column prop="school_name" label="学校" min-width="160" fixed />
      <el-table-column prop="major_name" label="专业" min-width="140" />
      <el-table-column prop="major_code" label="专业代码" width="90" />
      <el-table-column prop="year" label="年份" width="65" />
      <el-table-column prop="degree_type" label="学位" width="65">
        <template #default="{ row }">
          <el-tag :type="row.degree_type === '学硕' ? 'primary' : 'success'" size="small">{{ row.degree_type }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="math_type" label="数学" width="75" />
      <el-table-column prop="english_type" label="英语" width="75" />
      <el-table-column prop="school_region" label="地区" width="60">
        <template #default="{ row }">{{ row.school_region }}区</template>
      </el-table-column>
      <el-table-column prop="school_level" label="层次" width="65">
        <template #default="{ row }">
          <el-tag :type="row.school_level === '985' ? 'danger' : row.school_level === '211' ? 'warning' : 'info'" size="small">{{ row.school_level }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="quota" label="名额" width="60" />
      <el-table-column prop="avg_score" label="均分" width="60">
        <template #default="{ row }">{{ row.avg_score || '-' }}</template>
      </el-table-column>
      <el-table-column prop="min_score" label="最低" width="60">
        <template #default="{ row }">{{ row.min_score || '-' }}</template>
      </el-table-column>
      <el-table-column prop="national_line" label="国家线" width="70" />
      <el-table-column prop="admission_ratio" label="调剂比" width="75">
        <template #default="{ row }">
          <span v-if="row.admission_ratio">{{ row.admission_ratio }}:1</span>
          <span v-else>-</span>
        </template>
      </el-table-column>
      <el-table-column prop="discrimination" label="学历歧视" width="85">
        <template #default="{ row }">
          <el-tag :type="row.discrimination === '无' ? 'success' : row.discrimination === '轻微' ? 'warning' : 'danger'" size="small">
            {{ row.discrimination || '-' }}
          </el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="status" label="状态" width="80">
        <template #default="{ row }">
          <el-tag :type="row.status === 'open' ? 'success' : 'danger'" size="small">
            {{ row.status === 'open' ? '开放中' : '已关闭' }}
          </el-tag>
        </template>
      </el-table-column>
    </el-table>

    <div class="pagination">
      <el-pagination
        v-model:current-page="page"
        v-model:page-size="pageSize"
        :total="totalCount"
        :page-sizes="[20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        @current-change="fetchList"
        @size-change="onSizeChange"
      />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, reactive } from 'vue'
import { getTiaojiList } from '../api'

const list = ref([])
const loading = ref(false)
const page = ref(1)
const pageSize = ref(20)
const totalCount = ref(0)
const filters = reactive({
  year: null, status: '', region: '', level: '',
  degree_type: '', math_type: '', english_type: '', keyword: ''
})

const fetchList = async () => {
  loading.value = true
  try {
    const params = { page: page.value, page_size: pageSize.value }
    if (filters.year) params.year = filters.year
    if (filters.status) params.status = filters.status
    if (filters.region) params.region = filters.region
    if (filters.level) params.level = filters.level
    if (filters.degree_type) params.degree_type = filters.degree_type
    if (filters.math_type) params.math_type = filters.math_type
    if (filters.english_type) params.english_type = filters.english_type
    if (filters.keyword) params.keyword = filters.keyword
    const res = await getTiaojiList(params)
    list.value = res.data.data || []
    totalCount.value = res.data.total || 0
  } catch (e) {
    console.error(e)
  } finally {
    loading.value = false
  }
}

const onSearch = () => { page.value = 1; fetchList() }
const onSizeChange = () => { page.value = 1; fetchList() }
const resetFilters = () => {
  Object.keys(filters).forEach(k => filters[k] = k === 'year' ? null : '')
  page.value = 1; fetchList()
}

onMounted(fetchList)
</script>

<style scoped>
.page-title { margin-bottom: 16px; font-size: 22px; }
.pagination { margin-top: 16px; display: flex; justify-content: center; }
</style>
