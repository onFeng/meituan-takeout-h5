from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from common import ok, err
from database import get_db
from deps import get_current_user
import models
from schemas import OrderCreateIn

router = APIRouter(prefix="/order", tags=["订单"])

@router.post("/create")
def order_create(
    data: OrderCreateIn,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # 1. 校验地址归属当前用户
    addr = (
        db.query(models.Address)
        .filter(models.Address.id == data.address_id, models.Address.user_id == current.id)
        .first()
    )
    if not addr:
        return err(400, "收货地址不存在")

    if not data.foods:
        return err(400, "订单不能为空")

    # 2. 按数据库里的价格重算总价（不信任前端传来的价格）
    order = models.Order(user_id=current.id, address_id=addr.id, total_price=0)
    db.add(order)
    db.flush()  # 先拿到 order.id，明细要引用它（还不提交，事务未结束）

    total = 0.0
    for item in data.foods:
        food = db.query(models.Food).filter(models.Food.id == item.food_id).first()
        if not food:
            db.rollback()
            return err(400, f"菜品 {item.food_id} 不存在")
        if item.num <= 0:
            db.rollback()
            return err(400, "菜品数量必须大于 0")
        total += food.price * item.num
        db.add(models.OrderItem(
            order_id=order.id,
            food_id=food.id,
            title=food.title,   # 快照：把下单那一刻的菜名/图/价存进订单
            pic=food.pic,
            price=food.price,
            num=item.num,
        ))
    order.total_price = total
    db.commit()
    db.refresh(order)
    return ok({"id": order.id, "total_price": order.total_price}, "下单成功")

@router.get("/list")
def order_list(
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    orders = (
        db.query(models.Order)
        .filter(models.Order.user_id == current.id)
        .order_by(models.Order.id.desc())
        .all()
    )
    result = []
    for o in orders:
        items = (
            db.query(models.OrderItem)
            .filter(models.OrderItem.order_id == o.id)
            .all()
        )
        result.append({
            "id": o.id,
            "total_price": o.total_price,
            "status": o.status,
            "created_at": o.created_at.strftime("%Y-%m-%d %H:%M:%S") if o.created_at else "",
            "foods": [
                {"title": it.title, "pic": it.pic, "price": it.price, "num": it.num}
                for it in items
            ],
        })
    return ok(result)
