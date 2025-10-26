from datetime import datetime

from pydantic import BaseModel


class STask(BaseModel):
    title: str
    description: str
    deadline: datetime

    class Config:
        orm_mode = True