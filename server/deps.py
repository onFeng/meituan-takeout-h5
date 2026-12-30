import jwt as pyjwt
from fastapi import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from database import get_db
from security import decode_token
import models

bearer = HTTPBearer(auto_error=False)

class BizError(Exception):
    def __init__(self, code=400, msg="失败"):
        self.code = code
        self.msg = msg

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(bearer),
    db: Session = Depends(get_db),
):
    if credentials is None:
        raise BizError(401, "请先登录")
    try:
        payload = decode_token(credentials.credentials)
    except pyjwt.PyJWTError:
        raise BizError(401, "登录已失效，请重新登录")
    user = db.query(models.User).filter(models.User.id == int(payload["sub"])).first()
    if not user:
        raise BizError(401, "用户不存在")
    return user