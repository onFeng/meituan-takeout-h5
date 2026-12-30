import bcrypt
import jwt
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
import os



load_dotenv()


def hash_password(plain: str) -> str:
    # 把明文密码加盐哈希，返回可存库的字符串
    return bcrypt.hashpw(plain.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def verify_password(plain: str, hashed: str) -> bool:
    # 登录时用：把用户输入的明文和库里的哈希比对
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))



# 签名密钥：从 .env 读取，不再硬编码
SECRET_KEY = os.getenv("JWT_SECRET", "fallback-not-for-production")
ALGORITHM = "HS256"
EXPIRE_HOURS = 72

def create_access_token(user_id: int, name: str) -> str:
    payload = {
        "sub": str(user_id),          # 主体：用户 id（JWT 惯例用字符串）
        "name": name,                 # 自定义字段：用户名
        "exp": datetime.now(timezone.utc) + timedelta(hours=EXPIRE_HOURS),  # 过期时间
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_token(token: str) -> dict:
    # 验签并解码；伪造或过期会抛异常，交给调用方处理
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])