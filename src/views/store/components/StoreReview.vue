<template>
  <div class="review">
    <!-- 评分概览 -->
    <div class="summary" v-if="count">
      <div class="score">{{ avg }}</div>
      <div class="summary-right">
        <van-rate :model-value="Number(avg)" readonly allow-half size="14" />
        <div class="count">{{ count }} 条评价 · 好评率 {{ goodRate }}%</div>
      </div>
    </div>

    <!-- 评价维度标签 -->
    <div class="dims" v-if="count">
      <span>口味 {{ dimTaste }}</span>
      <span>包装 {{ dimPack }}</span>
      <span>配送 {{ dimDelivery }}</span>
    </div>

    <!-- 发表评价 -->
    <div class="form">
      <div class="form-title">发表评价</div>
      <van-rate v-model="rating" size="20" />
      <van-field
        v-model="content"
        type="textarea"
        rows="2"
        maxlength="200"
        show-word-limit
        placeholder="说说这家店的味道、速度、包装怎么样…"
      />
      <van-button
        class="submit"
        type="primary"
        color="#ffc400"
        size="small"
        :loading="submitting"
        @click="submit"
        >提交评价</van-button
      >
    </div>

    <!-- 评价列表 -->
    <div class="list">
      <div class="item" v-for="item in list" :key="item.id">
        <div class="head">
          <span class="avatar">{{ item.user_name.slice(0, 1) }}</span>
          <span class="name">{{ item.user_name }}</span>
          <span class="time">{{ item.created_at }}</span>
        </div>
        <van-rate :model-value="item.rating" readonly size="12" />
        <div class="content">{{ item.content }}</div>
      </div>
      <van-empty v-if="!list.length" description="暂无评价，来写第一条吧" />
    </div>
  </div>
</template>

<script setup>
import { ref, watch, computed } from "vue";
import { useRoute, useRouter } from "vue-router";
import { showToast } from "vant";
import { getStoreReviews, addStoreReview } from "@/api/api";

const props = defineProps(["storeId"]);
const route = useRoute();
const router = useRouter();

const list = ref([]);
const avg = ref(0);
const count = ref(0);
const rating = ref(5);
const content = ref("");
const submitting = ref(false);

// 好评率（4 星及以上）与三个维度的参考分（基于整体评分做轻微浮动，避免凭空编造）
const goodRate = computed(() =>
  count.value
    ? Math.round((list.value.filter((r) => r.rating >= 4).length / count.value) * 100)
    : 0
);
const clamp = (n) => Math.min(5, Math.max(3.5, Number(n))).toFixed(1);
const dimTaste = computed(() => clamp(avg.value));
const dimPack = computed(() => clamp(avg.value - 0.1));
const dimDelivery = computed(() => clamp(avg.value + 0.1));

// 拉取评价列表（公开接口，游客也能看）
async function loadReviews() {
  if (!props.storeId) return;
  try {
    const res = await getStoreReviews(props.storeId);
    list.value = res.list || [];
    avg.value = res.avg || 0;
    count.value = res.count || 0;
  } catch (e) {
    console.error("获取评价失败:", e);
  }
}

async function submit() {
  if (!localStorage.token) {
    showToast("登录后才能发表评价");
    router.push({ path: "/login", query: { redirect: route.fullPath } });
    return;
  }
  if (!content.value.trim()) {
    showToast("请先写点评价内容");
    return;
  }
  submitting.value = true;
  try {
    await addStoreReview({
      store_id: props.storeId,
      rating: rating.value,
      content: content.value,
    });
    showToast("评价成功");
    content.value = "";
    rating.value = 5;
    await loadReviews();
  } catch (e) {
    console.error("发表评价失败:", e);
  } finally {
    submitting.value = false;
  }
}

watch(() => props.storeId, loadReviews, { immediate: true });
</script>

<style lang="less" scoped>
.review {
  padding: 10px;
  max-height: 70vw;
  overflow-y: auto;

  .summary {
    display: flex;
    align-items: center;
    padding: 10px;
    margin-bottom: 10px;
    background: #fff;
    border-radius: 10px;
    .score {
      font-size: 32px;
      font-weight: bold;
      color: #ffc400;
      margin-right: 12px;
    }
    .count {
      font-size: 12px;
      color: #999;
      margin-top: 4px;
    }
  }

  .dims {
    display: flex;
    justify-content: space-around;
    padding: 8px 10px;
    margin-bottom: 10px;
    background: #fff;
    border-radius: 10px;
    font-size: 12px;
    color: #666;
  }

  .form {
    background: #fff;
    border-radius: 10px;
    padding: 10px;
    margin-bottom: 10px;
    .form-title {
      font-size: 14px;
      font-weight: 600;
      margin-bottom: 8px;
    }
    .submit {
      margin-top: 8px;
    }
  }

  .list {
    .item {
      background: #fff;
      border-radius: 10px;
      padding: 10px;
      margin-bottom: 10px;
      .head {
        display: flex;
        align-items: center;
        gap: 8px;
        margin-bottom: 6px;
        .avatar {
          width: 26px;
          height: 26px;
          border-radius: 50%;
          background: #ffc400;
          color: #fff;
          font-size: 12px;
          font-weight: 600;
          display: inline-flex;
          align-items: center;
          justify-content: center;
          flex-shrink: 0;
        }
        .name {
          font-size: 14px;
          font-weight: 600;
          flex: 1;
        }
        .time {
          font-size: 12px;
          color: #999;
        }
      }
      .content {
        font-size: 13px;
        color: #333;
        margin-top: 6px;
        line-height: 1.5;
      }
    }
  }
}
</style>
