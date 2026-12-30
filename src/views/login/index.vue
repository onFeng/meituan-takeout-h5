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
import { useRoute, useRouter } from "vue-router";
import { showToast } from "vant";
import { login, addCart } from "@/api/api";
import { mergeGuestCart } from "@/utils/guestCart";
import { ref } from "vue";
const router = useRouter();
const route = useRoute();
const onSubmit = async (value) => {
  const res = await login({ name: value.name, password: value.pass });
  const { token, ...userinfo } = res;
  localStorage.setItem("token", token);
  localStorage.setItem("userinfo", JSON.stringify(userinfo));
  // 把游客期间加入购物车的菜合并到后端账号
  await mergeGuestCart(addCart);
  showToast("登录成功");
  // 从结算页跳来的，登录后回到原页面
  router.replace(route.query.redirect ? String(route.query.redirect) : "/home");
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
