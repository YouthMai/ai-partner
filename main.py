import json
from typing import Any

import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI智能伴侣",description="一款基于人工智能的情感陪伴应用",version="1.0.0")

PRESETS_PATH = "data/companion_presets.json"
# 后端响应类型
class ApiResponse(BaseModel):
    code:int
    message:str
    data: Any


@app.get("/api/presets")
def get_presets():
    with open(PRESETS_PATH,"r",encoding="UTF-8") as f:
        presets = json.load(f)
        presets.sort(key=lambda x: x["sort_order"])
        return ApiResponse(code=200,message="获取预设列表成功",data=presets)






if __name__ == '__main__':
    uvicorn.run(app, host="0.0.0.0", port=8000)



