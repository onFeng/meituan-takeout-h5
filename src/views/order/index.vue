<template>
  <div class="order">
    <Header title="订单"></Header>
    <div class="content">
      <van-tabs color="#ffc400">
        <van-tab v-for="(item, index) in tabData" :key="index" :title="item">
          <van-loading v-if="loading" />
          <template v-else>
            <div v-for="order in getOrderListByTab(item)" :key="order.id">
              <van-cell
                :title="'订单号：' + order.id"
                :value="order.status"
              />
              <van-cell title="下单时间" :value="order.created_at" />
              <van-card
                v-for="(food, foodIndex) in order.foods"
                :key="foodIndex"
                :num="food.num"
                :price="food.price"
                :title="food.title"
                :thumb="food.pic"
              />
              <van-cell title="合计" :value="'￥' + order.total_price" />
            </div>
            <Empty v-if="!getOrderListByTab(item).length"></Empty>
          </template>
        </van-tab>
      </van-tabs>
    </div>
    <Footer></Footer>
  </div>
</template>

<script setup>
import Header from "@/components/Header.vue";
import Empty from "@/components/Empty.vue";
import { getOrderList } from "@/api/api";
import { ref, onMounted } from "vue";
let tabData = ref(["全部", "交易完成", "待付款", "待发货", "已发货"]);
let orderList = ref([]);
const loading = ref(false);
const initOrder = async () => {
  loading.value = true;
  try {
    const res = await getOrderList();
    orderList.value = res;
  } catch (error) {
    console.error(error);
  } finally {
    loading.value = false;
  }
};
// 全部展示所有订单，其余按订单状态过滤
const getOrderListByTab = (tab) => {
  if (tab === "全部") {
    return orderList.value;
  }
  return orderList.value.filter((order) => order.status === tab);
};
onMounted(() => {
  initOrder();
});
</script>

<style lang="less" scoped>
.order {
  display: flex;
  flex-direction: column;
  height: 100%;
  .content {
    flex: 1;
    overflow-y: auto;
  }
}
</style>
