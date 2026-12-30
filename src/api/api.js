import http from "./request";

// 首页
export const getHomeData = () => http.get("/home/getHome");

// 店铺
export const getStoreData = (id) =>
  http.get("/store/getStore", { params: { id } });

// 店铺评价：列表公开，发表需登录
export const getStoreReviews = (store_id) =>
  http.get("/store/reviews", { params: { store_id } });
export const addStoreReview = (data) => http.post("/store/review", data);

// 分类（首页分类图标点进来的店铺列表）
export const getCategoryStores = (name) =>
  http.get("/category/stores", { params: { name } });

// 搜索（店铺 + 菜品）
export const search = (q) => http.get("/search", { params: { q } });

// 用户
export const register = (data) => http.post("/user/register", data);
export const login = (data) => http.post("/user/login", data);
export const getUserInfo = () => http.get("/user/userinfo");
export const updateUser = (data) => http.post("/user/update", data);

// 购物车
export const getCartList = () => http.get("/cart/list");
export const addCart = (data) => http.post("/cart/add", data);
export const updateCart = (data) => http.post("/cart/update", data);
export const deleteCart = (data) => http.post("/cart/delete", data);

// 地址
export const getAddressList = () => http.get("/address/list");
export const addAddress = (data) => http.post("/address/add", data);
export const editAddress = (data) => http.post("/address/edit", data);
export const deleteAddress = (data) => http.post("/address/delete", data);

// 订单
export const createOrder = (data) => http.post("/order/create", data);
export const getOrderList = () => http.get("/order/list");

// AI 助手（Function Calling 多轮往返较慢，单独放宽超时到 60 秒）
export const aiChat = (message, store_id = null) =>
  http.post("/ai/chat", { message, store_id }, { timeout: 60000 });

export async function aiChatStream(message, storeId, onEvent) {
  const base = process.env.VUE_APP_API_BASE || "/api";
  const resp = await fetch(base + "/ai/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${localStorage.getItem("token")}`,
    },
    body: JSON.stringify({ message, store_id: storeId }),
  });

  // 未登录时后端 BizError 返回的是 200 + 普通 JSON，不是流，这里要拦住
  if (
    !resp.ok ||
    !(resp.headers.get("content-type") || "").includes("text/event-stream")
  ) {
    const j = await resp.json().catch(() => ({}));
    throw new Error(j.msg || "请求失败");
  }

  const reader = resp.body.getReader();
  const decoder = new TextDecoder("utf-8");
  let buffer = "";                       // 保存没拼完整的半个事件

  while (true) {
    const { value, done } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });
    const parts = buffer.split("\n\n");
    buffer = parts.pop();                // 最后一段可能是半包，留到下一轮拼
    for (const part of parts) {
      const line = part.split("\n").find((l) => l.startsWith("data: "));
      if (line) onEvent(JSON.parse(line.slice(6)));
    }
  }
}
