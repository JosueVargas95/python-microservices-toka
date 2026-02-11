from app.services import task_service
from app.infrastructure.utils import requires_auth

import strawberry
from typing import List, Optional

@strawberry.type
class Task:
    id: int
    title: str
    description: Optional[str]
    status: Optional[str]
    priority: Optional[str]
    due_date: Optional[str]
    project_id: int
    assignee_id: int
    created_at: str
    updated_at: str

@strawberry.type
class TaskQuery:
    @strawberry.field
    async def tasks(self) -> List[Task]:
        data = await task_service.get_tasks()
        return [Task(**task) for task in data]

    @strawberry.field
    async def task(self, id: int) -> Task:
        data = await task_service.get_task(id)
        return Task(**data)

@strawberry.type
class TaskMutation:
    @strawberry.mutation
    async def create_task(self, title: str, project_id: int, assignee_id: int) -> Task:
        payload = {"title": title, "project_id": project_id, "assignee_id": assignee_id}
        data = await task_service.create_task(payload)
        return Task(**data)