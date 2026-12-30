<template>
  <div class="search-page">
    <Header title="搜索"></Header>
    <div class="search-bar">
      <input
        type="text"
        v-model="keyword"
        @keyup.enter="doSearch"
      />
      <span class="btn" @click="doSearch">搜索</span>
    </div>
    <div class="result">
      <van-loading v-if="loading" class="loading" size="24px">加载中...</van-loading>
      <van-empty
        v-else-if="total === 0"
        :description="keyword ? `没有找到与“${keyword}”相关的店铺或菜品` : '请输入关键词搜索'"
      />
      <template v-else>
        <div class="summary">
          找到 {{ stores.length }} 家店铺、{{ foods.length }} 道菜品
        </div>
        <div v-if="stores.length" class="section">
          <div class="section-title">相关店铺</div>
          <tab-item :tabItem="stores"></tab-item>
        </div>
        <div v-if="foods.length" class="section">
          <div class="section-title">相关菜品</div>
          <div
            v-for="food in foods"
            :key="food.id"
            class="food-card"
            @click="toStore(food.store_id)"
          >
            <img :src="food.pic" alt="" />
            <div class="info">
              <div class="name">{{ food.title }}</div>
              <div class="store">{{ food.store_name }} · {{ food.category_text }}</div>
              <div class="price">￥{{ food.price }}</div>
            </div>
          </div>
        </div>
      </template>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from "vue";
import { useRoute, useRouter } from "vue-router";
import Header from "@/components/Header.vue";
import tabItem from "@/views/home/components/tabItem.vue";
import { search } from "@/api/api";

const route = useRoute();
const router = useRouter();
const keyword = ref("");
const stores = ref([]);
const foods = ref([]);
const total = ref(0);
const loading = ref(false);

const doSearch = () => {
  const q = keyword.value.trim();
  router.replace("/search?q=" + encodeURIComponent(q));
};

const getData = async () => {
  const q = (route.query.q || "").trim();
  keyword.value = q;
  loading.value = true;
  try {
    const res = await search(q);
    stores.value = res.stores || [];
    foods.value = res.foods || [];
    total.value = res.total || 0;
  } catch (err) {
    console.error("搜索失败:", err);
  } finally {
    loading.value = false;
  }
};

const toStore = (storeId) => {
  router.push("/store?id=" + storeId);
};

onMounted(getData);
watch(() => route.query.q, getData);
</script>

<style lang="less" scoped>
.search-page {
  min-height: 100vh;
  background: #f5f5f5;
  .search-bar {
    display: flex;
    align-items: center;
    padding: 10px 12px;
    background: #fff;
    input {
      flex: 1;
      height: 35px;
      padding: 0 12px;
      border-radius: 20px 0 0 20px;
      border: 1px solid #ffc400;
      border-right: none;
      box-sizing: border-box;
      outline: none;
    }
    .btn {
      height: 35px;
      line-height: 35px;
      padding: 0 16px;
      background: #ffc400;
      border-radius: 0 20px 20px 0;
      font-size: 14px;
      cursor: pointer;
    }
  }
  .result {
    padding: 10px;
    .loading {
      padding: 60px 0;
      text-align: center;
    }
    .summary {
      font-size: 12px;
      color: #999;
      padding: 0 4px 10px;
    }
    .section {
      margin-bottom: 20px;
    }
    .section-title {
      font-size: 14px;
      font-weight: 600;
      margin: 0 4px 10px;
    }
    .food-card {
      display: flex;
      align-items: center;
      background: #fff;
      border-radius: 10px;
      padding: 10px;
      margin-bottom: 8px;
      cursor: pointer;
      img {
        width: 80px;
        height: 80px;
        border-radius: 6px;
        margin-right: 12px;
        flex-shrink: 0;
      }
      .info {
        flex: 1;
        .name {
          font-size: 15px;
          font-weight: 600;
          margin-bottom: 6px;
        }
        .store {
          font-size: 12px;
          color: #999;
          margin-bottom: 6px;
        }
        .price {
          font-size: 14px;
          font-weight: bold;
          color: #f00;
        }
      }
    }
  }
}
</style>
