<template>
  <div class="cartDetail">
    <van-checkbox-group v-model="checked" @change="singleSelect">
      <div v-for="(item, index) in store.state.cartList" :key="index">
        <ListItem
          :FoodItem="item"
          :handleChange="handleChange"
          :isCheckBox="true"
        ></ListItem>
      </div>
    </van-checkbox-group>
    <van-submit-bar
      class="submitOrder"
      :price="allprice"
      button-text="提交订单"
      button-color="#ffc400"
      @submit="onSubmit"
      v-if="!store.state.isBuy"
    >
      <van-checkbox
        v-model="checkedAll"
        checked-color="#ffc400"
        @click="selectAll"
        >全选</van-checkbox
      >
    </van-submit-bar>
    <div class="buy" v-else>
      <div class="left">
        <van-checkbox
          v-model="checkedAll"
          checked-color="#ffc400"
          @click="selectAll"
          >全选</van-checkbox
        >
      </div>
      <div class="right">
        <van-button
          type="primary"
          size="normal"
          color="#ffc400"
          round
          @click="deleteShop"
          >删除</van-button
        >
      </div>
    </div>
  </div>
</template>

<script setup>
import ListItem from "@/components/ListItem.vue";
import { ref, onMounted, computed } from "vue";
import { useStore } from "vuex";
import { showToast } from "vant";
import { useRouter } from "vue-router";
import { updateCart, deleteCart, getCartList } from "@/api/api";
import { getGuestCart, saveGuestCart } from "@/utils/guestCart";
const { changeShow } = defineProps(["changeShow"]);
const store = useStore();
const router = useRouter();
let checked = ref([]);
// 控制全选状态
let checkedAll = ref(true);
// 确保在购物车页点击步进器，能同步修改store的数据里cartList的num数据
async function handleChange(value, detail) {
  // 步进器的 name 绑定的是购物车行 id
  const item = store.state.cartList.find(
    (item) => item.id === Number(detail.name)
  );
  if (!item) return;
  item.num = value;
  // 游客：只改本地，等登录结算时再合并到后端
  if (!localStorage.token) {
    saveGuestCart(store.state.cartList);
    return;
  }
  try {
    await updateCart({ id: item.id, num: value });
  } catch (err) {
    console.error("修改购物车数量失败:", err);
  }
}
// 处理加入购物车后复选框全选问题
function init() {
  checked.value = store.state.cartList.map((item) => item.id);
}
// 单选
function singleSelect(result) {
  // console.log(result);
  if (result.length !== store.state.cartList.length) {
    checkedAll.value = false;
  } else {
    checkedAll.value = true;
  }
  // 更新选中的商品
  checked.value = result;
}

// 全选
function selectAll() {
  if (checked.value.length !== store.state.cartList.length) {
    init();
  } else {
    checked.value = [];
  }
}

function deleteLogic(type) {
  return store.state.cartList.filter((item) => {
    return type === "delete"
      ? !checked.value.includes(item.id)
      : checked.value.includes(item.id);
  });
}

// 合计
let allprice = computed(() => {
  let sum = 0;
  const newList = deleteLogic();
  newList.forEach((item) => {
    sum += item.num * item.price;
  });
  return sum * 100;
});

// 删除商品
async function deleteShop() {
  // 删除后剩下的商品（仅用于对照原有逻辑）
  const value = deleteLogic("delete");
  // 当前勾选、需要删除的购物车行
  const delList = deleteLogic();
  // 游客：直接改本地游客购物车
  if (!localStorage.token) {
    saveGuestCart(value);
    store.state.cartList = value;
    init();
    if (!value.length) {
      changeShow();
      store.commit("CHANGEISIN");
    }
    return;
  }
  try {
    for (const row of delList) {
      await deleteCart({ id: row.id });
    }
    // 重新拉取最新购物车并同步勾选态
    const res = await getCartList();
    store.state.cartList = res;
    init();
    if (!value.length) {
      changeShow();
      store.commit("CHANGEISIN");
    }
  } catch (err) {
    console.error("删除购物车商品失败:", err);
  }
}

// 提交订单
function onSubmit() {
  if (!checked.value.length) {
    showToast("请选择要购买的商品");
    return;
  }
  // 只有结算/支付这一步才要求登录
  if (!localStorage.token) {
    showToast("登录后即可提交订单");
    router.push({ path: "/login", query: { redirect: "/cart" } });
    return;
  }
  const orderList = deleteLogic();
  store.commit("CREATEORDER", orderList);
  router.push({ path: "/createorder", query: { name: checked.value } });
}
onMounted(async () => {
  // 游客：读本地购物车；已登录：拉后端购物车
  if (!localStorage.token) {
    store.state.cartList = getGuestCart();
    init();
    return;
  }
  try {
    const res = await getCartList();
    store.state.cartList = res;
  } catch (err) {
    console.error("获取购物车列表失败:", err);
  }
  init();
});
</script>

<style lang="less" scoped>
.cartDetail {
  margin: 10px;
  .submitOrder {
    position: fixed;
    width: 100%;
    bottom: 50px;
  }
  .buy {
    display: flex;
    justify-content: space-between;
    align-items: center;
    height: 50px;
    background: #fff;
    position: fixed;
    bottom: 50px;
    left: 0;
    width: 100%;
    .left {
      margin-left: 16px;
      font-size: 14px;
    }
    .right {
      margin-right: 16px;
      /deep/.van-button {
        width: 110px;
        height: 40px;
        line-height: 40px;
      }
    }
  }
}
</style>
