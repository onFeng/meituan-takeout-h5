# 仿美团H5项目

需要开发的页面

- 首页
- 购物车
- 订单
- 个人中心
- 店铺
- 生成订单
- 地址管理
- 编辑地址
- 新增地址
- 账号管理
- 注册
- 登录

主要功能点

- 店铺商品的加入购物车功能
- 商品的下单功能
- 用户地址管理功能
- 账号管理功能
- 注册登录功能

## 效果图：

<img src='./images/首页.png'>

<img src='./images/店铺.png'>

<img src='./images/购物车.png'>

<img src='./images/删除购物车.png'>

<img src='./images/生成订单.png'>

<img src='./images/地址管理.png'>

<img src='./images/编辑地址.png'>

<img src='./images/新增地址.png'>

<img src='./images/订单生成成功.png'>

<img src='./images/订单页.png'>

<img src='./images/我的.png'>

<img src='./images/注册.png'>

<img src='./images/登录.png'>

<img src='./images/用户管理.png'>





## 一、仿美团项目之项目搭建和初始化配置

### 安装vue的脚手架

```
npm install -g @vue/cli
```

### **简介：项目搭建初始化配置**

`rem` 适配

安装

```
yarn add postcss-pxtorem@5.1.1 amfe-flexible -S
```

1. amfe-flexible
   amfe-flexible是配置可伸缩布局方案，主要是将1rem设为viewWidth/10。

2. postcss-pxtorem
   postcss-pxtorem是postcss的插件，用于将像素单元生成rem单位。

- 文件配置

  ```js
  // postcss.config.cjs
  
  module.exports = {
    plugins: {
      "postcss-pxtorem": {
        rootValue: 16,
        propList: ["*"],
      },
    },
  };
  ```

- 引入

  ```js
  // main.js
  import 'amfe-flexible';
  ```

### 阿里巴巴矢量图标库的使用

1. 点击素材库，将某个图标加入购物车

2. 点击右上方购物车将图标添加至项目，这个项目可以自己新建

3. 点击上方导航“资源管理”=》“我的项目”=》“选择刚刚添加图标的项目”

4. 选择symbol，生成在线链接

   ### 第一步：拷贝项目下面生成的symbol代码：

   ```js
   //at.alicdn.com/t/font_8d5l8fzk5b87iudi.js
   ```

   ### 第二步：加入通用css代码（引入一次就行）：

   ```js
   <style type="text/css">
       .icon {
          width: 1em; height: 1em;
          vertical-align: -0.15em;
          fill: currentColor;
          overflow: hidden;
       }
   </style>
   ```

   ### 第三步：挑选相应图标并获取类名，应用于页面：

   ```js
   <svg class="icon" aria-hidden="true">
       <use xlink:href="#icon-xxx"></use>
   </svg>
   ```

### 安装配置路由

安装

```
yarn add vue-router@4
```

### `less` 预处理器

安装

```
yarn add less less-loader@7 -S
```

### `vant` 组件库的引入

安装

```
yarn add i vant@next -S
```

- 全局使用

  ```js
  import { createApp } from 'vue';
  // 1. 引入你需要的组件
  import { Button } from 'vant';
  // 2. 引入组件样式
  import 'vant/lib/index.css';
  
  const app = createApp();
  
  // 3. 注册你需要的组件
  app.use(Button);
  ```

- 按需使用

  1. 安装插件
     yarn add unplugin-vue-components -D
  2. 配置插件（在vue-cli的项目中）

  ```js
    const { VantResolver } = require('unplugin-vue-components/resolvers');
    const ComponentsPlugin = require('unplugin-vue-components/webpack');
  
    module.exports = {
      configureWebpack: {
        plugins: [
          ComponentsPlugin({
            resolvers: [VantResolver()],
          }),
        ],
      },
    };
  ```

- 使用组件

  ```js
    <template>
      <van-button type="primary" />
    </template>
  ```

- base.less

```less
  html,
  body {
    padding: 0;
    margin: 0;
    background-color: #f5f5f5;
  }
  html,
  body,
  #app {
    height: 100%;
  }

  textarea {
    border: none;
    outline: none;
  }
  button {
    border: none;
    outline: none;
  }
  a {
    text-decoration: none;
    color: #333;
  }
  li {
    list-style-type: none;
  }

```

## 二.路由搭建

router/index.js

```js
import { createRouter, createWebHashHistory } from "vue-router";
const router = createRouter({
  history: createWebHashHistory(),
  routes: [
    {
      path: "/",
      redirect: "/home",
    },
    {
      path: "/home",
      name: "home",
      component: () => import("@/views/home"),
    },
    {
      path: "/cart",
      name: "cart",
      component: () => import("@/views/cart"),
    },
    {
      path: "/order",
      name: "order",
      component: () => import("@/views/order"),
    },
    {
      path: "/mine",
      name: "mine",
      component: () => import("@/views/mine"),
    },
    {
      path: "/store",
      name: "store",
      component: () => import("@/views/store"),
    },
    {
      path: "/:pathMatch(.*)", //pathMatch(.*) .匹配除换行之外的任何单个字符，*匹配前面的字符零次或多次
      component: () => import("@/views/notpage"),
    },
  ],
});
export default router;
```

main.js

```js
import { createApp } from "vue";
import App from "./App.vue";
import "@/assets/base.css";
import "amfe-flexible";
import router from "@/router";
import store from "@/store";
import "vant/es/toast/style";

// 1. 引入你需要的组件
// import { Button } from "vant";
// 2. 引入组件样式
// import "vant/lib/index.css";
const app = createApp(App);
app.use(router).use(store);
app.mount("#app");
```

## 三、项目目录结构

```
src
│  App.vue
│  main.js
│
├─api
│  │  api.js
│  │  mock.js
│  │  request.js
│  │
│  └─mockData
│          homeApi.js
│          storeApi.js
│
├─assets
│  │  base.css
│  │  header.png
│  │  reset.css
│  │
│  └─images
│          food.jpg
│          header.png
│          logo.png
│          yuna.jpg
│
├─components
│      Empty.vue
│      Footer.vue
│      Header.vue
│      HelloWorld.vue
│      ListItem.vue
│
├─router
│      index.js
│
├─store
│      index.js
│      mutation-types.js
│      mutations.js
│
└─views
    ├─address
    │      index.vue
    │
    ├─addressEdit
    │      index.vue
    │
    ├─cart
    │  │  index.vue
    │  │
    │  └─components
    │          cartDetail.vue
    │
    ├─createOrder
    │      index.vue
    │
    ├─home
    │  │  index.vue
    │  │
    │  └─components
    │          itemContent.vue
    │          tabItem.vue
    │
    ├─login
    │      index.vue
    │
    ├─mine
    │      index.vue
    │
    ├─notpage
    │      index.vue
    │
    ├─order
    │      index.vue
    │
    ├─register
    │      index.vue
    │
    ├─store
    │  │  index.vue
    │  │
    │  └─components
    │          FoodList.vue
    │          FoodListItem.vue
    │
    └─userinfoEdit
            index.vue
```



## 四、首页布局

### home/index.vue

```vue
<template>
  <div class="home">
    <div class="content">
      <!-- 头部 -->
      <div class="header">
        <div class="text">外卖</div>
        <div class="location">
          <van-icon name="location" color="#333" />
          <span @click="goMine">{{ nickname }}</span>
          <van-icon name="arrow" />
        </div>
      </div>
      <!-- 主体 -->
      <div class="main">
        <div class="main-bg">
          <div class="search">
            <input type="text" name="" id="" />
            <span class="text">搜索</span>
          </div>
          <div class="sort">
            <div class="big-sort">
              <div v-for="(item, index) in big_sort" :key="index">
                <svg class="icon" aria-hidden="true">
                  <use :xlink:href="`#${item.icon}`"></use>
                </svg>
                <span>{{ item.name }}</span>
              </div>
            </div>
            <div class="small-sort">
              <div v-for="(item, index) in small_sort" :key="index">
                <svg class="icon" aria-hidden="true">
                  <use :xlink:href="`#${item.icon}`"></use>
                </svg>
                <span>{{ item.name }}</span>
              </div>
            </div>
          </div>
          <div class="tab">
            <van-tabs v-model:active="active" color="red">
              <van-tab
                v-for="(item, index) in centent_nav_list"
                :key="index"
                :title="item.tab"
              >
                <tab-item :tabItem="item.data"></tab-item>
              </van-tab>
            </van-tabs>
          </div>
        </div>
      </div>
    </div>
    <Footer></Footer>
  </div>
</template>

<script setup>
import { reactive, toRefs, ref, onMounted } from "vue";
import tabItem from "./components/tabItem.vue";
import router from "@/router";
// import { getHomeData } from "@/api/api";
const { big_sort, small_sort, centent_nav_list } = toRefs(
  reactive({
    big_sort: [
      {
        name: "美食",
        icon: "icon-meishi",
      },
      {
        name: "甜点饮品",
        icon: "icon-tiandianmianbaodangaoshuiguotiandian",
      },
      {
        name: "超市便利",
        icon: "icon-chaoshigouwu",
      },
      {
        name: "生鲜果蔬",
        icon: "icon-shengxian-putao",
      },
      {
        name: "买药",
        icon: "icon-shipinyaopin",
      },
    ],
    small_sort: [
      {
        name: "午餐",
        icon: "icon-yingyangwucanjihua",
      },
      {
        name: "买酒",
        icon: "icon-app_scenes_cocktail_",
      },
      {
        name: "新鲜水果",
        icon: "icon-xinxianguoshu_xinxianshuiguopingguo",
      },
      {
        name: "汉堡披萨",
        icon: "icon-hanbaopisa",
      },
      {
        name: "休闲鞋",
        icon: "icon-icon_cloths-",
      },
      {
        name: "夜宵",
        icon: "icon-yexiao",
      },
      {
        name: "吐司",
        icon: "icon-tusi",
      },
      {
        name: "跑腿",
        icon: "icon-paotuiAPP",
      },
      {
        name: "美人佳丽",
        icon: "icon-face",
      },
      {
        name: "全部分类",
        icon: "icon-classquanbufenlei",
      },
    ],
    centent_nav_list: [
      {
        tab: "天天神券",
        data: [
          {
            pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
            title: "酸菜鱼",
            sales: "2888",
            price: "20",
            label: ["门店上新", "很下饭"],
          },
          {
            pic: "https://gimg2.baidu.com/image_search/src=http%3A%2F%2Fwww.cfcy168.com%2FUploadFiles%2F2020%2F2%2F15904074889874037.jpg&refer=http%3A%2F%2Fwww.cfcy168.com&app=2002&size=f9999,10000&q=a80&n=0&g=0n&fmt=jpeg?sec=1645421933&t=66b58fbba9dce6f6b397e38820de24dc",
            title: "隆江猪脚饭",
            sales: "2888",
            price: "20",
            label: ["门店上新", "很下饭"],
          },
          {
            pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
            title: "酸菜鱼",
            sales: "2888",
            price: "20",
            label: ["门店上新", "很下饭"],
          },
          {
            pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
            title: "酸菜鱼",
            sales: "2888",
            price: "20",
            label: ["门店上新", "很下饭"],
          },
        ],
      },
      {
        tab: "减配送费",
        data: [
          {
            pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
            title: "酸菜鱼",
            sales: "2888",
            price: "20",
            label: ["门店上新", "很下饭"],
          },
        ],
      },
      {
        tab: "点评高分",
        data: [
          {
            pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
            title: "酸菜鱼",
            sales: "2888",
            price: "20",
            label: ["门店上新", "很下饭"],
          },
          {
            pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
            title: "酸菜鱼",
            sales: "2888",
            price: "20",
            label: ["门店上新", "很下饭"],
          },
        ],
      },
      {
        tab: "会员满减",
        data: [
          {
            pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
            title: "酸菜鱼",
            sales: "2888",
            price: "20",
            label: ["门店上新", "很下饭"],
          },
          {
            pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
            title: "酸菜鱼",
            sales: "2888",
            price: "20",
            label: ["门店上新", "很下饭"],
          },
        ],
      },
    ],
  })
);
const active = ref(0);
const nickname = ref("json");
const initNickName = () => {
  if (localStorage.userinfo) {
    let userinfo = JSON.parse(localStorage.userinfo);
    nickname.value = userinfo.name;
  }
};
const goMine = () => {
  router.push("/mine");
};
// const getData = () => {
//   getHomeData().then((res) => {
//     console.log(res);
//     big_sort.value = res.big_sort;
//     small_sort.value = res.small_sort;
//     centent_nav_list.value = res.centent_nav_list;
//   });
// };

onMounted(() => {
  initNickName();
  // getData();
});
</script>

<style lang="less" scoped>
.home {
  display: flex;
  flex-direction: column;
  height: 100%;
  .content {
    flex: 1;
    overflow-y: auto;
    .header {
      padding: 20px 20px 40px 20px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: linear-gradient(to bottom, #ffc400, #fff);
      .text {
        font-size: 16px;
        font-weight: 600;
      }
      .location {
        font-size: 14px;
        span {
          padding: 0 5px;
        }
      }
    }
    .main {
      margin-top: -20px;
      .main-bg {
        padding: 20px 10px 0 10px;
        background: linear-gradient(#fff, #f5f5f5);
        border-radius: 30px 30px 0 0;
        .search {
          position: relative;
          // overflow: hidden;
          input {
            width: 100%;
            height: 35px;
            border-radius: 20px;
            border: 1px solid #ffc400;
            box-sizing: border-box;
          }
          .text {
            position: absolute;
            right: 0;
            top: 0;
            background-color: #ffc400;
            height: 35px;
            line-height: 35px;
            text-align: center;
            font-size: 14px;
            border-radius: 20px;
            padding: 0 12px;
          }
        }
        .sort {
          padding: 20px 10px 10px 10px;
          .big-sort {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            align-items: center;
            div {
              flex: 1;
              display: flex;
              flex-direction: column;
              align-items: center;
              .icon {
                width: 40px;
                height: 40px;
              }
              span {
                font-size: 14px;
              }
            }
          }
          .small-sort {
            margin-top: 15px;
            display: flex;
            flex-wrap: wrap;
            div {
              width: 20%;
              display: flex;
              flex-direction: column;
              align-items: center;
              // margin-bottom: 10px;
              .icon {
                width: 20px;
                height: 20px;
                padding: 5px;
              }
              span {
                font-size: 12px;
              }
            }
          }
        }
      }
    }
  }
}
/deep/.van-tabs__wrap {
  border-radius: 10px;
  background-color: #fff;
}
</style>

```

### 首页子组件home/components/tabItem.vue

```vue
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
```

### 首页子组件home/components/itemContent.vue

```vue
<template>
  <div class="itemContent" @click="toStore">
    <div class="left">
      <img :src="itemContent.pic" alt="" />
    </div>
    <div class="right">
      <div class="title">{{ itemContent.title }}</div>
      <div class="sales">{{ itemContent.sales }}</div>
      <div class="price">{{ itemContent.price }}</div>
      <div class="label">
        <div v-for="(item, index) in itemContent.label" :key="index">
          {{ item }}
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useRouter } from "vue-router";
const router = useRouter();
defineProps(["itemContent"]);
function toStore() {
  router.push("/store");
}
</script>

<style lang="less" scoped>
.itemContent {
  display: flex;

  background-color: #fff;
  padding: 10px;
  border-radius: 10px;
  margin-bottom: 5px;
  .left {
    display: flex;
    align-items: center;
    margin-right: 15px;
    img {
      width: 130px;
      height: 130px;
      border-radius: 10px;
    }
  }
  .right {
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    .title {
      font-size: 16px;
      font-weight: bold;
    }
    .sales,
    .price {
      font-size: 14px;
    }
    .label {
      display: flex;
      div {
        font-size: 12px;
        background: #ffc400;
        border-radius: 5px;
        padding: 0 3px;
      }
      div:not(:first-child) {
        margin-left: 5px;
      }
    }
  }
}
</style>
```

## 五、店铺页面

### store/index.vue

```vue
<template>
  <div class="store">
    <Header title="店铺"></Header>
    <div>
      <img src="@/assets/images/yuna.jpg" class="image" alt="" />
    </div>
    <!-- 店铺主体 -->
    <div class="main">
      <div class="foodsort">
        <div class="title">{{ data.title }}</div>
        <img :src="data.image" alt="" />
      </div>
      <van-tabs color="#ffc400">
        <van-tab
          v-for="(item, index) in data.storeData"
          :key="index"
          :title="item.name"
        >
          <FoodList :index="index" :FoodData="item.data" />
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
import { reactive, toRefs, onMounted } from "vue";
import { useStore } from "vuex";
import { useRouter } from "vue-router";
// import { getStoreData } from "@/api/api";
const store = useStore();
const router = useRouter();
let data = reactive({
  title: "鱼拿酸菜鱼",
  image:
    "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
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

// const getData = () => {
//   getStoreData().then((res) => {
//     console.log(res);
//     data.storeData = res;
//   });
// };
// onMounted(() => {
//   getData();
// });

// 处理加入购物车逻辑
function handleAddCart(type) {
  const newList = store.state.cartList || [];
  data.storeData.forEach((item) => {
    item.data.items?.forEach((item) => {
      item.children.forEach((item) => {
        if (item.num > 0) {
          newList.push(item);
        }
      });
    });
  });
  if (newList.length === 0) {
    // debugger;
    showToast("请选择商品");
    return;
  }
  store.commit("ADDCART", newList);
  type === "buy" ? toCart() : "";
}
// 去购物车
function toCart() {
  router.push("/cart");
}
// 立即购买
function goBuy() {
  // handleAddCart("buy");
  toCart();
}
</script>

<style lang="less" scoped>
.image {
  width: 100%;
}
.main {
  background: #fff;
  position: fixed;
  width: 100%;
  margin-top: -50px;
  border-radius: 15px;
  height: 300px;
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

```

### 子组件store/components/FootList.vue

```vue
<template>
  <div class="food-list" v-if="index === 0">
    <van-tree-select
      v-model:main-active-index="activeIndex"
      height="88vw"
      :items="items"
      @click-nav="vanTreeIndex"
    >
      <template #content>
        <div v-for="(item, index) in subItem" :key="index">
          <FoodListItem
            :FoodItem="item"
            :handleAdd="handleAdd"
            :handleChange="handleChange"
          ></FoodListItem>
        </div>
      </template>
    </van-tree-select>
  </div>
  <div v-else>{{ FoodData.content }}</div>
</template>

<script setup>
const props = defineProps(["index", "FoodData"]);
import { ref, reactive, toRefs } from "vue";
import FoodListItem from "./FoodListItem.vue";
const activeIndex = ref(0);
let items = reactive([{ text: "分组 1" }, { text: "分组 2" }]);
let subItem = reactive([""]);
// 初始化数据替换掉items的每一项text

const initData = () => {
  let newArry = [];
  props.FoodData.items?.forEach((item, index) => {
    newArry.push({ text: item.text });
    // 将右侧点击到的菜单项的索引值与右侧内容区展示的索引值对应
    if (activeIndex.value === index) {
      subItem = item.children;
    }
  });
  items = newArry;
};
initData();
//
function vanTreeIndex(i) {
  // console.log(activeIndex);
  activeIndex.value = i;
  initData();
}
// 处理加号图标的隐藏
function handleAdd(id) {
  subItem.forEach((item) => {
    if (item.id === id) {
      item.add = false;
      item.num += 1;
    }
  });
}
// 步进器的值修改数据的值
function handleChange(val, detail) {
  console.log(val, detail);
  subItem.forEach((item) => {
    if (item.id === detail.name) {
      item.num = val;
    }
  });
  console.log(subItem);
}
</script>

<style lang="less" scoped></style>

```

### 子组件store/components/FootListItem.vue

```vue
<template>
  <div class="foodlistItem">
    <div class="left">
      <img src="@/assets/images/food.jpg" alt="" />
    </div>
    <div class="text">
      <div class="name">{{ FoodItem.title }}</div>
      <div class="icon">
        <!-- 加号图标 -->
        <van-icon
          name="add-o"
          v-if="FoodItem.add"
          @click="handleAdd(FoodItem.id)"
        />
        <!-- 步进器 -->
        <van-stepper
          v-else
          v-model="FoodItem.num"
          @change="handleChange"
          :name="FoodItem.id"
        />
      </div>
    </div>
    <div class="right">
      <div class="price">￥{{ FoodItem.price }}</div>
    </div>
  </div>
</template>

<script setup>
defineProps(["FoodItem", "handleAdd", "handleChange"]);
</script>

<style lang="less" scoped>
.foodlistItem {
  display: flex;
  padding: 10px;
  justify-content: space-between;
  .left {
    margin-right: 10px;
    display: flex;
    align-items: center;
    img {
      width: 80px;
      height: 80px;
      border-radius: 5px;
    }
  }

  .text {
    width: 100px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    .name {
      font-size: 14px;
      font-weight: 600;
    }
    .icon {
      display: flex;
      align-items: center;
    }
  }
  .right {
    display: flex;
    flex: 1;
    .price {
      font-weight: bold;
    }
  }
}
/deep/.van-icon {
  color: red;
  font-size: 16px;
  margin-left: 60px;
}
</style>

```

## 六、仓库store

store/index.js

```js
import { createStore } from "vuex";
export default createStore({
  state: {
    cartList: [], //购物车数据
  },
  mutations: {
    addCart(state, val) {
      state.cartList = val;
    },
  },
});
```

## 七、购物车页面

### views/cart/index.vue

```vue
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
const store = useStore();
let isShow = ref(true);

function init() {
  if (store.state.cartList.length === 0) {
    isShow.value = false;
  }
}
// 控制兜底样式的状态
function changeShow() {
  isShow.value = false;
}

onMounted(() => {
  init();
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

```

### 子组件cart/components/cartDetail.vue

```vue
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
const { changeShow } = defineProps(["changeShow"]);
const store = useStore();
const router = useRouter();
let checked = ref([]);
// 控制全选状态
let checkedAll = ref(true);
// 确保在购物车页点击步进器，能同步修改store的数据里cartList的num数据
function handleChange(value, detail) {
  console.log(value, detail);
  store.state.cartList.forEach((item) => {
    // 点击的id值与复选框的name绑定的id值一样
    if (item.id === detail.name) {
      item.num = value;
    }
  });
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
function deleteShop() {
  const value = deleteLogic("delete");
  store.commit("DELETESHOP", value);
  if (!store.state.cartList.length) {
    changeShow();
    store.commit("CHANGEISIN");
  }
}

// 提交订单
function onSubmit() {
  if (checked.value.length) {
    const orderList = deleteLogic();
    store.commit("CREATEORDER", orderList);
    router.push({ path: "/createorder", query: { name: checked.value } });
  } else {
    showToast("请选择要购买的商品");
  }
}
onMounted(() => {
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

```

## 八、生成订单页面

views/createOrder/index.vue

```vue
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
import { showDialog } from "vant";
const store = useStore();
const router = useRouter();
const route = useRoute();
const data = ref({
  tel: "13255552558",
  name: "翠花",
});
let totalPrice = ref(0);
// 生成订单总价格
const createPrice = () => {
  let sum = 0;
  store.state.orderList.forEach((item) => {
    sum += item.num * item.price;
  });
  totalPrice.value = sum;
};
// 初始化地址
const initAddress = () => {
  store.state.userAddress.forEach((item) => {
    if (item.isDefault) {
      data.value.name = item.name;
      data.value.tel = item.tel;
    }
  });
};
// 生成订单
const goorder = () => {
  showDialog({
    title: "提示",
    message: "订单生成成功",
  }).then(() => {
    // 要和购物车联系起来(购物车数据选中的商品要剔除，剩下未选中的商品留下)
    const newList = store.state.cartList.filter((item) => {
      // debugger;
      return !route.query.name.includes(item.id + "");
    });
    store.commit("DELETESHOP", newList);
    // 订单数据要拼接上一次的
    store.commit("ORDERLISTEND");
    router.push("/order");
  });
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

```

## 九、地址管理页面

### views/address/index.vue

```vue
<template>
  <div>
    <Header title="管理地址"></Header>
    <van-address-list
      v-model="chosenAddressId"
      :list="list"
      default-tag-text="默认"
      @add="onAdd"
      @edit="onEdit"
    />
  </div>
</template>

<script setup>
import Header from "@/components/Header.vue";
import { useStore } from "vuex";
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
const store = useStore();
const router = useRouter();
let list = ref([]);
const chosenAddressId = ref("1");
const initAddress = () => {
  list.value = store.state.userAddress.map((item) => {
    return {
      id: item.id,
      name: item.name,
      tel: item.tel,
      address: `${item.province}${item.city}${item.county}${item.addressDetail}`,
      isDefault: item.isDefault,
    };
  });
};
const onAdd = () => {
  router.push({ path: "/addressedit", query: { type: "add" } });
};
const onEdit = (item) => {
  router.push({ path: "/addressedit", query: { name: item.id, type: "edit" } });
};
onMounted(() => {
  initAddress();
});
</script>

<style lang="less" scoped>
/deep/.van-tag--primary {
  background: red;
}
/deep/.van-button--primary {
  background: #ffc400;
  border: 1px solid #ffc400;
}
</style>
```

## 十、地址编辑新增页面

### views/addressEdit/index.vue

```vue
<template>
  <Header :title="address"></Header>
  <van-address-edit
    :area-list="areaList"
    show-delete
    show-set-default
    :area-columns-placeholder="['请选择', '请选择', '请选择']"
    :address-info="addressinfo"
    @save="onSave"
    @delete="onDelete"
    @change-detail="onChangeDetail"
  />
</template>

<script setup>
import Header from "@/components/Header.vue";
import { useRoute, useRouter } from "vue-router";
import { ref, onMounted, computed } from "vue";
import { useStore } from "vuex";
import { showToast } from "vant";
const route = useRoute();
const router = useRouter();
const store = useStore();
console.log(route.query);
const areaList = ref({
  province_list: {
    110000: "广东省",
    120000: "浙江省",
  },
  city_list: {
    110100: "广州市",
    110200: "深圳市",
    120100: "杭州市",
    120200: "宁波市",
  },
  county_list: {
    110101: "天河区",
    110102: "海珠区",
    120102: "上城区",
    130102: "下城区",
  },
});
let addressinfo = ref({});
const address = computed(() => {
  return route.query.type === "add" ? "新增地址" : "编辑地址";
});
// 点击编辑的信息回显
const initInfo = () => {
  store.state.userAddress.forEach((item) => {
    if (item.id === Number(route.query.name)) {
      addressinfo.value = item;
    }
  });
};
const onSave = (content) => {
  // 判断是编辑还是新增
  if (route.query.type === "add") {
    store.commit("ADDADDRESS", content);
  } else {
    // 编辑
    store.commit("EDITADDRESS", content);
  }
  showToast("保存成功");
  setTimeout(() => {
    router.back();
  }, 1000);
};
const onDelete = (content) => {
  store.commit("DELADDRESS", content);
  showToast("删除成功");
  setTimeout(() => {
    router.back();
  }, 1000);
};
const onChangeDetail = () => {};
onMounted(() => {
  initInfo();
});
</script>

<style lang="less" scoped>
/deep/.van-button--primary {
  background: #ffc400;
  border: 1px solid #ffc400;
}
/deep/.van-switch--on {
  background: #ffc400;
}
</style>

```



## 十一、订单页面

### views/order/index.vue

```vue
<template>
  <div class="order">
    <Header title="订单"></Header>
    <div class="content">
      <van-tabs color="#ffc400">
        <van-tab v-for="(item, index) in tabData" :key="index" :title="item">
          <div
            v-for="(i, index) in store.state.orderListEnd"
            :key="index"
            v-if="item === '全部' && store.state.orderListEnd.length"
          >
            <van-card
              :num="i.num"
              :price="i.price"
              :title="i.title"
              :thumb="i.pic"
            />
          </div>
          <div v-else>
            <Empty></Empty>
          </div>
        </van-tab>
      </van-tabs>
    </div>
    <Footer></Footer>
  </div>
</template>

<script setup>
import Header from "@/components/Header.vue";
import Empty from "@/components/Empty.vue";
import { ref } from "vue";
import { useStore } from "vuex";
let tabData = ref(["全部", "交易完成", "待付款", "待发货", "已发货"]);
const store = useStore();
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
```

## 十二、我的页面

### views/mine/index.vue

```vue
<template>
  <div class="mine">
    <Header title="我的"></Header>
    <div class="content">
      <div class="user-info">
        <div class="info">
          <img src="../../assets/header.png" />
          <div class="user-desc">
            <span>昵称：{{ data.name }}</span>
            <span class="name">个性签名：{{ data.describe }}</span>
          </div>
        </div>
      </div>
      <ul class="user-list">
        <li class="van-hairline--bottom" @click="go('./order')">
          <span>我的订单</span>
          <van-icon name="arrow" />
        </li>
        <li class="van-hairline--bottom" @click="go('./address')">
          <span>地址管理</span>
          <van-icon name="arrow" />
        </li>
        <li class="van-hairline--bottom" @click="go('./userinfoedit')">
          <span>账号管理</span>
          <van-icon name="arrow" />
        </li>
      </ul>
    </div>
    <Footer></Footer>
  </div>
</template>

<script setup>
import Header from "@/components/Header.vue";
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
const router = useRouter();
let data = ref({
  name: "李佳文",
  describe: "自信自强",
});
const initUserinfo = () => {
  if (localStorage.userinfo) {
    let userinfo = JSON.parse(localStorage.getItem("userinfo"));
    data.value = userinfo;
  }
};
const go = (url) => {
  router.push(url);
};
onMounted(() => {
  initUserinfo();
});
</script>

<style lang="less" scoped>
.mine {
  height: 100%;
  display: flex;
  flex-flow: column;
  .content {
    flex: 1;
    overflow-y: auto;
    .user-info {
      width: 94%;
      margin: 10px;
      height: 115px;
      background: linear-gradient(90deg, #ffc400, #c7c351);
      box-shadow: 0 2px 5px #ffc400;
      border-radius: 6px;
      .info {
        position: relative;
        display: flex;
        width: 100%;
        height: 100%;
        padding: 25px 20px;
        box-sizing: border-box;
        img {
          border-radius: 50%;
          margin-top: 4px;
        }
        .user-desc {
          display: flex;
          flex-direction: column;
          margin-left: 10px;
          line-height: 20px;
          font-size: 14px;
          color: #fff;
          justify-content: space-between;
          span {
            color: #fff;
            font-size: 14px;
            padding: 2px 0;
          }
        }
        .account-setting {
          position: absolute;
          top: 10px;
          right: 20px;
          font-size: 13px;
          color: #fff;
          .van-icon-setting-o {
            font-size: 16px;
            vertical-align: -3px;
            margin-right: 4px;
          }
        }
      }
    }
    .user-list {
      padding: 0 20px;
      margin-top: 20px;
      background-color: #fff;
      li {
        height: 40px;
        line-height: 40px;
        display: flex;
        justify-content: space-between;
        font-size: 14px;
        .van-icon-arrow {
          margin-top: 13px;
        }
      }
    }
  }
}
</style>

```

## 十三、用户编辑页面

### views/userinfoEdit/index.vue

```vue
<template>
  <Header title="用户管理"></Header>
  <van-field v-model="data.nickname" label="昵称" placeholder="请输昵称" />
  <van-field
    v-model="data.sign"
    label="个性签名"
    placeholder="请输入个性签名"
  />
  <van-field v-model="data.pass" label="密码" placeholder="请输入密码" />
  <div class="button">
    <van-button type="primary" round color="#ffc400" @click="onSave"
      >保存</van-button
    >
    <van-button type="primary" round color="#ffc400" @click="logout"
      >退出登录</van-button
    >
  </div>
</template>

<script setup>
import { ref } from "vue";
import { showToast } from "vant";
import { useRouter } from "vue-router";
const router = useRouter();
let data = ref({
  nickname: "",
  sign: "战胜可敬的自己",
  pass: "",
});

const onSave = () => {
  if (data.value.nickname && data.value.pass) {
    let userinfo = JSON.parse(localStorage.getItem("userinfo"));
    let newUserinfo = {
      name: data.value.nickname || userinfo.name,
      pass: data.value.pass || userinfo.pass,
      describe: data.value.sign,
    };
    localStorage.setItem("userinfo", JSON.stringify(newUserinfo));
    showToast("修改个人信息成功");
    router.push("/mine");
  } else {
    showToast("请输入要修改的昵称和密码");
  }
};

const logout = () => {
  localStorage.removeItem("token");
  showToast("退出登录成功");
  router.push("/login");
};
</script>

<style lang="less" scoped>
.button {
  display: flex;
  flex-direction: column;
  padding: 15px 30px;
  .van-button {
    margin-bottom: 15px;
  }
}
</style>

```

## 十四、注册页面

### views/register/index.vue

```vue
<template>
  <div>
    <Header title="注册"></Header>
    <div class="image">
      <div>买团</div>
    </div>
    <van-form @submit="onSubmit">
      <van-cell-group inset>
        <van-field
          v-model="userinfo.username"
          name="name"
          label="用户名"
          placeholder="用户名"
          :rules="[{ required: true, message: '请填写用户名' }]"
        />
        <van-field
          v-model="userinfo.password"
          type="password"
          name="pass"
          label="密码"
          placeholder="密码"
          :rules="[{ required: true, message: '请填写密码' }]"
        />
      </van-cell-group>
      <div style="margin: 16px">
        <van-button round block type="primary" native-type="submit">
          注册
        </van-button>
        <van-button round block type="primary" @click="onLogin">
          去登录
        </van-button>
      </div>
    </van-form>
  </div>
</template>

<script setup>
import Header from "@/components/Header.vue";
import { useRouter } from "vue-router";
import { ref, toRefs } from "vue";
import { showToast } from "vant";
const router = useRouter();

const onLogin = () => {
  router.push("/login");
};
const onSubmit = (value) => {
  // 判断一下注册的用户名是否之前注册过

  if (localStorage.userinfo) {
    let userinfo = JSON.parse(localStorage.getItem("userinfo"));
    if (userinfo["name"] === value["name"]) {
      showToast("用户名已存在");
      return;
    }
  } else {
    register(value);
  }
};
const register = (value) => {
  localStorage.setItem("userinfo", JSON.stringify(value));
  showToast("注册成功");
  router.push("/login");
};
let userinfo = ref({ username: "", password: "" });
</script>

<style lang="less" scoped>
.image {
  padding: 20px 0;
  div {
    margin: auto;
    background: #ffc400;
    width: 188px;
    height: 188px;
    border-radius: 30px;
    font-size: 80px;
    text-align: center;
    line-height: 188px;
  }
}
.van-button--primary {
  background: #ffc400;
  border: 1px solid #ffc400;
  margin-bottom: 15px;
}
</style>

```

## 十五、登录页面

### views/login/index.vue

```vue
<template>
  <div>
    <Header title="登录"></Header>
    <div class="image">
      <div>买团</div>
    </div>
    <van-form @submit="onSubmit">
      <van-cell-group inset>
        <van-field
          v-model="userinfo.username"
          name="name"
          label="用户名"
          placeholder="用户名"
          :rules="[{ required: true, message: '请填写用户名' }]"
        />
        <van-field
          v-model="userinfo.password"
          type="password"
          name="pass"
          label="密码"
          placeholder="密码"
          :rules="[{ required: true, message: '请填写密码' }]"
        />
      </van-cell-group>
      <div style="margin: 16px">
        <van-button round block type="primary" native-type="submit">
          登录
        </van-button>
        <van-button round block type="primary" @click="onRegister">
          去注册
        </van-button>
      </div>
    </van-form>
  </div>
</template>

<script setup>
import Header from "@/components/Header.vue";
import { useRouter } from "vue-router";
import { ref, toRefs } from "vue";
import { showToast } from "vant";
const router = useRouter();
const onSubmit = (value) => {
  if (!localStorage.userinfo) {
    showToast("用户未注册");
    return;
  } else {
    let userinfo = JSON.parse(localStorage.getItem("userinfo"));
    if (value["name"] === userinfo["name"]) {
      if (value["pass"] === userinfo["pass"]) {
        showToast("登录成功");
        localStorage.setItem("token", "token");
        router.push("/home");
      } else {
        showToast("密码错误");
      }
    } else {
      showToast("账号不存在");
    }
  }
};
const onRegister = () => {
  router.push("/register");
};
let userinfo = ref({ username: "", password: "" });
</script>

<style lang="less" scoped>
.image {
  padding: 20px 0;
  div {
    margin: auto;
    background: #ffc400;
    width: 188px;
    height: 188px;
    border-radius: 30px;
    font-size: 80px;
    text-align: center;
    line-height: 188px;
  }
}
.van-button--primary {
  background: #ffc400;
  border: 1px solid #ffc400;
  margin-bottom: 15px;
}
</style>
```

## axios

```
yarn add axios
```

```js
import axios from "axios";
const http = axios.create({
  baseURL: "/api",
  timeout: 20000,
});

// 添加请求拦截器
http.interceptors.request.use(
  function (config) {
    // 在发送请求之前做些什么
    return config;
  },
  function (error) {
    // 对请求错误做些什么
    return Promise.reject(error);
  }
);

// 添加响应拦截器
http.interceptors.response.use(
  function (response) {
    // 2xx 范围内的状态码都会触发该函数。
    // 对响应数据做点什么
    let { code, data } = response.data;
    if (code === 200) {
      return data;
    } else {
      // 提示错误信息
    }
  },
  function (error) {
    // 超出 2xx 范围的状态码都会触发该函数。
    // 对响应错误做点什么
    return Promise.reject(error);
  }
);

export default http;
```

## mockjs

```
yarn add mockjs
```

```js
import Mock from "mockjs";
import homeApi from "./mockData/homeApi";
import storeApi from "./mockData/storeApi";
Mock.mock("/api/home/getHome", homeApi.getHomeData());
Mock.mock("/api/store/getStore", storeApi.getStoreData());
```

### mock数据

#### 首页数据

```js
export default {
  getHomeData: () => {
    return {
      code: 200,
      data: {
        big_sort: [
          {
            name: "美食",
            icon: "icon-meishi",
          },
          {
            name: "甜点饮品",
            icon: "icon-tiandianmianbaodangaoshuiguotiandian",
          },
          {
            name: "超市便利",
            icon: "icon-chaoshigouwu",
          },
          {
            name: "生鲜果蔬",
            icon: "icon-shengxian-putao",
          },
          {
            name: "买药",
            icon: "icon-shipinyaopin",
          },
        ],
        small_sort: [
          {
            name: "午餐",
            icon: "icon-yingyangwucanjihua",
          },
          {
            name: "买酒",
            icon: "icon-app_scenes_cocktail_",
          },
          {
            name: "新鲜水果",
            icon: "icon-xinxianguoshu_xinxianshuiguopingguo",
          },
          {
            name: "汉堡披萨",
            icon: "icon-hanbaopisa",
          },
          {
            name: "休闲鞋",
            icon: "icon-icon_cloths-",
          },
          {
            name: "夜宵",
            icon: "icon-yexiao",
          },
          {
            name: "吐司",
            icon: "icon-tusi",
          },
          {
            name: "跑腿",
            icon: "icon-paotuiAPP",
          },
          {
            name: "美人佳丽",
            icon: "icon-face",
          },
          {
            name: "全部分类",
            icon: "icon-classquanbufenlei",
          },
        ],
        centent_nav_list: [
          {
            tab: "天天神券",
            data: [
              {
                pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
                title: "酸菜鱼",
                sales: "2888",
                price: "20",
                label: ["门店上新", "很下饭"],
              },
              {
                pic: "https://gimg2.baidu.com/image_search/src=http%3A%2F%2Fwww.cfcy168.com%2FUploadFiles%2F2020%2F2%2F15904074889874037.jpg&refer=http%3A%2F%2Fwww.cfcy168.com&app=2002&size=f9999,10000&q=a80&n=0&g=0n&fmt=jpeg?sec=1645421933&t=66b58fbba9dce6f6b397e38820de24dc",
                title: "隆江猪脚饭",
                sales: "2888",
                price: "20",
                label: ["门店上新", "很下饭"],
              },
              {
                pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
                title: "酸菜鱼",
                sales: "2888",
                price: "20",
                label: ["门店上新", "很下饭"],
              },
              {
                pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
                title: "酸菜鱼",
                sales: "2888",
                price: "20",
                label: ["门店上新", "很下饭"],
              },
            ],
          },
          {
            tab: "减配送费",
            data: [
              {
                pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
                title: "酸菜鱼",
                sales: "2888",
                price: "20",
                label: ["门店上新", "很下饭"],
              },
            ],
          },
          {
            tab: "点评高分",
            data: [
              {
                pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
                title: "酸菜鱼",
                sales: "2888",
                price: "20",
                label: ["门店上新", "很下饭"],
              },
              {
                pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
                title: "酸菜鱼",
                sales: "2888",
                price: "20",
                label: ["门店上新", "很下饭"],
              },
            ],
          },
          {
            tab: "会员满减",
            data: [
              {
                pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
                title: "酸菜鱼",
                sales: "2888",
                price: "20",
                label: ["门店上新", "很下饭"],
              },
              {
                pic: "https://img1.baidu.com/it/u=1599947592,1695977044&fm=253&fmt=auto&app=138&f=JPEG?w=640&h=440",
                title: "酸菜鱼",
                sales: "2888",
                price: "20",
                label: ["门店上新", "很下饭"],
              },
            ],
          },
        ],
      },
    };
  },
};

```

#### 店铺数据

```js
export default {
  getStoreData: () => {
    return {
      code: 200,
      data: [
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
    };
  },
};

```

