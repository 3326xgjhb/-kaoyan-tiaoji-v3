<template>
  <div class="home">
    <div class="hero">
      <h2>考研调剂信息智能聚合平台</h2>
      <p>一站式聚合全国调剂信息，智能匹配推荐，助你上岸</p>
      <div class="hero-actions">
        <el-button type="primary" size="large" @click="$router.push('/recommend')">
          <el-icon><MagicStick /></el-icon>
          开始智能推荐
        </el-button>
        <el-button size="large" @click="$router.push('/tiaoji')">
          <el-icon><Search /></el-icon>
          浏览调剂信息
        </el-button>
      </div>
    </div>

    <el-row :gutter="20" class="stats-row">
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-number">490</div>
          <div class="stat-label">收录院校</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-number">61</div>
          <div class="stat-label">覆盖专业</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-number">23000+</div>
          <div class="stat-label">调剂数据</div>
        </el-card>
      </el-col>
      <el-col :span="6">
        <el-card shadow="hover" class="stat-card">
          <div class="stat-number">8大</div>
          <div class="stat-label">学科门类</div>
        </el-card>
      </el-col>
    </el-row>

    <el-row :gutter="20" class="feature-row">
      <el-col :span="8">
        <el-card shadow="hover">
          <template #header>
            <el-icon :size="24" color="#409eff"><DataAnalysis /></el-icon>
            <span style="margin-left:8px">调剂信息聚合</span>
          </template>
          <p>汇聚全国490所高校调剂信息，覆盖工学、理学、经济学、管理学、法学、教育学、文学、农学8大门类，支持多维度筛选。</p>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover">
          <template #header>
            <el-icon :size="24" color="#67c23a"><MagicStick /></el-icon>
            <span style="margin-left:8px">智能匹配推荐</span>
          </template>
          <p>输入你的分数和专业，AI算法自动匹配保底、稳妥、冲刺三档院校，不同分段的考生都能找到适合自己的调剂选项。</p>
        </el-card>
      </el-col>
      <el-col :span="8">
        <el-card shadow="hover">
          <template #header>
            <el-icon :size="24" color="#e6a23c"><TrendCharts /></el-icon>
            <span style="margin-left:8px">数据可视化</span>
          </template>
          <p>历年国家线趋势、各校调剂热度、省份名额分布，用图表辅助你的决策。支持8大学科门类分数线对比。</p>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
</script>

<style scoped>
.home { padding-bottom: 20px; }
.hero {
  text-align: center; padding: 60px 20px;
  background: linear-gradient(135deg, #409eff 0%, #66b1ff 100%);
  border-radius: 12px; color: #fff; margin-bottom: 24px;
}
.hero h2 { font-size: 32px; margin-bottom: 12px; }
.hero p { font-size: 16px; opacity: 0.9; margin-bottom: 24px; }
.hero-actions { display: flex; gap: 16px; justify-content: center; }
.stats-row { margin-bottom: 24px; }
.stat-card { text-align: center; padding: 12px 0; }
.stat-number { font-size: 36px; font-weight: bold; color: #409eff; }
.stat-label { font-size: 14px; color: #999; margin-top: 4px; }
.feature-row .el-card { height: 100%; }
.feature-row p { color: #666; line-height: 1.6; }
</style>
