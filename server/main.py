from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from common import ok
from deps import BizError
from routers import user, home, store, cart, address, order, ai, category, search

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 业务异常统一返回 {code,msg,data}  
@app.exception_handler(BizError)
def biz_error_handler(request, exc: BizError):
    return JSONResponse(
        status_code=200,
        content={"code": exc.code, "msg": exc.msg, "data": None},
    )

# 挂载各模块路由
app.include_router(user.router)
app.include_router(home.router)
app.include_router(store.router)
app.include_router(category.router)
app.include_router(cart.router)
app.include_router(address.router)
app.include_router(order.router)
app.include_router(ai.router)
app.include_router(search.router)

@app.get("/")
def index():
    return ok("美团外卖 H5 后端运行中")