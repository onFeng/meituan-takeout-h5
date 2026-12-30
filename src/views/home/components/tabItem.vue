<template>
  <div v-for="(item, index) in tabItem" :key="index">
    <item-content :itemContent="item" class="item-content"></item-content>
  </div>
</template>

<script setup>
import itemContent from "./itemContent.vue";
defineProps(["tabItem"]);
</script>

<style lang="less" scoped>
.item-content:not(:first-child) {
  margin-bottom: 20px;
}
</style>
