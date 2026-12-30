from database import engine
from sqlalchemy import text

# 外键链从"子"到"父"删：先删引用别人的，再删被引用的
TABLES = ["order_items", "carts", "orders", "foods", "food_categories", "stores"]

with engine.begin() as conn:
    for t in TABLES:
        conn.execute(text(f"DROP TABLE IF EXISTS {t}"))
print("旧表已删除")