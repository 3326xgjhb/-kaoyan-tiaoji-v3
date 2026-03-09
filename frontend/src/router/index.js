/**
 * Vue Router 路由配置
 * ====================
 * 定义前端 5 个页面的路由映射：
 * - /           首页：平台介绍和数据概览
 * - /schools    院校库：490所院校的浏览和筛选
 * - /tiaoji     调剂信息：23000+条调剂数据的多维度查询
 * - /recommend  智能推荐：输入分数和专业，AI匹配推荐院校
 * - /stats      数据分析：国家线趋势、院校热度、省份分布等图表
 *
 * 使用 Vue Router 4 + HTML5 History 模式
 * 路由懒加载（动态 import）减少首屏加载体积
 */
import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  {
    path: '/',
    name: 'Home',
    component: () => import('../views/Home.vue'),
    meta: { title: '首页' },
  },
  {
    path: '/schools',
    name: 'Schools',
    component: () => import('../views/Schools.vue'),
    meta: { title: '院校库' },
  },
  {
    path: '/tiaoji',
    name: 'Tiaoji',
    component: () => import('../views/Tiaoji.vue'),
    meta: { title: '调剂信息' },
  },
  {
    path: '/recommend',
    name: 'Recommend',
    component: () => import('../views/Recommend.vue'),
    meta: { title: '智能推荐' },
  },
  {
    path: '/stats',
    name: 'Stats',
    component: () => import('../views/Stats.vue'),
    meta: { title: '数据分析' },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to) => {
  document.title = `${to.meta.title || ''} - 考研调剂平台`
})

export default router
