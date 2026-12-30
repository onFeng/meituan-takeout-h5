from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from common import ok
from database import get_db
import models

router = APIRouter(prefix="/category", tags=["分类"])

ALL_CATEGORY = "全部分类"


def store_card(store: models.Store):
    """店铺卡片：字段形状和首页榜单里的店保持一致，前端可复用同一个卡片组件"""
    return {
        "id": store.id,
        "pic": store.image,
        "title": store.name,
        "sales": "月售 " + str(store.sales),
        "price": "起送 ¥" + str(int(store.min_price)),
        "label": store.label.split(",") if store.label else [],
    }


@router.get("/stores")
def category_stores(name: str = "", db: Session = Depends(get_db)):
    """按分类查店铺；name 为空或“全部分类”时返回全部店铺"""
    q = db.query(models.Store)
    if name and name != ALL_CATEGORY:
        q = q.filter(models.Store.category == name)
    stores = q.order_by(models.Store.sales.desc()).all()
    return ok({
        "category": name or ALL_CATEGORY,
        "total": len(stores),
        "list": [store_card(s) for s in stores],
    })
