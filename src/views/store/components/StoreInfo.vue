<template>
  <div class="info" v-if="merchant">
    <!-- 店铺公告 / 特色 -->
    <div class="card notice">
      <div class="card-title">
        <van-icon name="volume-o" color="#ffc400" />
        <span>商家公告</span>
      </div>
      <div class="notice-text">{{ merchant.notice }}</div>
    </div>

    <!-- 优惠活动 -->
    <div class="card" v-if="merchant.labels && merchant.labels.length">
      <div class="card-title">
        <van-icon name="coupon-o" color="#ffc400" />
        <span>优惠活动</span>
      </div>
      <div class="tags">
        <span class="tag" v-for="(lab, i) in merchant.labels" :key="i">{{ lab }}</span>
      </div>
    </div>

    <!-- 配送与服务信息 -->
    <div class="card">
      <div class="card-title">
        <van-icon name="logistics" color="#ffc400" />
        <span>配送与服务</span>
      </div>
      <div class="row">
        <span class="label">营业时间</span>
        <span class="value">{{ merchant.hours }}</span>
      </div>
      <div class="row">
        <span class="label">配送时效</span>
        <span class="value">{{ merchant.delivery }}</span>
      </div>
      <div class="row">
        <span class="label">起送价格</span>
        <span class="value">¥{{ merchant.min_price }} 起送</span>
      </div>
      <div class="row">
        <span class="label">月售</span>
        <span class="value">{{ merchant.sales }} 单</span>
      </div>
      <div class="row">
        <span class="label">商家地址</span>
        <span class="value">{{ merchant.address }}</span>
      </div>
    </div>

    <!-- 服务保障 -->
    <div class="card" v-if="merchant.guarantees && merchant.guarantees.length">
      <div class="card-title">
        <van-icon name="shield-o" color="#ffc400" />
        <span>服务保障</span>
      </div>
      <div class="guarantees">
        <span class="guarantee" v-for="(g, i) in merchant.guarantees" :key="i">
          <van-icon name="checked" color="#07c160" />{{ g }}
        </span>
      </div>
    </div>
  </div>
</template>

<script setup>
defineProps(["merchant"]);
</script>

<style lang="less" scoped>
.info {
  padding: 10px;
  .card {
    background: #fff;
    border-radius: 10px;
    padding: 12px;
    margin-bottom: 10px;
    .card-title {
      display: flex;
      align-items: center;
      gap: 6px;
      font-size: 14px;
      font-weight: 600;
      margin-bottom: 10px;
    }
  }
  .notice-text {
    font-size: 13px;
    color: #555;
    line-height: 1.6;
  }
  .tags {
    display: flex;
    flex-wrap: wrap;
    gap: 6px;
    .tag {
      font-size: 12px;
      color: #d48806;
      background: #fff7e6;
      border: 1px solid #ffe7ba;
      border-radius: 4px;
      padding: 3px 8px;
    }
  }
  .row {
    display: flex;
    font-size: 13px;
    padding: 5px 0;
    .label {
      color: #999;
      width: 72px;
      flex-shrink: 0;
    }
    .value {
      color: #333;
      flex: 1;
    }
  }
  .guarantees {
    display: flex;
    flex-wrap: wrap;
    gap: 8px 14px;
    .guarantee {
      display: flex;
      align-items: center;
      gap: 3px;
      font-size: 12px;
      color: #555;
    }
  }
}
</style>
