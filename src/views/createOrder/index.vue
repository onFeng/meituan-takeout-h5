<template>
  <div class="create">
    <Header title="生成订单"></Header>
    <van-contact-card
      type="edit"
      :tel="data.tel"
      :name="data.name"
      @click="onEdit"
    />
    <div class="content">
      <div v-for="(item, index) in store.state.orderList" :key="index">
        <van-card
          :num="item.num"
          :price="item.price"
          :title="item.title"
          :thumb="item.pic"
        />
      </div>
    </div>
    <div class="order">
      <div style="padding: 10px">
        <div class="price">
          <span>商品金额</span>
          <span>￥{{ totalPrice }}元</span>
        </div>
        <van-button
          type="primary"
          color="#ffc400"
          class="button"
          @click="goorder"
          >生成订单</van-button
        >
      </div>
    </div>
  </div>
</template>

<script setup>
import Header from "@/components/Header.vue";
import { onMounted, ref } from "vue";
import { useRouter, useRoute } from "vue-router";
import { useStore } from "vuex";
import { showConfirmDialog, showToast } from "vant";
import { getAddressList, createOrder, deleteCart, getCartList } from "@/api/api";
const store = useStore();
const router = useRouter();
const route = useRoute();
const data = ref({
  tel: "",
  name: "",
});
let totalPrice = ref(0);
// 选中的收货地址 id，下单时使用
let addressId = "";
// 生成订单总价格
const createPrice = () => {
  let sum = 0;
  store.state.orderList.forEach((item) => {
    sum += item.num * item.price;
  });
  totalPrice.value = sum;
};
// 初始化地址：从后端拉取，优先默认地址
const initAddress = async () => {
  try {
    const res = await getAddressList();
    if (!res || !res.length) {
      // 不强制跳转：用户可能想先返回改菜或取消下单，强制跳会让地址页返回后又被踢回来
      showToast("请点击上方添加收货地址");
      return;
    }
    const addr = res.find((item) => item.isDefault) || res[0];
    data.value.name = addr.name;
    data.value.tel = addr.tel;
    addressId = addr.id;
  } catch (err) {
    console.error("获取收货地址失败:", err);
  }
};
// 生成订单
const goorder = async () => {
  if (!store.state.orderList.length) {
    showToast("订单不能为空");
    return;
  }
  if (!addressId) {
    showToast("请先添加收货地址");
    return;
  }
  // 弹确认框，用户取消则什么都不做
  try {
    await showConfirmDialog({
      title: "确认支付",
      message: `需支付 ￥${totalPrice.value} 元，确认支付吗？`,
    });
  } catch (err) {
    return;
  }
  try {
    // 组装下单数据（food_id 是菜品 id，num 是购买数量）
    const foods = store.state.orderList.map((i) => ({
      food_id: i.food_id,
      num: i.num,
    }));
    await createOrder({ address_id: addressId, foods });
    showToast("支付成功");
    // 把已下单的购物车行从后端删除（立即购买的菜不在购物车里，跳过）
    for (const row of store.state.orderList) {
      if (!row.directBuy) await deleteCart({ id: row.id });
    }
    // 重新拉取购物车并写回，刷新角标与购物车页
    const res = await getCartList();
    store.state.cartList = res;
    router.push("/order");
  } catch (err) {
    console.error("生成订单失败:", err);
  }
};
function onEdit() {
  router.push("/address");
}
onMounted(() => {
  createPrice();
  initAddress();
});
</script>

<style lang="less" scoped>
.order {
  position: fixed;
  bottom: 0;
  width: 100%;
  background: #fff;
  .price {
    display: flex;
    justify-content: space-between;
    font-size: 16px;
    height: 30px;
    line-height: 30px;
    span:nth-child(2) {
      color: red;
      font-weight: bold;
    }
  }
  .van-button {
    width: 100%;
    margin-top: 5px;
  }
}
</style>
