<template>
  <div class="empty">
    <svg class="icon" aria-hidden="true">
      <use xlink:href="#icon-inbox"></use>
    </svg>
    <span>什么都没有</span>
  </div>
</template>

<script setup></script>

<style lang="less" scoped>
.empty {
  display: flex;
  flex-direction: column;
  align-items: center;
  padding-top: 50px;
  span {
    margin-top: 15px;
  }
}
</style>
