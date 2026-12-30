from typing import Optional,AsyncGenerator
from fastapi.responses import StreamingResponse
from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
import os
import json
import httpx
from dotenv import load_dotenv

from common import ok
from deps import BizError, get_current_user
from database import get_db,SessionLocal
import models

load_dotenv()

router = APIRouter(prefix="/ai", tags=["AI助手"])

DEEPSEEK_KEY = os.getenv("DEEPSEEK_KEY", "")
DEEPSEEK_URL = "https://api.siliconflow.cn/v1/chat/completions"

# ============ 工具清单：4 个工具 ============
TOOLS =[
    {   
        "type": "function",
        "function": {
            "name": "get_store_list",
            "description": "获取外卖平台上的全部店铺，返回店名、月售、起送价、优惠标签",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_food_list",
            "description": "获取平台上的全部菜品，返回菜名、所属店铺、价格",
            "parameters": {"type": "object", "properties": {}},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "add_to_cart",
            "description": "把指定菜品加入当前登录用户的购物车",
            "parameters": {
                "type": "object",
                "properties": {
                    "food_id": {"type": "integer", "description": "菜品ID"},
                    "num": {"type": "integer", "description": "数量，默认1"},
                },
                "required": ["food_id"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_store_foods",
            "description": "获取指定店铺的菜单，当用户问 这家店 或 当前店铺 时使用",
            "parameters": {
                "type": "object",
                "properties": {
                    "store_id": {"type": "integer", "description": "店铺ID"},
                },
                "required": ["store_id"],
            },
        },
    },
    {
    "type": "function",
    "function": {
        "name": "get_store_knowledge",
        "description": "获取指定店铺的私货信息（优惠、公告、菜品故事、点单须知），当用户问 优惠、活动、公告、推荐理由、为什么好吃 时使用",
        "parameters": {
            "type": "object",
            "properties": {
                "store_id": {"type": "integer", "description": "店铺ID"},
                "query": {"type": "string", "description": "用户问题的关键词"},
            },
            "required": ["store_id", "query"],
        },
    },
},
]

# ============ 工具实现：4 个真正干活的函数 ============

def get_store_list(db: Session):
    stores = db.query(models.Store).all()
    # 必须带 id：后续工具（get_store_foods / get_store_knowledge）都要靠它指认店铺
    return [
        {"id": s.id, "name": s.name, "sales": s.sales, "min_price": s.min_price, "label": s.label}
        for s in stores
    ]

def get_food_list(db: Session):
    foods = (
        db.query(models.Food, models.FoodCategory, models.Store)
        .join(models.FoodCategory, models.Food.category_id == models.FoodCategory.id)
        .join(models.Store, models.FoodCategory.store_id == models.Store.id)
        .all()
    )
    return [
        {"food_id": f.id, "title": f.title, "price": f.price, "store": s.name}
        for f, c, s in foods
    ]

def add_to_cart(db: Session, user_id: int, food_id: int, num: int = 1):
    food = db.query(models.Food).filter(models.Food.id == food_id).first()
    if not food:
        raise BizError(400, f"菜品ID {food_id} 不存在")
    row = db.query(models.Cart).filter(
        models.Cart.user_id == user_id,
        models.Cart.food_id == food_id,
    ).first()
    if row:
        row.num += num
    else:
        db.add(models.Cart(user_id=user_id, food_id=food_id, num=num))
    db.commit()
    return {"food_id": food_id, "title": food.title, "num": num}

def get_store_foods(db: Session, store_id: int):
    foods = (
        db.query(models.Food, models.FoodCategory)
        .join(models.FoodCategory, models.Food.category_id == models.FoodCategory.id)
        .filter(models.FoodCategory.store_id == store_id)
        .all()
    )
    return [
        {"food_id": f.id, "title": f.title, "price": f.price, "category": c.text}
        for f, c in foods
    ]



# ============ AI 调用 ============

class ChatIn(BaseModel):
    message: str
    store_id: Optional[int] = None

async def get_embedding(text: str):
    """调硅基流动的 embedding 接口，把一段文字变成向量"""
    async with httpx.AsyncClient(timeout=15) as client:
        resp = await client.post(
            "https://api.siliconflow.cn/v1/embeddings",
            headers={"Authorization": f"Bearer {DEEPSEEK_KEY}"},
            json={
                "model": "BAAI/bge-m3",   # 中文向量模型，免费
                "input": text,
            },
        )
        result = resp.json()
    if not result.get("data"):
        raise BizError(502, f"Embedding接口错误: {result}")
    return result["data"][0]["embedding"]

def cosine_similarity(a, b):
    """计算两个向量的余弦相似度（0~1，越接近1越像）"""
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(x * x for x in b) ** 0.5
    if norm_a == 0 or norm_b == 0:
        return 0
    return dot / (norm_a * norm_b)

async def tool_get_store_knowledge(db, store_id, query):
    """RAG 检索：把 query 变向量 → 找最相似的 3 条私货"""
    query_vec = await get_embedding(query)
    all_knowledge = db.query(models.StoreKnowledge).filter(
        models.StoreKnowledge.store_id == store_id
    ).all()
    scored = []
    for k in all_knowledge:
        if k.embedding:
            vec = json.loads(k.embedding)
            scored.append((cosine_similarity(query_vec, vec), k.content))
    scored.sort(reverse=True)
    return [content for _, content in scored[:3]]


async def call_ai_stream(messages):
    """流式调用，逐块 yield (delta_text, accumulated_tool_calls_msg)"""
    async with httpx.AsyncClient(timeout=60) as client:
        async with client.stream(
            "POST",
            DEEPSEEK_URL,
            headers={"Authorization": f"Bearer {DEEPSEEK_KEY}"},
            json={
                "model": "deepseek-ai/DeepSeek-V3",
                "messages": messages,
                "tools": TOOLS,
                "temperature": 0.1,
                "stream": True,          # 关键：打开流式
            },
        ) as resp:
            async for line in resp.aiter_lines():
                if not line.startswith("data: "):
                    continue
                data = line[6:]
                if data == "[DONE]":
                    break
                chunk = json.loads(data)
                yield chunk["choices"][0].get("delta", {})

def merge_tool_calls(acc: dict, delta_tcs: list):
    """把流式碎片按 index 合并成完整的 tool_calls 列表"""
    for tc in delta_tcs:
        idx = tc["index"]
        item = acc.setdefault(idx, {"id": "", "type": "function",
                                    "function": {"name": "", "arguments": ""}})
        if tc.get("id"):
            item["id"] = tc["id"]
        fn = tc.get("function", {})
        if fn.get("name"):
            item["function"]["name"] += fn["name"]
        if fn.get("arguments"):
            item["function"]["arguments"] += fn["arguments"]
    return [acc[k] for k in sorted(acc)]



# ============ 工具执行器：根据名字分发 ============

async def execute_tool(name: str, args: dict, db: Session, user_id: int):
    if name == "get_store_list":
        return get_store_list(db)
    if name == "get_food_list":
        return get_food_list(db)
    if name == "add_to_cart":
        return add_to_cart(db, user_id, args["food_id"], args.get("num", 1))
    if name == "get_store_foods":
        return get_store_foods(db, args["store_id"])
    if name == "get_store_knowledge":
        return await tool_get_store_knowledge(db, args["store_id"], args.get("query", ""))
    raise BizError(400, f"未知工具: {name}")

# ============ 主接口：支持多轮工具调用 + 上下文感知 ============

TOOL_LABELS = {
    "get_store_list": "正在查询全部店铺…",
    "get_food_list": "正在查询全部菜品…",
    "get_store_foods": "正在查看这家店的菜单…",
    "get_store_knowledge": "正在查找店铺优惠与介绍…",
    "add_to_cart": "正在帮您加入购物车…",
}


def sse(payload: dict) -> str:
    return "data: " + json.dumps(payload, ensure_ascii=False) + "\n\n"

@router.post("/chat")
async def chat(
    payload: ChatIn,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    if not payload.message.strip():
        raise BizError(400, "message 不能为空")
    if not DEEPSEEK_KEY:
        raise BizError(500, "DEEPSEEK_KEY 未配置，请检查 .env")

    # 动态 system prompt：告诉 AI 用户当前在哪
    system_content = "你是一家外卖App的点餐助手。"
    if payload.store_id:
        store = db.query(models.Store).filter(models.Store.id == payload.store_id).first()
        if store:
            system_content += f"用户当前正在浏览店铺【{store.name}】(store_id={payload.store_id})。"
    else:
        system_content += "用户当前不在任何店铺页。如果用户点名了某家店，先调用 get_store_list 找到这家店的 store_id，再用这个 id 去调用其它工具。"
    system_content += "推荐或加购前必须先调用工具获取真实数据，禁止编造。用简短中文回答。"
    system_content += "如果用户问 优惠、活动、公告、推荐理由、为什么好吃，必须先调用 get_store_knowledge 获取店铺私货，然后直接引用工具返回的具体内容回答。工具返回的每一条都是店铺真实数据，禁止用\"没有优惠\"\"无相关信息\"打发用户，除非工具确实返回了空列表。"

    messages = [
        {"role": "system", "content": system_content},
        {"role": "user", "content": payload.message},
    ]

      
    async def event_stream():
        # 自己开一个会话：生成器是在 StreamingResponse 发送阶段才执行的，
        # 不复用外面 Depends(get_db) 的 db，避免依赖生命周期问题
        stream_db = SessionLocal()
        try:
            for _ in range(6):                      # 沿用原来的 6 轮上限
                acc = {}                            # ★ 每轮重置工具碎片累积器
                content = ""                        # ★ 累积本轮的文字输出

               
                async for delta in call_ai_stream(messages):
                    if delta.get("content"):
                        content += delta["content"]
                        yield sse({"type": "delta", "text": delta["content"]})  # 实时往外冒字
                    if delta.get("tool_calls"):
                        merge_tool_calls(acc, delta["tool_calls"])              # 喂给累积器

                # 本轮没有工具调用 = 模型给了最终答复
                if not acc:
                    yield sse({"type": "done"})
                    return

                # 把碎片拼回和非流式一样结构的 assistant 消息（原来的 msg）
                msg = {
                    "role": "assistant",
                    "content": content or None,
                    "tool_calls": [acc[k] for k in sorted(acc)],
                }
                messages.append(msg)

                
                for tc in msg["tool_calls"]:
                    name = tc["function"]["name"]
                    args = json.loads(tc["function"]["arguments"])
                    print(f"[AI工具调用] {name} {args}")
                    yield sse({"type": "tool", "label": TOOL_LABELS.get(name, "正在处理…")})
                    result = await execute_tool(name, args, stream_db, current_user.id)
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tc["id"],
                        "content": json.dumps(result, ensure_ascii=False),
                    })

            
            yield sse({"type": "delta", "text": "这个问题信息有点多，我一时没整理好，换个问法再试试？"})
            yield sse({"type": "done"})
        except httpx.TimeoutException:
            yield sse({"type": "error", "msg": "AI回复超时，请重试"})
        except Exception as e:
            print(f"[AI异常] {e}")
            yield sse({"type": "error", "msg": "AI开小差了，请稍后再试"})
        finally:
            stream_db.close()

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no",   # 告诉 Nginx 别缓冲，否则 SSE 会卡住
        },
    )
