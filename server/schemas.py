from pydantic import BaseModel

class RegisterIn(BaseModel):
    name: str
    password: str

class LoginIn(BaseModel):
    name: str
    password: str

class UpdateUserIn(BaseModel):
    nickname: str
    sign: str = ""
    password: str


# ---- 购物车 ----
class CartAddIn(BaseModel):
    food_id: int
    num: int = 1

class CartUpdateIn(BaseModel):
    id: int          # 购物车行 id
    num: int

class CartDeleteIn(BaseModel):
    id: int

# ---- 地址（字段对齐 vant 地址编辑器的 save 内容，驼峰）----
class AddressIn(BaseModel):
    name: str
    tel: str
    province: str = ""
    city: str = ""
    county: str = ""
    addressDetail: str = ""
    areaCode: str = ""
    isDefault: bool = False

class AddressEditIn(AddressIn):
    id: int

class AddressDeleteIn(BaseModel):
    id: int

# ---- 评价 ----
class ReviewIn(BaseModel):
    store_id: int
    rating: int = 5
    content: str = ""

# ---- 订单 ----
class OrderItemIn(BaseModel):
    food_id: int
    num: int

class OrderCreateIn(BaseModel):
    address_id: int
    foods: list[OrderItemIn]

