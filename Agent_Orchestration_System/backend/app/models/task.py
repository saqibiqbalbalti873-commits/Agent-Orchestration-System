
from pydantic import BaseModel, Field


class TaskRequest(BaseModel):
    task: str = Field(
        ...,
        min_length=1,
        max_length=10000,
        description="Task submitted by the user"
    )


class TaskResponse(BaseModel):
    status: str
    provider: str
    answer: str
