import json
import os
from datetime import datetime
from typing import Any

import uvicorn
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI智能伴侣",description="一款基于人工智能的情感陪伴应用",version="1.0.0")

PRESETS_PATH = "data/companion_presets.json"
SESSION_PATH = "sessions"
class CreateSessionRequest(BaseModel):
    nick_name:str
# 后端响应类型
class ApiResponse(BaseModel):
    code:int
    message:str
    data: Any

# 新建会话接收类型
class CreateSessionRequest(BaseModel):
    nick_name:str
    nature:str

# 工具类
def create_session_name():
    return datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

def get_session_path(session_name:str):
    return f"{SESSION_PATH}/{session_name}.json"
os.makedirs(SESSION_PATH)
@app.post("/api/sessions",summary="新建会话",response_model=ApiResponse)
async def create_session(request: CreateSessionRequest)->ApiResponse:
    #     组装要保存的数据dict
    session_name = create_session_name()
    session_path = get_session_path(session_name)
    if not os.path.exists(session_path):

        session = {
            "nick_name":request.nick_name,
            "nature":request.nature,
            "session_name":session_name,
            "data": []
        }
        with open(session_path,"w",encoding="utf-8") as f:
            json.dump(session,f,ensure_ascii=False,indent=2)
        with open(session_path,"r",encoding="utf-8") as f:
            sessions = json.load(f)
        return ApiResponse(code=200,message="创建会话成功",data=session_name)
    return ApiResponse(code=500,message="创建会话失败")


@app.get("/api/presets")
def get_presets():
    if not os.path.exists(PRESETS_PATH):
        return ApiResponse(code = 500,message="预设文件不存在")
    else:
        with open(PRESETS_PATH,"r",encoding="UTF-8") as f:
            presets = json.load(f)
            presets.sort(key=lambda x: x["sort_order"])
            return ApiResponse(code=200,message="获取预设列表成功",data=presets)



if __name__ == '__main__':
    uvicorn.run(app, host="0.0.0.0", port=8000)



