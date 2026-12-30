from database import engine, Base
import models  # 必须先导入，SQLAlchemy 才能发现这些模型类

# 只建"还不存在"的表，已有的 users 表不会被动到
Base.metadata.create_all(bind=engine)
print("数据表创建完成")