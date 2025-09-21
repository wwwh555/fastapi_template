from typing import Optional, List
from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.ext.asyncio import AsyncSession

from app.modules.task.models.task import Task
from app.modules.task.daos.task_dao import TaskDao
from app.modules.task.schemas.task import TaskCreate, TaskUpdate

class TaskService:
    def __init__(self, db: AsyncSession):
        self.dao = TaskDao(db)

    async def get_task_by_id(self, task_id: int):
        return await self.dao.get_task_by_id(task_id)

    async def create_task(self, task_data: dict):
        # 检查同名任务是否存在
        existing_task = await self.dao.get_task_by_name(task_data["name"])
        if existing_task:
            raise HTTPException(status_code=400, detail="任务名称已存在")
        return await self.dao.create_task(task_data)

    async def update_task(self, task_id: int, task_data: dict):
        return await self.dao.update_task(task_id, task_data)

    async def delete_task(self, task_id: int):
        return await self.dao.delete_task(task_id)

    async def get_all_tasks(self):
        return await self.dao.get_all_tasks()

    @staticmethod
    def get_task(db: Session, task_id: int) -> Optional[Task]:
        task = task_dao.get(db, id=task_id)
        if not task:
            raise HTTPException(status_code=404, detail="任务不存在")
        return task

    @staticmethod
    def get_tasks(db: Session) -> List[Task]:
        return task_dao.get_all(db) 