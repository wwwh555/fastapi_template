from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class TaskBase(BaseModel):
    name: str
    description: str

class TaskCreate(TaskBase):
    pass

class TaskUpdate(TaskBase):
    name: Optional[str] = None
    description: Optional[str] = None

class TaskInDBBase(TaskBase):
    id: int
    create_time: datetime
    update_time: datetime

    class Config:
        from_attributes = True

class Task(TaskInDBBase):
    pass 