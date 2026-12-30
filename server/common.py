def ok(data=None, msg="成功"):
    return {"code": 200, "msg": msg, "data": data}

def err(code=400, msg="失败"):
    return {"code": code, "msg": msg, "data": None}