from fastapi import APIRouter
from app.modules.task.api.v1 import task

v1 = APIRouter()

v1.include_router(task.router, prefix='', tags=['任务管理'])
