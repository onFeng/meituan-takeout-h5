import asyncio, json
from database import SessionLocal, engine, Base
import models  # 确保所有表模型注册到 Base
from routers.ai import get_embedding

def seed():
    # 先建表（如果 store_knowledge 还没有）
    Base.metadata.create_all(engine) 

    db = SessionLocal()
    store = db.query(models.Store).filter(models.Store.name == "潮汕风味档").first()
    if not store:
        print("找不到店铺，请先跑 seed_store.py")
        db.close()
        return

    print("店铺:", store.name, "id =", store.id)

    items = [
        "潮汕风味档每晚 20:00 后全场 8 折（饮料除外）",
        "我们家的粿条是手工现做，汤是猪骨熬 4 小时的老汤，不是鸡精汤",
        "点单可以备注辣度：不辣、微辣、中辣、特辣",
    ]
    for text in items:
        vec = asyncio.run(get_embedding(text))
        db.add(models.StoreKnowledge(store_id=store.id, content=text, embedding=json.dumps(vec)))
        print("已插入:", text)

    db.commit()
    db.close()
    print("完成，共插入", len(items), "条私货")

if __name__ == "__main__":
    seed()