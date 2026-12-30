<template>
  <div class="cart">
    <Header title="购物车" :right="true"></Header>
    <div class="content">
      <CartDetail v-if="isShow" :changeShow="changeShow"></CartDetail>
      <Empty v-else></Empty>
    </div>

    <Footer></Footer>
  </div>
</template>

<script setup>
import Header from "@/components/Header.vue";
import Empty from "@/components/Empty.vue";
import CartDetail from "./components/cartDetail.vue";
import { ref, onMounted } from "vue";
import { useStore } from "vuex";
import { getCartList } from "@/api/api";
import { getGuestCart } from "@/utils/guestCart";

const store = useStore();
let isShow = ref(false);  // 默认先显示空状态，等数据回来再切换

function init() {
  if (store.state.cartList.length === 0) {
    isShow.value = false;
  }
}
// 控制兜底样式的状态
function changeShow() {
  isShow.value = false;
}
function fetchCartData() {
  // 未登录：展示本地游客购物车
  if (!localStorage.token) {
    const list = getGuestCart();
    store.state.cartList = list;
    isShow.value = list.length > 0;
    return;
  }
  getCartList().then((res) => {
    // 把后端返回的购物车数组存进 vuex，替换掉原来的内存数据
    store.state.cartList = res;
    // 如果购物车有东西，就显示列表；没有就显示"空购物车"兜底图
    isShow.value = res.length > 0;
  }).catch((err) => {
    console.error("获取购物车失败:", err);
    isShow.value = false;  // 出错也显示空状态
  });
}

onMounted(() => {
  init();
  fetchCartData();
});
</script>

<style lang="less" scoped>
.cart {
  display: flex;
  flex-direction: column;
  height: 100%;
  .content {
    flex: 1;
    overflow-y: auto;
  }
}
</style>
