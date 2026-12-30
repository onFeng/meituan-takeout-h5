from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from common import ok, err
from database import get_db
from deps import get_current_user
import models
from schemas import CartAddIn, CartUpdateIn, CartDeleteIn

router = APIRouter(prefix="/cart", tags=["购物车"])

# 一行菜品在购物车里的展示形状（对齐前端 vuex cartList 元素）
def cart_item(cart: models.Cart, food: models.Food):
    return {
        "id": cart.id,        # 购物车行 id（前端改数量/删除时用它定位）
        "food_id": food.id,
        "title": food.title,
        "pic": food.pic,
        "price": food.price,  # 数字，前端要算总价
        "num": cart.num,
        "add": True,
    }

@router.get("/list")
def cart_list(
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # join 查询：购物车行和它指向的菜一次查出来
    rows = (
        db.query(models.Cart, models.Food)
        .join(models.Food, models.Cart.food_id == models.Food.id)
        .filter(models.Cart.user_id == current.id)
        .all()
    )
    return ok([cart_item(cart, food) for cart, food in rows])

@router.post("/add")
def cart_add(
    data: CartAddIn,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if data.num <= 0:
        return err(400, "数量必须大于 0")
    food = db.query(models.Food).filter(models.Food.id == data.food_id).first()
    if not food:
        return err(400, "菜品不存在")

    # 同一个菜已有购物车行则累加，否则新建一行
    cart = (
        db.query(models.Cart)
        .filter(models.Cart.user_id == current.id, models.Cart.food_id == food.id)
        .first()
    )
    if cart:
        cart.num += data.num
    else:
        cart = models.Cart(user_id=current.id, food_id=food.id, num=data.num)
        db.add(cart)
    db.commit()
    db.refresh(cart)
    return ok(cart_item(cart, food), "已加入购物车")

@router.post("/update")
def cart_update(
    data: CartUpdateIn,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cart = (
        db.query(models.Cart)
        .filter(models.Cart.id == data.id, models.Cart.user_id == current.id)
        .first()
    )
    if not cart:
        return err(400, "购物车项不存在")
    if data.num <= 0:
        return err(400, "数量必须大于 0")
    cart.num = data.num
    db.commit()
    return ok(None, "修改成功")

@router.post("/delete")
def cart_delete(
    data: CartDeleteIn,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    cart = (
        db.query(models.Cart)
        .filter(models.Cart.id == data.id, models.Cart.user_id == current.id)
        .first()
    )
    if not cart:
        return err(400, "购物车项不存在")
    db.delete(cart)
    db.commit()
    return ok(None, "删除成功")
