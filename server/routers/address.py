from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from common import ok, err
from database import get_db
from deps import get_current_user
import models
from schemas import AddressIn, AddressEditIn, AddressDeleteIn

router = APIRouter(prefix="/address", tags=["地址"])

# 数据库蛇形命名 → 前端驼峰命名（对齐 vuex userAddress 的字段）
def address_out(addr: models.Address):
    return {
        "id": addr.id,
        "name": addr.name,
        "tel": addr.tel,
        "province": addr.province,
        "city": addr.city,
        "county": addr.county,
        "addressDetail": addr.address_detail,
        "areaCode": addr.area_code,
        "isDefault": bool(addr.is_default),
    }

def clear_default(db: Session, user_id: int):
    """把该用户所有地址的默认标记清掉（设新默认前调用）"""
    db.query(models.Address).filter(
        models.Address.user_id == user_id,
        models.Address.is_default == 1,
    ).update({"is_default": 0})

def fill_fields(addr: models.Address, data: AddressIn):
    """把请求体里的字段搬到地址对象上（add 和 edit 共用）"""
    addr.name = data.name.strip()
    addr.tel = data.tel.strip()
    addr.province = data.province
    addr.city = data.city
    addr.county = data.county
    addr.address_detail = data.addressDetail
    addr.area_code = data.areaCode
    addr.is_default = 1 if data.isDefault else 0

@router.get("/list")
def address_list(
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    rows = (
        db.query(models.Address)
        .filter(models.Address.user_id == current.id)
        .all()
    )
    return ok([address_out(a) for a in rows])

@router.post("/add")
def address_add(
    data: AddressIn,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    if not data.name.strip() or not data.tel.strip():
        return err(400, "联系人和电话不能为空")
    if data.isDefault:
        clear_default(db, current.id)
    addr = models.Address(user_id=current.id)
    fill_fields(addr, data)
    # 用户的第一个地址自动设为默认
    count = db.query(models.Address).filter(models.Address.user_id == current.id).count()
    if count == 0:
        addr.is_default = 1
    db.add(addr)
    db.commit()
    db.refresh(addr)
    return ok(address_out(addr), "添加成功")

@router.post("/edit")
def address_edit(
    data: AddressEditIn,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    addr = (
        db.query(models.Address)
        .filter(models.Address.id == data.id, models.Address.user_id == current.id)
        .first()
    )
    if not addr:
        return err(400, "地址不存在")
    if not data.name.strip() or not data.tel.strip():
        return err(400, "联系人和电话不能为空")
    if data.isDefault:
        clear_default(db, current.id)
    fill_fields(addr, data)
    db.commit()
    return ok(address_out(addr), "修改成功")

@router.post("/delete")
def address_delete(
    data: AddressDeleteIn,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    addr = (
        db.query(models.Address)
        .filter(models.Address.id == data.id, models.Address.user_id == current.id)
        .first()
    )
    if not addr:
        return err(400, "地址不存在")
    db.delete(addr)
    db.commit()
    return ok(None, "删除成功")
