from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from common import ok
from database import get_db
import models

router = APIRouter(prefix="/home", tags=["首页"])

# 分类图标是纯 UI 配置，不进数据库，直接作为常量返回
BIG_SORT = [
    {"name": "美食", "icon": "icon-meishi"},
    {"name": "甜点饮品", "icon": "icon-tiandianmianbaodangaoshuiguotiandian"},
    {"name": "超市便利", "icon": "icon-chaoshigouwu"},
    {"name": "生鲜果蔬", "icon": "icon-shengxian-putao"},
    {"name": "买药", "icon": "icon-shipinyaopin"},
]
SMALL_SORT = [
    {"name": "午餐", "icon": "icon-yingyangwucanjihua"},
    {"name": "买酒", "icon": "icon-app_scenes_cocktail_"},
    {"name": "新鲜水果", "icon": "icon-xinxianguoshu_xinxianshuiguopingguo"},
    {"name": "汉堡披萨", "icon": "icon-hanbaopisa"},
    {"name": "休闲鞋", "icon": "icon-icon_cloths-"},
    {"name": "夜宵", "icon": "icon-yexiao"},
    {"name": "吐司", "icon": "icon-tusi"},
    {"name": "美人佳丽", "icon": "icon-face"},
    {"name": "跑腿", "icon": "icon-paotuiAPP"},
    {"name": "全部分类", "icon": "icon-classquanbufenlei"},
]

@router.get("/getHome")
def get_home(db: Session = Depends(get_db)):
    channels = db.query(models.HomeChannel).order_by(models.HomeChannel.sort_order).all()
    stores = db.query(models.Store).order_by(models.Store.id).all()
    centent_nav_list = []
    for idx, ch in enumerate(channels):
        # 每个榜单放同一批店，但起点错开，让各 tab 顺序不同
        shops = stores[idx:] + stores[:idx] if stores else []
        centent_nav_list.append({
            "tab": ch.tab,
            "data": [
                {
                    "id": s.id,                      # 店铺id，跳转用！
                    "pic": s.image,
                    "title": s.name,
                    "sales": "月售 " + str(s.sales),
                    "price": "起送 ¥" + str(int(s.min_price)),
                    "label": s.label.split(",") if s.label else [],
                }
                for s in shops
            ],
        })  
    return ok({
        "big_sort": BIG_SORT,
        "small_sort": SMALL_SORT,
        "centent_nav_list": centent_nav_list,
    })