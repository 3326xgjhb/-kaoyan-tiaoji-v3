<template>
  <el-container class="app-container">
    <!-- 顶部导航 -->
    <el-header class="app-header">
      <div class="header-left">
        <h1 class="logo" @click="$router.push('/')">
          <el-icon><School /></el-icon>
          考研调剂智能聚合平台
        </h1>
      </div>
      <el-menu
        :default-active="$route.path"
        mode="horizontal"
        router
        class="nav-menu"
      >
        <el-menu-item index="/">首页</el-menu-item>
        <el-menu-item index="/schools">院校库</el-menu-item>
        <el-menu-item index="/tiaoji">调剂信息</el-menu-item>
        <el-menu-item index="/recommend">智能推荐</el-menu-item>
        <el-menu-item index="/stats">数据分析</el-menu-item>
      </el-menu>
    </el-header>

    <!-- 主体内容 -->
    <el-main class="app-main">
      <router-view />
    </el-main>

    <!-- 底部 -->
    <el-footer class="app-footer">
      考研调剂信息智能聚合平台 &copy; 2026 | 仅供学习参考
    </el-footer>
  </el-container>
</template>

<script setup>
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}
body {
  font-family: 'Microsoft YaHei', sans-serif;
  background: #f5f7fa;
}
.app-container {
  min-height: 100vh;
}
.app-header {
  display: flex;
  align-items: center;
  background: #fff;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
  padding: 0 24px;
}
.header-left {
  margin-right: 40px;
}
.logo {
  font-size: 20px;
  color: #409eff;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  white-space: nowrap;
}
.nav-menu {
  border-bottom: none !important;
}
.app-main {
  max-width: 1200px;
  margin: 0 auto;
  padding: 24px;
  width: 100%;
}
.app-footer {
  text-align: center;
  color: #999;
  font-size: 13px;
  background: #fff;
  border-top: 1px solid #eee;
}
</style>
