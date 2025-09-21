from sqlalchemy import Column, Integer, String, DateTime, func
from database.base_class import Base

class Task(Base):
    __tablename__ = 'repo_task'
    __table_args__ = {'comment': '任务表'}

    id = Column(Integer, primary_key=True, comment='任务ID')
    name = Column(String(255), nullable=False, default='', comment='任务名称')
    description = Column(String(500), nullable=False, default='', comment='任务描述')
    create_time = Column(DateTime, default=func.now(), comment='创建时间')
    update_time = Column(DateTime, default=func.now(), onupdate=func.now(), comment='更新时间') 