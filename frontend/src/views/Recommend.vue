<template>
  <div class="recommend">
    <h2 class="page-title">智能推荐</h2>

    <el-card shadow="never" class="form-card">
      <template #header>
        <el-icon><MagicStick /></el-icon>
        <span style="margin-left:8px">输入你的信息，获取个性化推荐</span>
      </template>
      <el-form :model="form" label-width="100px">
        <el-row :gutter="16">
          <el-col :span="6">
            <el-form-item label="考研总分" required>
              <el-input-number v-model="form.score" :min="200" :max="500" style="width:100%" />
            </el-form-item>
          </el-col>
          <el-col :span="6">
            <el-form-item label="学科门类" required>
              <el-select v-model="selectedCategory" placeholder="先选学科" style="width:100%" @change="onCategoryChange">
                <el-option v-for="cat in categories" :key="cat" :label="cat" :value="cat" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="6">
            <el-form-item label="报考专业" required>
              <el-select v-model="form.major_code" placeholder="再选专业" style="width:100%" filterable>
                <el-option v-for="m in filteredMajors" :key="m.code" :label="`${m.name} ${m.code}`" :value="m.code" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="6">
            <el-form-item label="学位类型">
              <el-select v-model="form.degree_type" placeholder="不限" clearable style="width:100%">
                <el-option label="学硕" value="学硕" />
                <el-option label="专硕" value="专硕" />
              </el-select>
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="6">
            <el-form-item label="数学类型">
              <el-select v-model="form.math_type" placeholder="不限" clearable style="width:100%">
                <el-option label="数学一" value="数学一" />
                <el-option label="数学二" value="数学二" />
                <el-option label="数学三" value="数学三" />
                <el-option label="无" value="无" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="6">
            <el-form-item label="英语类型">
              <el-select v-model="form.english_type" placeholder="不限" clearable style="width:100%">
                <el-option label="英语一" value="英语一" />
                <el-option label="英语二" value="英语二" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="6">
            <el-form-item label="学校偏好">
              <el-select v-model="form.school_level_preference" placeholder="不限" clearable style="width:100%">
                <el-option label="985" value="985" />
                <el-option label="211" value="211" />
                <el-option label="双非" value="双非" />
              </el-select>
            </el-form-item>
          </el-col>
          <el-col :span="6">
            <el-form-item label="地区偏好">
              <el-input v-model="form.region_preference" placeholder="如：云南（可选）" />
            </el-form-item>
          </el-col>
        </el-row>
        <el-row :gutter="16">
          <el-col :span="6">
            <el-form-item label="相近专业">
              <el-switch v-model="form.allow_related_major" active-text="允许" inactive-text="仅本专业" />
            </el-form-item>
          </el-col>
          <el-col :span="6">
            <el-form-item>
              <el-button type="primary" size="large" @click="doRecommend" :loading="loading">
                <el-icon><MagicStick /></el-icon>
                开始推荐
              </el-button>
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
    </el-card>

    <!-- 推荐结果 -->
    <div v-if="results.length > 0" class="results">
      <h3 style="margin: 20px 0 12px">推荐结果（共 {{ results.length }} 所院校）</h3>

      <el-row :gutter="16">
        <el-col :span="12" v-for="item in results" :key="item.school_name + item.major_code">
          <el-card shadow="hover" class="result-card" :class="'risk-' + item.risk_level">
            <!-- 头部 -->
            <div class="card-header">
              <span class="school-name">{{ item.school_name }}</span>
              <div class="header-tags">
                <el-tag :type="item.risk_level === '保底' ? 'success' : item.risk_level === '稳妥' ? 'warning' : 'danger'" size="small">{{ item.risk_level }}</el-tag>
                <el-tag v-if="item.school_level" :type="item.school_level === '985' ? 'danger' : item.school_level === '211' ? 'warning' : 'info'" size="small">{{ item.school_level }}</el-tag>
                <el-tag size="small" type="info">{{ item.school_region }}区</el-tag>
              </div>
            </div>

            <!-- 基本信息 -->
            <div class="card-body">
              <div class="info-row">
                <span><strong>专业：</strong>{{ item.major_name }}（{{ item.major_code }}）</span>
                <span><strong>匹配度：</strong><el-progress :percentage="item.match_score" :stroke-width="10" style="width:100px;display:inline-flex" /></span>
              </div>
              <div class="info-row">
                <span><strong>{{ item.degree_type || '-' }}</strong></span>
                <span><strong>{{ item.math_type || '-' }}</strong></span>
                <span><strong>{{ item.english_type || '-' }}</strong></span>
                <span><strong>省份：</strong>{{ item.province }}</span>
              </div>
              <div class="info-row">
                <span><strong>学历歧视：</strong>
                  <el-tag :type="item.discrimination === '无' ? 'success' : item.discrimination === '轻微' ? 'warning' : 'danger'" size="small">{{ item.discrimination || '-' }}</el-tag>
                </span>
                <span v-if="item.admission_ratio"><strong>调剂比：</strong>{{ item.admission_ratio }}:1</span>
              </div>
              <p class="reason"><strong>推荐理由：</strong>{{ item.reason }}</p>

              <!-- 近三年数据表格 -->
              <div class="history-section" v-if="item.history && item.history.length > 0">
                <strong>近三年调剂数据：</strong>
                <el-table :data="item.history" size="small" stripe style="margin-top:6px" :show-header="true">
                  <el-table-column prop="year" label="年份" width="60" />
                  <el-table-column prop="quota" label="名额" width="55">
                    <template #default="{ row }">{{ row.quota || '-' }}</template>
                  </el-table-column>
                  <el-table-column prop="min_score" label="最低分" width="65">
                    <template #default="{ row }">{{ row.min_score || '-' }}</template>
                  </el-table-column>
                  <el-table-column prop="avg_score" label="均分" width="55">
                    <template #default="{ row }">{{ row.avg_score || '-' }}</template>
                  </el-table-column>
                  <el-table-column prop="max_score" label="最高分" width="65">
                    <template #default="{ row }">{{ row.max_score || '-' }}</template>
                  </el-table-column>
                  <el-table-column prop="national_line" label="国家线" width="65" />
                  <el-table-column prop="status" label="状态" width="70">
                    <template #default="{ row }">
                      <el-tag :type="row.status === 'open' ? 'success' : 'info'" size="small">{{ row.status === 'open' ? '开放' : '关闭' }}</el-tag>
                    </template>
                  </el-table-column>
                </el-table>
              </div>
            </div>
          </el-card>
        </el-col>
      </el-row>
    </div>

    <el-empty v-else-if="searched" description="暂无匹配结果，试试调整筛选条件" />
  </div>
</template>

<script setup>
import { ref, reactive, computed } from 'vue'
import { getRecommendations } from '../api'
import { ElMessage } from 'element-plus'

const allMajors = [
  {code:"085404",name:"计算机技术",category:"工学"},{code:"085405",name:"软件工程",category:"工学"},
  {code:"085410",name:"人工智能",category:"工学"},{code:"085412",name:"网络与信息安全",category:"工学"},
  {code:"085406",name:"控制工程",category:"工学"},{code:"085401",name:"新一代电子信息技术",category:"工学"},
  {code:"085402",name:"通信工程",category:"工学"},{code:"085500",name:"机械",category:"工学"},
  {code:"085600",name:"材料与化工",category:"工学"},{code:"085700",name:"资源与环境",category:"工学"},
  {code:"085800",name:"能源动力",category:"工学"},{code:"085900",name:"土木水利",category:"工学"},
  {code:"086100",name:"交通运输",category:"工学"},{code:"080200",name:"机械工程",category:"工学"},
  {code:"080300",name:"光学工程",category:"工学"},{code:"080500",name:"材料科学与工程",category:"工学"},
  {code:"081000",name:"信息与通信工程",category:"工学"},{code:"081100",name:"控制科学与工程",category:"工学"},
  {code:"081200",name:"计算机科学与技术",category:"工学"},{code:"081400",name:"土木工程",category:"工学"},
  {code:"081700",name:"化学工程与技术",category:"工学"},{code:"082300",name:"交通运输工程",category:"工学"},
  {code:"070100",name:"数学",category:"理学"},{code:"070200",name:"物理学",category:"理学"},
  {code:"070300",name:"化学",category:"理学"},{code:"071000",name:"生物学",category:"理学"},
  {code:"070500",name:"地理学",category:"理学"},
  {code:"025100",name:"金融",category:"经济学"},{code:"025200",name:"应用统计",category:"经济学"},
  {code:"025400",name:"国际商务",category:"经济学"},{code:"020200",name:"应用经济学",category:"经济学"},
  {code:"125100",name:"工商管理(MBA)",category:"管理学"},{code:"125200",name:"公共管理(MPA)",category:"管理学"},
  {code:"125300",name:"会计(MPAcc)",category:"管理学"},{code:"120200",name:"工商管理(学硕)",category:"管理学"},
  {code:"120100",name:"管理科学与工程",category:"管理学"},
  {code:"035101",name:"法律(非法学)",category:"法学"},{code:"035102",name:"法律(法学)",category:"法学"},
  {code:"030100",name:"法学",category:"法学"},{code:"030500",name:"马克思主义理论",category:"法学"},
  {code:"035200",name:"社会工作",category:"法学"},
  {code:"045100",name:"教育",category:"教育学"},{code:"045300",name:"汉语国际教育",category:"教育学"},
  {code:"040100",name:"教育学",category:"教育学"},{code:"040200",name:"心理学",category:"教育学"},
  {code:"045400",name:"应用心理",category:"教育学"},
  {code:"050100",name:"中国语言文学",category:"文学"},{code:"050200",name:"外国语言文学",category:"文学"},
  {code:"055100",name:"翻译",category:"文学"},{code:"055200",name:"新闻与传播",category:"文学"},
  {code:"090100",name:"作物学",category:"农学"},{code:"090500",name:"畜牧学",category:"农学"},
  {code:"095100",name:"农业",category:"农学"},{code:"095200",name:"兽医",category:"农学"},
]

const categories = ["工学","理学","经济学","管理学","法学","教育学","文学","农学"]
const selectedCategory = ref("")

const filteredMajors = computed(() => {
  if (!selectedCategory.value) return allMajors
  return allMajors.filter(m => m.category === selectedCategory.value)
})

const onCategoryChange = () => { form.major_code = "" }

const form = reactive({
  score: 280,
  major_code: '',
  degree_type: '',
  math_type: '',
  english_type: '',
  region_preference: '',
  school_level_preference: '',
  allow_related_major: true,
})

const results = ref([])
const loading = ref(false)
const searched = ref(false)

const doRecommend = async () => {
  if (!form.score || !form.major_code) {
    ElMessage.warning('请填写总分和专业')
    return
  }
  loading.value = true
  searched.value = true
  try {
    const payload = { score: form.score, major_code: form.major_code, allow_related_major: form.allow_related_major }
    if (form.degree_type) payload.degree_type = form.degree_type
    if (form.math_type) payload.math_type = form.math_type
    if (form.english_type) payload.english_type = form.english_type
    if (form.region_preference) payload.region_preference = form.region_preference
    if (form.school_level_preference) payload.school_level_preference = form.school_level_preference
    const res = await getRecommendations(payload)
    results.value = res.data.recommendations || []
    if (results.value.length > 0) {
      ElMessage.success(`找到 ${results.value.length} 所推荐院校`)
    }
  } catch (e) {
    console.error(e)
    ElMessage.error('推荐请求失败')
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.page-title { margin-bottom: 16px; font-size: 22px; }
.form-card { margin-bottom: 8px; }
.results { margin-top: 8px; }
.result-card { margin-bottom: 16px; border-left: 4px solid #ddd; }
.result-card.risk-保底 { border-left-color: #67c23a; }
.result-card.risk-稳妥 { border-left-color: #e6a23c; }
.result-card.risk-冲刺 { border-left-color: #f56c6c; }
.card-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 10px; }
.school-name { font-size: 18px; font-weight: bold; color: #303133; }
.header-tags { display: flex; gap: 4px; }
.card-body .info-row { display: flex; gap: 16px; flex-wrap: wrap; margin-bottom: 6px; font-size: 14px; color: #606266; }
.reason { color: #409eff !important; font-size: 13px !important; margin-top: 8px; margin-bottom: 8px; }
.history-section { margin-top: 10px; padding-top: 10px; border-top: 1px dashed #eee; font-size: 13px; }
</style>
