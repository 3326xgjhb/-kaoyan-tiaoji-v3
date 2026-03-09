/**
 * API 请求封装模块
 * ================
 * 统一管理前端与后端的所有 HTTP 请求。
 * 使用 axios 库，baseURL 设为 '/api'，通过 Vite 代理转发到后端 8000 端口。
 */
import axios from 'axios'

// 创建 axios 实例，统一配置基础路径和超时时间
const api = axios.create({
  baseURL: '/api',    // Vite 代理会将 /api 转发到 http://127.0.0.1:8000/api
  timeout: 10000,     // 请求超时 10 秒
})

// ========== 院校库 API ==========
export const getSchools = (params) => api.get('/schools', { params })         // 获取学校列表（支持分页/筛选）
export const getSchoolDetail = (id) => api.get(`/schools/${id}`)              // 获取单个学校详情

// ========== 调剂信息 API ==========
export const getTiaojiList = (params) => api.get('/tiaoji', { params })       // 获取调剂信息列表（支持多维度筛选）
export const getTiaojiDetail = (id) => api.get(`/tiaoji/${id}`)               // 获取单条调剂信息详情

// ========== 智能推荐 API ==========
export const getRecommendations = (data) => api.post('/recommend', data)      // POST 提交考生信息，获取推荐结果

// ========== 统计分析 API ==========
export const getNationalLines = (params) => api.get('/stats/national-lines', { params })             // 历年国家线趋势
export const getSchoolPopularity = (params) => api.get('/stats/school-popularity', { params })       // 院校调剂热度排行
export const getProvinceDistribution = (params) => api.get('/stats/province-distribution', { params }) // 各省名额分布
export const getScoreDistribution = (params) => api.get('/stats/score-distribution', { params })     // 分数段分布

export default api
