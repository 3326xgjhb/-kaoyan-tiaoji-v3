import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 10000,
})

// 学校相关
export const getSchools = (params) => api.get('/schools', { params })
export const getSchoolDetail = (id) => api.get(`/schools/${id}`)

// 调剂信息
export const getTiaojiList = (params) => api.get('/tiaoji', { params })
export const getTiaojiDetail = (id) => api.get(`/tiaoji/${id}`)

// 智能推荐
export const getRecommendations = (data) => api.post('/recommend', data)

// 统计数据
export const getNationalLines = (params) => api.get('/stats/national-lines', { params })
export const getSchoolPopularity = (params) => api.get('/stats/school-popularity', { params })
export const getProvinceDistribution = (params) => api.get('/stats/province-distribution', { params })
export const getScoreDistribution = (params) => api.get('/stats/score-distribution', { params })

export default api
