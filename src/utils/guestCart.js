// 未登录（游客）购物车：存在 localStorage，登录后再合并到后端
const KEY = "guestCart";

export function getGuestCart() {
  try {
    const list = JSON.parse(localStorage.getItem(KEY) || "[]");
    return Array.isArray(list) ? list : [];
  } catch (e) {
    return [];
  }
}

export function saveGuestCart(list) {
  localStorage.setItem(KEY, JSON.stringify(list));
}

// 加入购物车：同一道菜合并数量，id 用负数避免和后端自增 id 冲突
export function addGuestCart(food, num) {
  const list = getGuestCart();
  const exist = list.find((item) => item.food_id === food.id);
  if (exist) {
    exist.num += num;
  } else {
    list.push({
      id: -(Date.now() + list.length),
      food_id: food.id,
      title: food.title,
      pic: food.pic,
      price: food.price,
      num,
      add: true,
    });
  }
  saveGuestCart(list);
  return list;
}

export function clearGuestCart() {
  localStorage.removeItem(KEY);
}

// 登录成功后：把游客购物车逐条写进后端，再清空本地
export async function mergeGuestCart(addCart) {
  const list = getGuestCart();
  if (!list.length) return;
  for (const item of list) {
    try {
      await addCart({ food_id: item.food_id, num: item.num });
    } catch (e) {
      // 单条失败不影响其他菜品合并
    }
  }
  clearGuestCart();
}
