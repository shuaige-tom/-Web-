<template>
  <!-- 路由出口：所有页面都在这里显示 -->
  <router-view />
</template>

<script setup>
// 空脚本，不用写任何代码
</script>

<style>
/* 简单样式，保证页面不挤在一起 */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}
body {
  padding: 20px;
  font-family: "Microsoft YaHei";
}
</style>