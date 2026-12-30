from sqlalchemy import (
    Column, Integer, String, Float, ForeignKey, DateTime, func, Text,
)
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(50), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)
    describe = Column(String(200), nullable=False, server_default="", default="")



# 首页榜单（一的一方）
class HomeChannel(Base):
    __tablename__ = "home_channels"

    id = Column(Integer, primary_key=True, autoincrement=True)
    tab = Column(String(50), nullable=False)
    sort_order = Column(Integer, default=0)

# 首页榜单里的菜（多的一方）
class HomeFood(Base):
    __tablename__ = "home_foods"

    id = Column(Integer, primary_key=True, autoincrement=True)
    channel_id = Column(Integer, ForeignKey("home_channels.id"), nullable=False)
    title = Column(String(100), nullable=False)
    pic = Column(String(500), server_default="")
    price = Column(Float, default=0.0)
    sales = Column(Integer, default=0)
    label = Column(String(100), server_default="")


# ============ 店铺模块（店铺 → 分类 → 菜品，两层一对多） ============

class Store(Base):
    __tablename__ = "stores"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    category = Column(String(50), server_default="", index=True)  # 所属分类（美食/甜点饮品/…）
    image = Column(String(500), server_default="")
    sales = Column(Integer, default=0)              # 月售
    min_price = Column(Float, default=0.0)          # 起送价
    label = Column(String(200), server_default="")  # 优惠标签，逗号分隔
    feature = Column(String(255), server_default="")  # 店铺特色 / 推荐理由（简短一句话）


class FoodCategory(Base):
    __tablename__ = "food_categories"

    id = Column(Integer, primary_key=True, autoincrement=True)
    store_id = Column(Integer, ForeignKey("stores.id"), nullable=False)
    text = Column(String(50), nullable=False)  # 分类名，mock 里就叫 text
    sort_order = Column(Integer, default=0)


class Food(Base):
    __tablename__ = "foods"

    id = Column(Integer, primary_key=True, autoincrement=True)
    category_id = Column(Integer, ForeignKey("food_categories.id"), nullable=False)
    title = Column(String(100), nullable=False)
    pic = Column(String(500), server_default="")
    price = Column(Float, default=0.0)
    is_new = Column(Integer, default=0)             # 1=新品，供 AI 助手展示新品菜品


# ============ 购物车模块（每行 = 某用户对某菜的数量） ============

class Cart(Base):
    __tablename__ = "carts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    food_id = Column(Integer, ForeignKey("foods.id"), nullable=False)
    num = Column(Integer, nullable=False, default=1)


# ============ 地址模块（字段对齐前端 van-address-edit 的 save 内容） ============

class Address(Base):
    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    name = Column(String(50), nullable=False)          # 收货人
    tel = Column(String(20), nullable=False)
    province = Column(String(50), server_default="")
    city = Column(String(50), server_default="")
    county = Column(String(50), server_default="")
    address_detail = Column(String(200), server_default="")  # 详细地址
    area_code = Column(String(20), server_default="")
    is_default = Column(Integer, nullable=False, default=0)  # 1=默认地址


# ============ 订单模块（主表 + 明细快照） ============

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    address_id = Column(Integer, ForeignKey("addresses.id"), nullable=False)
    total_price = Column(Float, nullable=False, default=0.0)
    status = Column(String(20), nullable=False, server_default="待付款")
    created_at = Column(DateTime, server_default=func.now())


class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False, index=True)
    food_id = Column(Integer, ForeignKey("foods.id"), nullable=False)
    title = Column(String(100), nullable=False)   # 下单时的快照
    pic = Column(String(500), server_default="")
    price = Column(Float, nullable=False)         # 下单时的单价
    num = Column(Integer, nullable=False)

# ============ 评价模块（游客可看，登录后可发） ============

class Review(Base):
    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True, autoincrement=True)
    store_id = Column(Integer, ForeignKey("stores.id"), nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)  # 种子数据可为空
    user_name = Column(String(50), nullable=False, server_default="匿名用户")
    rating = Column(Integer, nullable=False, default=5)               # 1~5 星
    content = Column(Text, nullable=False)                             # MySQL 的 TEXT 不能设默认值
    created_at = Column(DateTime, server_default=func.now())


class StoreKnowledge(Base):
    __tablename__ = "store_knowledge"

    id = Column(Integer, primary_key=True, autoincrement=True)
    store_id = Column(Integer, ForeignKey("stores.id"), nullable=False, index=True)
    content = Column(Text, nullable=False)          # 文本片段
    embedding = Column(Text)                         # 向量（JSON 字符串存）
