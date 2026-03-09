<template>
  <div class="stats">
    <h2 class="page-title">数据分析</h2>

    <!-- 学科门类切换 -->
    <el-card shadow="never" style="margin-bottom: 20px">
      <span style="margin-right: 12px; font-weight: bold">选择学科门类：</span>
      <el-radio-group v-model="category" @change="loadAll">
        <el-radio-button v-for="c in categories" :key="c" :value="c">{{ c }}</el-radio-button>
      </el-radio-group>
    </el-card>

    <el-row :gutter="20">
      <!-- 历年国家线趋势 -->
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>历年{{ category }}国家线趋势</template>
          <v-chart :option="lineOption" style="height: 350px" autoresize />
        </el-card>
      </el-col>

      <!-- 分数段分布 -->
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>调剂录取分数段分布</template>
          <v-chart :option="barOption" style="height: 350px" autoresize />
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" style="margin-top: 20px">
      <!-- 各省名额分布 -->
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>各省调剂名额分布（2026）</template>
          <v-chart :option="pieOption" style="height: 350px" autoresize />
        </el-card>
      </el-col>

      <!-- 院校热度排行 -->
      <el-col :span="12">
        <el-card shadow="hover">
          <template #header>院校调剂名额排行（2026）</template>
          <v-chart :option="rankOption" style="height: 350px" autoresize />
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import VChart from 'vue-echarts'
import { use } from 'echarts/core'
import { CanvasRenderer } from 'echarts/renderers'
import { LineChart, BarChart, PieChart } from 'echarts/charts'
import { GridComponent, TooltipComponent, LegendComponent, TitleComponent } from 'echarts/components'
import { getNationalLines, getScoreDistribution, getProvinceDistribution, getSchoolPopularity } from '../api'

use([CanvasRenderer, LineChart, BarChart, PieChart, GridComponent, TooltipComponent, LegendComponent, TitleComponent])

const categories = ['工学', '理学', '经济学', '管理学', '法学', '教育学', '文学', '农学']
const category = ref('工学')
const lineOption = ref({})
const barOption = ref({})
const pieOption = ref({})
const rankOption = ref({})

const loadAll = async () => {
  // 1. 国家线趋势
  try {
    const res = await getNationalLines({ category: category.value })
    const data = res.data.data || {}
    const years = Object.keys(data).sort()
    const aScores = years.map(y => data[y]?.A?.total_score || 0)
    const bScores = years.map(y => data[y]?.B?.total_score || 0)
    lineOption.value = {
      tooltip: { trigger: 'axis' },
      legend: { data: ['A区', 'B区'] },
      xAxis: { type: 'category', data: years },
      yAxis: { type: 'value', min: Math.min(...aScores, ...bScores) - 15, max: Math.max(...aScores, ...bScores) + 15 },
      series: [
        { name: 'A区', type: 'line', data: aScores, smooth: true, itemStyle: { color: '#409eff' } },
        { name: 'B区', type: 'line', data: bScores, smooth: true, itemStyle: { color: '#67c23a' } },
      ],
    }
  } catch (e) { console.error(e) }

  // 2. 分数段分布
  try {
    const res = await getScoreDistribution({ year: 2025 })
    const data = res.data.data || {}
    barOption.value = {
      tooltip: { trigger: 'axis' },
      xAxis: { type: 'category', data: Object.keys(data) },
      yAxis: { type: 'value' },
      series: [{
        type: 'bar',
        data: Object.values(data),
        itemStyle: {
          color: (params) => {
            const colors = ['#67c23a', '#409eff', '#e6a23c', '#f56c6c', '#909399', '#b33dc6']
            return colors[params.dataIndex % colors.length]
          },
        },
      }],
    }
  } catch (e) { console.error(e) }

  // 3. 各省名额分布
  try {
    const res = await getProvinceDistribution({ year: 2026 })
    const data = (res.data.data || []).filter(d => d.total_quota > 0)
    pieOption.value = {
      tooltip: { trigger: 'item', formatter: '{b}: {c} 人 ({d}%)' },
      series: [{
        type: 'pie',
        radius: ['40%', '70%'],
        data: data.map(d => ({ name: d.province, value: d.total_quota })),
        emphasis: { itemStyle: { shadowBlur: 10, shadowOffsetX: 0, shadowColor: 'rgba(0,0,0,0.5)' } },
      }],
    }
  } catch (e) { console.error(e) }

  // 4. 院校热度排行
  try {
    const res = await getSchoolPopularity({ year: 2026, top: 15 })
    const data = (res.data.data || []).reverse()
    rankOption.value = {
      tooltip: { trigger: 'axis' },
      xAxis: { type: 'value' },
      yAxis: { type: 'category', data: data.map(d => d.school_name) },
      series: [{
        type: 'bar',
        data: data.map(d => d.total_quota),
        itemStyle: { color: '#409eff' },
      }],
      grid: { left: 160 },
    }
  } catch (e) { console.error(e) }
}

onMounted(loadAll)
</script>

<style scoped>
.page-title { margin-bottom: 16px; font-size: 22px; }
</style>
