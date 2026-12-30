"""搜索：按关键词模糊匹配店铺（店名/分类/优惠标签）和菜品（菜名/菜品分类/店名）。"""
from fastapi import APIRouter, Depends
from sqlalchemy import or_
from sqlalchemy.orm import Session

from common import ok
from database import get_db
import models

router = APIRouter(prefix="/search", tags=["搜索"])


def store_card(store: models.Store):
    """店铺卡片，字段形状与首页榜单、分类列表保持一致"""
    return {
        "id": store.id,
        "pic": store.image,
        "title": store.name,
        "sales": "月售 " + str(store.sales),
        "price": "起送 ¥" + str(int(store.min_price)),
        "label": store.label.split(",") if store.label else [],
    }


def like_pattern(keyword: str):
    """把用户输入的 % _ \\ 当作普通字符处理，避免通配符误伤"""
    escaped = keyword.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_")
    return f"%{escaped}%"


@router.get("")
def search(q: str = "", db: Session = Depends(get_db)):
    keyword = q.strip()
    if not keyword:
        return ok({"keyword": "", "total": 0, "stores": [], "foods": []})

    pattern = like_pattern(keyword)

    # 店铺：店名、分类、优惠标签命中
    stores = (
        db.query(models.Store)
        .filter(
            or_(
                models.Store.name.like(pattern, escape="\\"),
                models.Store.category.like(pattern, escape="\\"),
                models.Store.label.like(pattern, escape="\\"),
            )
        )
        .order_by((models.Store.name == keyword).desc(), models.Store.sales.desc())
        .all()
    )

    # 菜品：菜名、所属菜品分类、所属店铺名命中；带上店铺信息方便前端跳转
    rows = (
        db.query(models.Food, models.FoodCategory, models.Store)
        .join(models.FoodCategory, models.Food.category_id == models.FoodCategory.id)
        .join(models.Store, models.FoodCategory.store_id == models.Store.id)
        .filter(
            or_(
                models.Food.title.like(pattern, escape="\\"),
                models.FoodCategory.text.like(pattern, escape="\\"),
                models.Store.name.like(pattern, escape="\\"),
            )
        )
        .order_by((models.Food.title == keyword).desc(), models.Store.sales.desc())
        .all()
    )
    foods = [
        {
            "id": food.id,
            "title": food.title,
            "pic": food.pic,
            "price": food.price,
            "store_id": store.id,
            "store_name": store.name,
            "category_text": cat.text,
        }
        for food, cat, store in rows
    ]

    return ok({
        "keyword": keyword,
        "total": len(stores) + len(foods),
        "stores": [store_card(s) for s in stores],
        "foods": foods,
    })
