"""店铺模块种子数据：18 家店铺覆盖首页全部分类（含菜单）。可反复执行（幂等）。"""
from database import SessionLocal
import models
from image_map import STORE_IMAGES, FOOD_IMAGES

# 店铺封面与菜品图统一使用本地图片（public/images 下），详见 image_map.py
# 占位变量保留，兼容下方 SHOPS 中的 COVER[...] / DISH[...] 引用
COVER = {
    f"s{i:02d}": "" for i in range(1, 19)
}
DISH = {
    f"f{i:02d}": "" for i in range(1, 19)
}

db = SessionLocal()

# 第 0 步：清空旧数据（先删子表再删父表）
# carts / order_items 都有外键指向 foods；store_knowledge 外键指向 stores，都必须先清
db.query(models.OrderItem).delete()
db.query(models.Order).delete()
db.query(models.Cart).delete()
db.query(models.Review).delete()
db.query(models.StoreKnowledge).delete()
db.query(models.Food).delete()
db.query(models.FoodCategory).delete()
db.query(models.Store).delete()
db.commit()

SHOPS = [
    {
        "name": "潮汕风味档", "category": "美食", "image": COVER["s01"],
        "sales": 2888, "min_price": 20.0, "label": "满30减5,新客立减",
        "cats": [
            ("热销套餐", [("生腌拼盘", DISH["f01"], 45.0), ("蚝烙", DISH["f05"], 22.0)]),
            ("招牌小吃", [("猪捞粿", DISH["f04"], 12.0), ("肠粉", DISH["f06"], 10.0)]),
        ],
    },
    {
        "name": "潮汕粿条汤", "category": "美食", "image": COVER["s02"],
        "sales": 3000, "min_price": 15.0, "label": "满25减3,配送费立减",
        "cats": [
            ("热销套餐", [("牛肉丸粿条汤", DISH["f03"], 20.0), ("手打牛肉丸", DISH["f02"], 18.0)]),
            ("主食", [("干拌粿条", DISH["f03"], 16.0), ("鲜虾粿条汤", DISH["f03"], 25.0)]),
        ],
    },
    {
        "name": "潮汕小吃店", "category": "美食", "image": COVER["s03"],
        "sales": 3200, "min_price": 10.0, "label": "满20减3",
        "cats": [
            ("热销套餐", [("蚝烙", DISH["f05"], 25.0), ("猪捞粿", DISH["f04"], 12.0)]),
            ("招牌主食", [("肠粉", DISH["f06"], 10.0), ("粿条汤", DISH["f03"], 15.0)]),
        ],
    },
    {
        "name": "老四川酸菜鱼", "category": "午餐", "image": COVER["s04"],
        "sales": 5600, "min_price": 25.0, "label": "满50减8,新客立减",
        "cats": [
            ("招牌主菜", [("酸菜鱼", DISH["f07"], 58.0), ("水煮鱼", DISH["f08"], 68.0)]),
            ("双人套餐", [("酸菜鱼双人餐", DISH["f07"], 88.0), ("水煮鱼双人餐", DISH["f08"], 98.0)]),
        ],
    },
    {
        "name": "隆江猪脚饭", "category": "午餐", "image": COVER["s05"],
        "sales": 4200, "min_price": 15.0, "label": "满25减4",
        "cats": [
            ("招牌饭类", [("猪脚饭", DISH["f09"], 25.0), ("猪脚双拼饭", DISH["f09"], 28.0)]),
            ("加料小食", [("卤蛋", DISH["f02"], 3.0), ("时蔬", DISH["f17"], 8.0)]),
        ],
    },
    {
        "name": "蜜雪冰城", "category": "甜点饮品", "image": COVER["s06"],
        "sales": 9800, "min_price": 10.0, "label": "满15减2,全城送",
        "cats": [
            ("人气饮品", [("珍珠奶茶", DISH["f10"], 7.0), ("杨枝甘露", DISH["f11"], 12.0)]),
            ("冰凉一夏", [("柠檬水", DISH["f10"], 6.0), ("芒果冰沙", DISH["f11"], 10.0)]),
        ],
    },
    {
        "name": "茶百道", "category": "甜点饮品", "image": COVER["s07"],
        "sales": 7600, "min_price": 15.0, "label": "满25减5,新客立减",
        "cats": [
            ("鲜果茶", [("杨枝甘露", DISH["f11"], 16.0), ("芝士芒芒", DISH["f11"], 18.0)]),
            ("奶茶系列", [("珍珠奶茶", DISH["f10"], 14.0), ("芝士奶盖茶", DISH["f10"], 15.0)]),
        ],
    },
    {
        "name": "美宜佳便利店", "category": "超市便利", "image": COVER["s08"],
        "sales": 2300, "min_price": 20.0, "label": "24小时营业,极速送达",
        "cats": [
            ("冰镇饮料", [("冰镇矿泉水", DISH["f10"], 3.0), ("气泡水", DISH["f10"], 5.0)]),
            ("零食速食", [("薯条零食包", DISH["f13"], 8.0), ("水果杯", DISH["f16"], 12.0)]),
        ],
    },
    {
        "name": "盒马鲜生", "category": "生鲜果蔬", "image": COVER["s09"],
        "sales": 6100, "min_price": 39.0, "label": "满69减10,当日达",
        "cats": [
            ("时令蔬菜", [("有机蔬菜包", DISH["f17"], 12.0), ("沙拉菜组合", DISH["f17"], 15.0)]),
            ("水果精选", [("水果礼盒", DISH["f16"], 48.0), ("果切拼盘", DISH["f16"], 19.0)]),
        ],
    },
    {
        "name": "每日鲜果切", "category": "新鲜水果", "image": COVER["s10"],
        "sales": 3400, "min_price": 12.0, "label": "满20减3,现切现送",
        "cats": [
            ("现切果盒", [("缤纷果切", DISH["f16"], 15.0), ("西瓜杯", DISH["f16"], 9.0)]),
            ("果捞酸奶", [("芒果酸奶捞", DISH["f11"], 16.0), ("草莓酸奶捞", DISH["f16"], 18.0)]),
        ],
    },
    {
        "name": "大参林药房", "category": "买药", "image": COVER["s11"],
        "sales": 1500, "min_price": 20.0, "label": "24小时送药,正品保障",
        "cats": [
            ("常备药品", [("维生素C片", DISH["f18"], 19.0), ("感冒清热颗粒", DISH["f18"], 15.0)]),
            ("家庭药箱", [("创可贴组合", DISH["f18"], 8.0), ("退热贴", DISH["f18"], 12.0)]),
        ],
    },
    {
        "name": "华莱士炸鸡汉堡", "category": "汉堡披萨", "image": COVER["s12"],
        "sales": 8200, "min_price": 20.0, "label": "满30减6,第二份半价",
        "cats": [
            ("人气汉堡", [("香辣鸡腿堡", DISH["f12"], 15.0), ("双层牛肉堡", DISH["f12"], 22.0)]),
            ("小食拼盘", [("黄金薯条", DISH["f13"], 8.0), ("劲爆鸡米花", DISH["f13"], 12.0)]),
        ],
    },
    {
        "name": "深夜烧烤档", "category": "夜宵", "image": COVER["s13"],
        "sales": 2900, "min_price": 25.0, "label": "满50减10,营业到凌晨3点",
        "cats": [
            ("烤串拼盘", [("烤串拼盘", DISH["f14"], 38.0), ("烤鸡翅", DISH["f14"], 22.0)]),
            ("主食小炒", [("炒粉", DISH["f03"], 15.0), ("烤蔬菜", DISH["f17"], 12.0)]),
        ],
    },
    {
        "name": "茅台酱酒行", "category": "买酒", "image": COVER["s14"],
        "sales": 860, "min_price": 59.0, "label": "保真,假一赔十",
        "cats": [
            ("白酒专区", [("酱香白酒", DISH["f18"], 599.0), ("浓香白酒", DISH["f18"], 168.0)]),
            ("精酿啤酒", [("精酿啤酒整箱", DISH["f18"], 89.0), ("小麦白啤", DISH["f18"], 12.0)]),
        ],
    },
    {
        "name": "麦香吐司工坊", "category": "吐司", "image": COVER["s15"],
        "sales": 1780, "min_price": 15.0, "label": "满20减3,现烤出炉",
        "cats": [
            ("招牌吐司", [("黄油厚吐司", DISH["f15"], 16.0), ("蜂蜜吐司", DISH["f15"], 14.0)]),
            ("轻食搭配", [("吐司三明治", DISH["f15"], 18.0), ("蔬菜沙拉", DISH["f17"], 15.0)]),
        ],
    },
    {
        "name": "闪电跑腿服务站", "category": "跑腿", "image": COVER["s16"],
        "sales": 640, "min_price": 0.0, "label": "30分钟送达,超时赔付",
        "cats": [
            ("代办跑腿", [("代取快递", COVER["s16"], 8.0), ("代买餐食", COVER["s16"], 10.0)]),
            ("同城急送", [("同城文件急送", COVER["s16"], 15.0), ("同城物品急送", COVER["s16"], 20.0)]),
        ],
    },
    {
        "name": "悦己美妆造型", "category": "美人佳丽", "image": COVER["s17"],
        "sales": 520, "min_price": 0.0, "label": "预约立减10元",
        "cats": [
            ("妆造服务", [("日常妆造", COVER["s17"], 99.0), ("晚宴妆造", COVER["s17"], 199.0)]),
            ("造型设计", [("新娘造型", COVER["s17"], 599.0), ("写真造型", COVER["s17"], 299.0)]),
        ],
    },
    {
        "name": "潮流鞋仓", "category": "休闲鞋", "image": COVER["s18"],
        "sales": 1120, "min_price": 0.0, "label": "7天无理由退换",
        "cats": [
            ("休闲鞋款", [("经典小白鞋", COVER["s18"], 199.0), ("透气跑鞋", COVER["s18"], 259.0)]),
            ("搭配配件", [("运动袜三双装", COVER["s18"], 39.0), ("鞋带套装", COVER["s18"], 19.0)]),
        ],
    },
]


for shop in SHOPS:
    store = models.Store(
        name=shop["name"], category=shop["category"], image=STORE_IMAGES.get(shop["name"], shop["image"]),
        sales=shop["sales"], min_price=shop["min_price"], label=shop["label"],
    )
    db.add(store); db.commit(); db.refresh(store)
    for i, (cat_text, foods_list) in enumerate(shop["cats"]):
        cat = models.FoodCategory(store_id=store.id, text=cat_text, sort_order=i)
        db.add(cat); db.commit(); db.refresh(cat)
        for title, pic, price in foods_list:
            db.add(models.Food(category_id=cat.id, title=title, pic=FOOD_IMAGES.get(title, pic), price=price))
    db.commit()

db.close()
print(f"种子完成：{len(SHOPS)} 家店铺")
