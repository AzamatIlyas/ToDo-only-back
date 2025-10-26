from typing import List

from fastapi import APIRouter

from app.db.models.task import Task
from app.db.repositories.TaskDAO import TaskDAO
from app.schemas.task import STask

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)

@router.get("/")
async def get_tasks():
    return await TaskDAO.get_all()

@router.get("/")
async def get_task_by_id(id: int):
    return await TaskDAO.find_one_or_none(id=id)
#
@router.post("/")
async def create_task(task: STask):
    return await TaskDAO.add(title=task.title, description=task.description, deadline=task.deadline)
#
@router.put("/{id}")
async def update_task(task: STask, id: int):
    return await TaskDAO.update(id=id, **task.dict())
#
@router.delete("/{id}")
async def delete_task(id: int):
    return await TaskDAO.delete(id=id)
