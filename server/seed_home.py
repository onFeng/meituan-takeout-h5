from database import SessionLocal
import models
from image_map import HOME_IMAGES

# 本地菜品图，与菜单保持一致
IMG_鹅肉 = HOME_IMAGES["鹅肉"]
IMG_粿条汤 = HOME_IMAGES["粿条汤"]
IMG_牛肉丸 = HOME_IMAGES["牛肉丸"]
IMG_生腌 = HOME_IMAGES["生腌"]
IMG_猪捞粿 = HOME_IMAGES["猪捞粿"]
IMG_肠粉 = HOME_IMAGES["肠粉"]

db = SessionLocal()

# —— 第 0 步：先清空旧数据，保证脚本可反复执行（先删子表，再删父表）——
db.query(models.HomeFood).delete()
db.query(models.HomeChannel).delete()
db.commit()

# —— 第 1 步：先插入 4 个榜单 ——
channel_names = ["天天神券", "减配送费", "点评高分", "会员满减"]
channels = []
for i, tab in enumerate(channel_names):
    ch = models.HomeChannel(tab=tab, sort_order=i)
    db.add(ch)
    channels.append(ch)
db.commit()                  # 提交后数据库才生成自增 id
for ch in channels:
    db.refresh(ch)           # 把生成的 id 读回到对象里

# —— 第 2 步：再插入菜，用下标对应到上面的榜单 ——
# 每条 = (属于第几个榜单, 菜名, 图片, 价格, 销量, 标签)
foods = [
    (0, "潮汕粿条汤",    IMG_粿条汤, 20.0, 2888, "门店上新,很下饭"),
    (0, "潮汕生腌店",    IMG_生腌, 45.0, 2888, "门店上新,很下饭"),
    (0, "潮汕小吃店",    IMG_肠粉, 22.0, 1600, "门店上新,很下饭"),
    (1, "潮汕粿条汤",    IMG_粿条汤, 20.0, 2888, "门店上新,很下饭"),
    (2, "潮汕生腌店",    IMG_生腌, 45.0, 2888, "门店上新,很下饭"),
    (2, "潮汕小吃店",    IMG_肠粉, 22.0, 1600, "门店上新,很下饭"),
    (3, "潮汕小吃店",    IMG_肠粉, 22.0, 1600, "门店上新,很下饭"),
]
for idx, title, pic, price, sales, label in foods:
    food = models.HomeFood(
        channel_id=channels[idx].id,   # 外键：指向对应榜单
        title=title,
        pic=pic,
        price=price,
        sales=sales,
        label=label,
    )
    db.add(food)
db.commit()

print(f"种子数据完成：{len(channels)} 个榜单，{len(foods)} 道菜")
db.close()