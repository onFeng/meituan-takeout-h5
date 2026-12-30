from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from common import ok, err
from database import get_db
from deps import get_current_user
import models
from schemas import ReviewIn

router = APIRouter(prefix="/store", tags=["店铺"])

# "评价"/"商家" 两个 tab 的名称固定在结构里，内容由独立数据填充
OTHER_TABS = [
    {"name": "评价", "data": {"content": "评价"}},
    {"name": "商家", "data": {"content": "商家"}},
]


def build_merchant(store):
    """根据店铺真实字段组装「商家」tab 展示信息（营业时间/配送/保障由优惠标签推导）"""
    labels = [x for x in (store.label or "").split(",") if x]
    label_text = ",".join(labels)

    if "24小时" in label_text:
        hours = "24小时营业"
    elif "凌晨" in label_text:
        hours = "10:00 - 次日 03:00"
    else:
        hours = "09:00 - 22:00"

    if "30分钟" in label_text:
        delivery = "约 30 分钟送达 · 超时赔付"
    elif "极速" in label_text:
        delivery = "极速送达 · 约 30 分钟"
    elif "当日达" in label_text:
        delivery = "当日达 · 生鲜冷链配送"
    elif "现切现送" in label_text:
        delivery = "现切现做 · 约 30 分钟送达"
    else:
        delivery = "约 35 分钟送达"

    guarantees = ["食品安全保障", "准时送达"]
    for kw, text in [
        ("正品保障", "正品保障"),
        ("保真", "正品保真"),
        ("假一赔十", "假一赔十"),
        ("无理由退换", "7天无理由退换"),
        ("超时赔付", "超时赔付"),
    ]:
        if kw in label_text:
            guarantees.append(text)

    return {
        "name": store.name,
        "image": store.image,
        "category": store.category,
        "sales": store.sales,
        "min_price": store.min_price,
        "labels": labels,
        "feature": store.feature or "",
        "notice": store.feature or "欢迎光临，感谢您的支持！",
        "hours": hours,
        "delivery": delivery,
        "address": "平台认证商家 · 支持配送至您所在区域",
        "guarantees": guarantees,
    }

@router.get("/getStore")
def get_store(id: int, db: Session = Depends(get_db)):
    # 1. 校验店铺存在（id 是查询参数 ?id=，FastAPI 按函数参数名自动接收）
    store = db.query(models.Store).filter(models.Store.id == id).first()
    if not store:
        return err(400, "店铺不存在")

    # 2. 查该店的所有分类（按 sort_order 排序）
    categories = (
        db.query(models.FoodCategory)
        .filter(models.FoodCategory.store_id == id)
        .order_by(models.FoodCategory.sort_order)
        .all()
    )

    # 3. 逐个分类查它名下的菜，组装 items
    items = []
    for cat in categories:
        foods = (
            db.query(models.Food)
            .filter(models.Food.category_id == cat.id)
            .all()
        )
        items.append({
            "text": cat.text,
            "children": [
                {
                    "id": f.id,
                    "pic": f.pic,
                    "title": f.title,
                    "price": f.price,   # 注意：这里 mock 用数字，和首页不同
                    "num": 0,           # 前端交互状态，固定 0
                    "add": True,        # 前端交互状态，固定 True
                }
                for f in foods
            ],
        })

    # 4. 拼成前端要的 tab 数组：点菜 + 评价 + 商家
        # 4. 拼成前端要的结构：店信息 + tab 数组
    return ok({
        "name": store.name,     # 店名
        "image": store.image,   # 店面图（banner 和小圆图共用）
        "merchant": build_merchant(store),  # 「商家」tab 信息
        "storeData": [
            {"name": "点菜", "data": {"content": "点菜", "items": items}},
            *OTHER_TABS,
        ],
    })


# ============ 评价（列表公开，发表需登录） ============

@router.get("/reviews")
def store_reviews(store_id: int, db: Session = Depends(get_db)):
    store = db.query(models.Store).filter(models.Store.id == store_id).first()
    if not store:
        return err(400, "店铺不存在")

    rows = (
        db.query(models.Review)
        .filter(models.Review.store_id == store_id)
        .order_by(models.Review.id.desc())
        .all()
    )
    avg = round(sum(r.rating for r in rows) / len(rows), 1) if rows else 0

    return ok({
        "avg": avg,
        "count": len(rows),
        "list": [
            {
                "id": r.id,
                "user_name": r.user_name,
                "rating": r.rating,
                "content": r.content,
                "created_at": r.created_at.strftime("%Y-%m-%d %H:%M") if r.created_at else "",
            }
            for r in rows
        ],
    })


@router.post("/review")
def create_review(
    data: ReviewIn,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    store = db.query(models.Store).filter(models.Store.id == data.store_id).first()
    if not store:
        return err(400, "店铺不存在")
    if data.rating < 1 or data.rating > 5:
        return err(400, "评分需在 1~5 之间")

    content = data.content.strip()
    if not content:
        return err(400, "评价内容不能为空")

    review = models.Review(
        store_id=store.id,
        user_id=current.id,
        user_name=current.name,
        rating=data.rating,
        content=content[:500],
    )
    db.add(review)
    db.commit()
    db.refresh(review)
    return ok({"id": review.id}, "评价成功")
