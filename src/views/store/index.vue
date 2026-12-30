<template>
  <div class="store">
    <Header :title="data.title"></Header>
    <div>
      <img :src="data.image" class="image" alt="" />
    </div>
    <!-- 店铺主体 -->
    <div class="main">
      <div class="foodsort">
        <img :src="data.image" alt="" />
      </div>
      <van-tabs color="#ffc400">
        <van-tab
          v-for="(item, index) in data.storeData"
          :key="index"
          :title="item.name"
        >
          <FoodList v-if="index === 0" :index="index" :FoodData="item.data" />
          <StoreReview
            v-else-if="item.name === '评价'"
            :storeId="storeId"
          />
          <StoreInfo
            v-else-if="item.name === '商家'"
            :merchant="data.merchant"
          />
          <div v-else class="merchant">{{ item.data.content }}</div>
        </van-tab>
      </van-tabs>
    </div>
    <van-action-bar>
      <van-action-bar-icon icon="chat-o" text="客服" />
      <van-action-bar-icon
        icon="cart-o"
        text="购物车"
        :badge="store.state.cartList.length"
        @click="toCart"
      />
      <van-action-bar-button
        type="warning"
        text="加入购物车"
        @click="handleAddCart"
      />
      <van-action-bar-button type="danger" text="立即购买" @click="goBuy" />
    </van-action-bar>
  </div>
</template>

<script setup>
import { showToast } from "vant";
import Header from "@/components/Header.vue";
import FoodList from "./components/FoodList.vue";
import { reactive, toRefs, onMounted, watch, computed } from "vue";
import { useStore } from "vuex";
import { useRouter, useRoute } from "vue-router";
import { addCart, getStoreData, getCartList } from "@/api/api";
import StoreReview from "./components/StoreReview.vue";
import StoreInfo from "./components/StoreInfo.vue";
import { getGuestCart, addGuestCart } from "@/utils/guestCart";
const store = useStore();
const router = useRouter();
const route = useRoute();
// 当前店铺 id：没有传参时默认第一家
const storeId = computed(() => Number(route.query.id) || 1);
let data = reactive({
  title: "鱼拿酸菜鱼",
  image:
    "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
  merchant: null,
  storeData: [
    {
      name: "点菜",
      data: {
        content: "点菜",
        items: [
          {
            text: "热销套餐",
            children: [
              {
                pic: "https://gimg2.baidu.com/image_search/src=http%3A%2F%2Fwww.cfcy168.com%2FUploadFiles%2F2020%2F2%2F15904074889874037.jpg&refer=http%3A%2F%2Fwww.cfcy168.com&app=2002&size=f9999,10000&q=a80&n=0&g=0n&fmt=jpeg?sec=1645421933&t=66b58fbba9dce6f6b397e38820de24dc",
                title: "隆江猪脚饭",
                num: 0,
                price: 25.0,
                id: 0,
                add: true,
              },
              {
                pic: "https://gimg2.baidu.com/image_search/src=http%3A%2F%2Fwww.cfcy168.com%2FUploadFiles%2F2020%2F2%2F15904074889874037.jpg&refer=http%3A%2F%2Fwww.cfcy168.com&app=2002&size=f9999,10000&q=a80&n=0&g=0n&fmt=jpeg?sec=1645421933&t=66b58fbba9dce6f6b397e38820de24dc",
                title: "隆江猪脚饭",
                num: 0,
                price: 25.0,
                id: 1,
                add: true,
              },
            ],
          },
          {
            text: "超级折扣",
            children: [
              {
                pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
                title: "无骨酸菜鱼+肥牛双拼",
                num: 0,
                price: 25.0,
                id: 5,
                add: true,
              },
              {
                pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
                title: "香辣水煮鱼+肥牛双拼",
                num: 0,
                price: 25.0,
                id: 6,
                add: true,
              },
            ],
          },
        ],
      },
    },
    {
      name: "评价",
      data: {
        content: "评价",
      },
    },
    {
      name: "商家",
      data: {
        content: "商家",
      },
    },
  ],
});

const getData = () => {
  getStoreData(route.query.id || 1).then((res) => {
    data.title = res.name;          // 店名
    data.image = res.image;         // 店面图
    data.merchant = res.merchant;   // 「商家」tab 信息
    data.storeData = res.storeData; // 菜单
  }).catch((err) => {
    console.error("店铺数据获取失败:", err);
  });
};
onMounted(async () => {
  getData();
  // 已登录：拉后端购物车；未登录：读本地游客购物车
  if (!localStorage.token) {
    store.state.cartList = getGuestCart();
    return;
  }
  try {
    const res = await getCartList();
    store.state.cartList = res;
  } catch (err) {
    // 获取购物车失败，忽略
  }
});
watch(() => route.query.id, () => getData());

// 处理加入购物车逻辑
async function handleAddCart(type) {
  // 1. 先收集所有数量 > 0 的菜（后端一次只能加一个菜，所以要逐条提交）
  const picked = [];
  data.storeData.forEach((item) => {
    item.data.items?.forEach((item) => {
      item.children.forEach((item) => {
        if (item.num > 0) picked.push(item);
      });
    });
  });
  if (picked.length === 0) {
    showToast("请选择商品");
    return;
  }

  // 未登录：先放进本地游客购物车，等结算时再引导登录
  if (!localStorage.token) {
    picked.forEach((food) => {
      addGuestCart(food, food.num);
      food.num = 0;
      food.add = true;
    });
    store.state.cartList = getGuestCart();
    showToast("已加入购物车，结算时登录即可");
    if (type === "buy") toCart();
    return;
  }

  // 2. 逐条提交给后端（food_id 用菜品 id，num 用你选的数量）
  try {
    for (const food of picked) {
      await addCart({ food_id: food.id, num: food.num });
    }
    showToast("已加入购物车");
    // 3. 加完把数量清零，避免再点一次重复累加（可选，但体验更好）
    picked.forEach((food) => {
      food.num = 0;
      food.add = true;
    });
    store.state.cartList = await getCartList();
    if (type === "buy") toCart();
  } catch (err) {
    console.error("加入购物车失败:", err);
  }
}
// 去购物车
function toCart() {
  router.push("/cart");
}
// 立即购买：选好数量后直接进确认订单页，完全不经过购物车
function goBuy() {
  // 1. 收集数量 > 0 的菜
  const picked = [];
  data.storeData.forEach((item) => {
    item.data.items?.forEach((item) => {
      item.children.forEach((item) => {
        if (item.num > 0) picked.push(item);
      });
    });
  });
  if (picked.length === 0) {
    showToast("请先选择商品");
    return;
  }

  // 2. 购买必须登录（确认订单页要读收货地址、下单要 token）
  if (!localStorage.token) {
    showToast("登录后才能购买");
    router.push({ path: "/login", query: { redirect: route.fullPath } });
    return;
  }

  // 3. 直接组装订单数据：这些菜没进购物车，标 directBuy 让下单后不去删购物车行
  store.commit(
    "CREATEORDER",
    picked.map((food) => ({
      id: food.id,
      food_id: food.id,
      title: food.title,
      pic: food.pic,
      price: food.price,
      num: food.num,
      directBuy: true,
    }))
  );

  // 4. 清空已选数量，跳到确认订单页
  picked.forEach((food) => {
    food.num = 0;
    food.add = true;
  });
  router.push("/createorder");
}
</script>

<style lang="less" scoped>
.store {
  display: flex;
  flex-direction: column;
  height: 100%;
  overflow: hidden;
}
.image {
  width: 100%;
  flex-shrink: 0;
}
.main {
  background: #fff;
  flex: 1;
  min-height: 0;
  overflow-y: auto;
  margin-top: -50px;
  border-radius: 15px 15px 0 0;
  padding-bottom: 70px;
  .foodsort {
    padding: 0 15px;
    margin-top: -15px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    img {
      width: 80px;
      height: 80px;
      border-radius: 15px;
    }
  }
}
</style>
