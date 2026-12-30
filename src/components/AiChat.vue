<template>
  <!-- 右下角悬浮按钮 -->
  <div class="ai-fab" @click="show = true">
    <van-icon name="chat-o" size="24" color="#fff" />
  </div>

  <!-- 聊天面板：从底部弹出 -->
  <van-popup v-model:show="show" position="bottom" :style="{ height: '70%' }" round>
    <div class="chat-panel">
      <div class="chat-header">
        <span>AI 点餐助手</span>
        <van-icon name="cross" @click="show = false" />
      </div>

      <!-- 消息列表 -->
      <div class="chat-body" ref="msgList">
        <template v-for="(msg, i) in messages" :key="i">
          <!-- 店铺卡片消息 -->
          <div v-if="msg.role === 'stores'" class="store-cards">
            <div
              v-for="store in msg.stores"
              :key="store.id"
              class="store-card"
              @click="toStore(store.id)"
            >
              <img :src="store.pic" alt="" />
              <div class="info">
                <div class="name">{{ store.title }}</div>
                <div class="sales">{{ store.sales }}</div>
                <div class="price">{{ store.price }}</div>
                <div class="labels">
                  <span v-for="(lab, li) in store.label" :key="li">{{ lab }}</span>
                </div>
              </div>
            </div>
          </div>
          <!-- 新品菜品卡片消息 -->
          <div v-else-if="msg.role === 'foods'" class="food-cards">
            <div
              v-for="food in msg.foods"
              :key="food.id"
              class="food-card"
              @click="toStore(food.store_id)"
            >
              <img :src="food.pic" alt="" />
              <div class="info">
                <div class="name">{{ food.title }}</div>
                <div class="store">{{ food.store_name }}</div>
                <div class="price">¥{{ food.price }}</div>
              </div>
              <span class="badge">新品</span>
            </div>
          </div>
          <!-- 普通文字 / 工具播报消息 -->
          <div v-else :class="['msg', msg.role]">
            {{ msg.text }}
          </div>
        </template>
        <div v-if="sending" class="msg ai">思考中…</div>
      </div>

      <!-- 引导提问快捷入口 -->
      <div class="quick-ask">
        <span
          v-for="q in quickAsks"
          :key="q"
          class="chip"
          @click="send(q)"
        >{{ q }}</span>
      </div>

      <!-- 底部输入区 -->
      <div class="chat-footer">
        <input
          v-model="input"
          @keyup.enter="send"
        />
        <van-button type="primary" size="small" :disabled="sending" @click="send">
          发送
        </van-button>
      </div>
    </div>
  </van-popup>
</template>

<script setup>
import { ref, nextTick } from "vue";
import { useRoute, useRouter } from "vue-router";
import { showToast } from "vant";
import { aiChatStream } from "@/api/api";

const route = useRoute();
const router = useRouter();
const show = ref(false);
const input = ref("");
const sending = ref(false);
const msgList = ref(null);
const messages = ref([
  { role: "ai", text: "你好！我是点餐助手，想吃点什么？" },
]);
// 引导提问：点击直接当作用户消息发送
const quickAsks = [
  "推荐一家店",
  "最近有什么打折？",
  "哪些是新品？",
];

async function send(preset) {
  // 点快捷入口时传的是字符串；点发送/回车时传的是事件对象，取输入框内容
  const text = (typeof preset === "string" ? preset : input.value).trim();
  if (!text || sending.value) return;

  // AI 接口需要登录态，未登录直接引导去登录，避免发出去只收到 401
  if (!localStorage.getItem("token")) {
    showToast("登录后才能使用 AI 助手");
    show.value = false;
    router.push({ path: "/login", query: { redirect: route.fullPath } });
    return;
  }

  messages.value.push({ role: "user", text });
  input.value = "";
  sending.value = true;
  scrollToBottom();

  let aiMsg = null;                          // 指向当前这条 AI 回答气泡
  let toolMsg = null;                        // 指向当前这条「正在查询…」播报气泡
  const removeToolMsg = () => {
    if (toolMsg) {
      const idx = messages.value.indexOf(toolMsg);
      if (idx !== -1) messages.value.splice(idx, 1);
      toolMsg = null;
    }
  };
  try {
    const storeId = route.query.id ? Number(route.query.id) : null;
    await aiChatStream(text, storeId, (ev) => {
      if (ev.type === "tool") {
        // 只保留最新一条播报，替换掉上一条，避免堆很多条「正在…」
        removeToolMsg();
        messages.value.push({ role: "tool", text: ev.label });
        toolMsg = messages.value[messages.value.length - 1];  // 取回响应式代理
        scrollToBottom();
      } else if (ev.type === "delta") {
        removeToolMsg();                     // 开始出正文了，播报就该消失
        // 第一个字到来时才创建 AI 气泡，避免出现空气泡闪一下
        if (!aiMsg) {
          messages.value.push({ role: "ai", text: "" });
          aiMsg = messages.value[messages.value.length - 1];  // ★ 见下方说明
        }
        aiMsg.text += ev.text;               // 逐字追加
        scrollToBottom();
      } else if (ev.type === "stores") {
        removeToolMsg();                     // 卡片出来了，播报消失
        messages.value.push({ role: "stores", stores: ev.stores || [] });
        scrollToBottom();
      } else if (ev.type === "foods") {
        removeToolMsg();                     // 菜品卡片出来了，播报消失
        messages.value.push({ role: "foods", foods: ev.foods || [] });
        scrollToBottom();
      } else if (ev.type === "error") {
        removeToolMsg();
        if (!aiMsg) {
          messages.value.push({ role: "ai", text: "" });
          aiMsg = messages.value[messages.value.length - 1];
        }
        aiMsg.text = ev.msg || "AI开小差了，请重试";
        scrollToBottom();
      }
      // done：不用处理
    });
  } catch (e) {
    // 网络层异常（断网、401 等）才走这里
    messages.value.push({ role: "ai", text: "抱歉，我暂时开小差了，稍后再试～" });
  } finally {
    removeToolMsg();                         // 兜底：没出正文也清掉播报
    sending.value = false;
    scrollToBottom();
  }
}

// 点击店铺卡片进店
function toStore(storeId) {
  show.value = false;
  router.push("/store?id=" + storeId);
}

// 新消息出现时滚到底部
function scrollToBottom() {
  nextTick(() => {
    if (msgList.value) msgList.value.scrollTop = msgList.value.scrollHeight;
  });
}
</script>

<style lang="less" scoped>
.ai-fab {
  position: fixed;
  right: 16px;
  bottom: 70px;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: #ffc400;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
  z-index: 99;
}
.chat-panel {
  display: flex;
  flex-direction: column;
  height: 100%;
  width: 100%;
  box-sizing: border-box;
  overflow-x: hidden;
  font-size: 13px;
  .chat-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 12px 12px;
    font-size: 14px;
    font-weight: 600;
    border-bottom: 1px solid #f0f0f0;
  }
  .chat-body {
    flex: 1;
    overflow-y: auto;
    overflow-x: hidden;
    padding: 8px 6px;
    background: #f7f7f7;
    .msg {
      max-width: 80%;
      padding: 8px 12px;
      border-radius: 10px;
      margin-bottom: 10px;
      font-size: 13px;
      line-height: 1.5;
      word-break: break-word;
      &.user {
        margin-left: auto;
        background: #ffc400;
      }
      &.ai {
        margin-right: auto;
        background: #fff;
      }
      &.tool {
        margin: 0 auto 8px;          // 居中
        background: #e8e8e8;
        color: #888;
        font-size: 12px;
        padding: 4px 10px;
        border-radius: 12px;
      }

    }
    .store-cards,
    .food-cards {
      display: flex;
      flex-direction: column;
      gap: 8px;
      margin-bottom: 10px;
      .store-card,
      .food-card {
        display: flex;
        align-items: center;
        background: #fff;
        border-radius: 10px;
        padding: 10px;
        cursor: pointer;
        img {
          width: 80px;
          height: 80px;
          border-radius: 8px;
          margin-right: 12px;
          flex-shrink: 0;
        }
        .info {
          flex: 1;
          min-width: 0;
          .name {
            font-size: 15px;
            font-weight: 600;
            margin-bottom: 6px;
          }
          .sales,
          .price,
          .store {
            font-size: 12px;
            color: #666;
            margin-bottom: 4px;
          }
          .labels {
            display: flex;
            flex-wrap: wrap;
            gap: 4px;
            span {
              font-size: 11px;
              background: #ffc400;
              border-radius: 3px;
              padding: 1px 4px;
            }
          }
        }
      }
      .food-card {
        img {
          width: 64px;
          height: 64px;
        }
        .price {
          color: #ff4d4f;
          font-weight: 600;
        }
        .badge {
          align-self: flex-start;
          flex-shrink: 0;
          font-size: 11px;
          color: #ff4d4f;
          background: #fff1f0;
          border-radius: 3px;
          padding: 2px 5px;
        }
      }
    }
  }
  .quick-ask {
    display: flex;
    gap: 8px;
    padding: 10px 12px 4px;
    background: #f7f7f7;
    .chip {
      flex: 1;
      text-align: center;
      font-size: 13px;
      font-weight: 400;
      color: #666;
      background: #fff;
      border-radius: 20px;
      padding: 10px 4px;
      white-space: nowrap;
      cursor: pointer;
      box-shadow: 0 1px 6px rgba(0, 0, 0, 0.04);
    }
  }
  .chat-footer {
    display: flex;
    gap: 8px;
    padding: 8px 6px;
    border-top: 1px solid #f0f0f0;
    input {
      flex: 1;
      min-width: 0;
      height: 36px;
      border: 1px solid #ddd;
      border-radius: 18px;
      padding: 0 12px;
      box-sizing: border-box;
      font-size: 13px;

      &::placeholder {
        font-size: 13px;
        color: #999;
      }
    }
    :deep(.van-button) {
      flex-shrink: 0;
      font-size: 13px;
    }
  }
}
</style>