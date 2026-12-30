from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from schemas import RegisterIn, LoginIn, UpdateUserIn
from common import ok, err
from database import get_db
from security import hash_password, verify_password, create_access_token
from deps import get_current_user
import models

router = APIRouter(prefix="/user", tags=["用户"])

@router.post("/register")
def register(data: RegisterIn, db: Session = Depends(get_db)):
    name = data.name.strip()
    if not name or not data.password:
        return err(400, "用户名和密码不能为空")
    if db.query(models.User).filter(models.User.name == name).first():
        return err(400, "用户名已存在")
    user = models.User(name=name, password=hash_password(data.password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return ok({"id": user.id, "name": user.name}, "注册成功")

@router.post("/login")
def login(data: LoginIn, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.name == data.name.strip()).first()
    if not user:
        return err(400, "用户不存在")
    if not verify_password(data.password, user.password):
        return err(401, "密码错误")
    token = create_access_token(user.id, user.name)
    return ok({"id": user.id, "name": user.name, "token": token}, "登录成功")

@router.get("/userinfo")
def userinfo(current: models.User = Depends(get_current_user)):
    return ok(
        {"id": current.id, "name": current.name, "describe": current.describe},
        "获取成功",
    )

@router.post("/update")
def update_user(
    data: UpdateUserIn,
    current: models.User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    nickname = data.nickname.strip()
    if not nickname or not data.password:
        return err(400, "昵称和密码不能为空")
    # 昵称若改成别人的名字要拦截（排除自己）
    conflict = (
        db.query(models.User)
        .filter(models.User.name == nickname, models.User.id != current.id)
        .first()
    )
    if conflict:
        return err(400, "该昵称已被占用")
    current.name = nickname
    current.describe = data.sign
    current.password = hash_password(data.password)
    db.commit()
    db.refresh(current)
    return ok(
        {"id": current.id, "name": current.name, "describe": current.describe},
        "修改成功",
    )