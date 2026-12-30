import axios from "axios";
import { showToast } from "vant";

const http = axios.create({
  baseURL: process.env.VUE_APP_API_BASE,
  timeout: 20000,
});

// 请求拦截器：自动带上 token
http.interceptors.request.use(
  function (config) {
    const token = localStorage.getItem("token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  function (error) {
    return Promise.reject(error);
  }
);

// 响应拦截器：约定后端返回 { code, msg, data }
http.interceptors.response.use(
  function (response) {
    const { code, msg, data } = response.data;
    if (code === 200) {
      return data;
    }
    if (code === 401) {
      // 登录失效：清掉本地信息并跳转登录页
      localStorage.removeItem("token");
      localStorage.removeItem("userinfo");
      showToast("请先登录");
      location.hash = "#/login";
      return Promise.reject(new Error(msg || "请先登录"));
    }
    showToast(msg || "请求失败");
    return Promise.reject(new Error(msg || "请求失败"));
  },
  function (error) {
    showToast("网络异常，请稍后重试");
    return Promise.reject(error);
  }
);

export default http;
