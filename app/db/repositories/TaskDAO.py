from app.db.models.task import Task
from app.db.repositories.base import BaseDAO


class TaskDAO(BaseDAO):
    model = Task
