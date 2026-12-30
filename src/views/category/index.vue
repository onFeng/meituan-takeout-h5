<template>
  <div class="category">
    <Header :title="title"></Header>
    <div class="summary">
      <span class="count">共 {{ total }} 家店铺</span>
      <span class="tip">按销量排序</span>
    </div>
    <div class="list">
      <van-loading v-if="loading" class="loading" size="24px">加载中...</van-loading>
      <van-empty v-else-if="list.length === 0" description="该分类暂无店铺" />
      <tab-item v-else :tabItem="list"></tab-item>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from "vue";
import { useRoute } from "vue-router";
import Header from "@/components/Header.vue";
import tabItem from "@/views/home/components/tabItem.vue";
import { getCategoryStores } from "@/api/api";

const route = useRoute();
const title = ref("分类");
const total = ref(0);
const list = ref([]);
const loading = ref(false);

const getData = async () => {
  const name = route.params.name || "";
  title.value = name || "全部分类";
  loading.value = true;
  try {
    const res = await getCategoryStores(name);
    list.value = res.list;
    total.value = res.total;
  } catch (err) {
    console.error("分类店铺获取失败:", err);
  } finally {
    loading.value = false;
  }
};

onMounted(getData);
watch(() => route.params.name, getData);
</script>

<style lang="less" scoped>
.category {
  min-height: 100vh;
  background: #f5f5f5;
  .summary {
    display: flex;
    justify-content: space-between;
    padding: 10px 12px;
    font-size: 12px;
    color: #999;
  }
  .list {
    padding: 0 10px 20px;
  }
  .loading {
    padding: 60px 0;
    text-align: center;
  }
}
</style>
