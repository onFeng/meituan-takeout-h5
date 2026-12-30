import asyncio, json
import openpyxl
from database import SessionLocal, engine, Base
import models
from routers.ai import get_embedding

def seed():
    Base.metadata.create_all(engine)
    db = SessionLocal()

    # 1. 读 Excel（values_only=True 直接拿到值，跳过表头）
    wb = openpyxl.load_workbook("knowledge.xlsx")
    rows = list(wb.active.iter_rows(min_row=2, values_only=True))

    # 2. 幂等：先删掉本次涉及店铺的旧私货，避免重复灌
    store_names = {row[0] for row in rows}
    for name in store_names:
        store = db.query(models.Store).filter(models.Store.name == name).first()
        if store:
            db.query(models.StoreKnowledge).filter(
                models.StoreKnowledge.store_id == store.id
            ).delete(synchronize_session=False)
    db.commit()

    # 3. 逐行灌库：按店名查 store_id → 内容带上类型前缀 → 算向量 → 插入
    count = 0
    for store_name, ktype, content in rows:
        if not store_name or not content:
            continue  # 跳过空行
        store = db.query(models.Store).filter(models.Store.name == store_name).first()
        if not store:
            print(f"⚠ 跳过：找不到店铺【{store_name}】")
            continue
        text = f"[{ktype}] {content}"   # 把类型拼进内容，检索时也能命中
        vec = asyncio.run(get_embedding(text))
        db.add(models.StoreKnowledge(
            store_id=store.id, content=text, embedding=json.dumps(vec)
        ))
        count += 1
        print(f"已插入 [{store_name}] {text}")

    db.commit()
    db.close()
    print(f"完成，共插入 {count} 条私货")

if __name__ == "__main__":
    seed()