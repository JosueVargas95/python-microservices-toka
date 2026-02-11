import strawberry
from typing import List, Optional
from app.services import project_service

@strawberry.type
class Project:
    id: int
    name: str
    description: Optional[str]
    start_date: Optional[str]
    end_date: Optional[str]
    created_at: str
    updated_at: str

@strawberry.type
class ProjectQuery:
    @strawberry.field
    async def projects(self, info) -> List[Project]:
        user = info.context.get("user")
        if not user:
            raise Exception("Unauthorized")
        data = await project_service.get_projects(token=info.context["request"].headers.get("Authorization"))
        return [Project(**project) for project in data]

    @strawberry.field
    async def project(self, info, id: int) -> Project:
        user = info.context.get("user")
        if not user:
            raise Exception("Unauthorized")
        data = await project_service.get_project(id, token=info.context["request"].headers.get("Authorization"))
        return Project(**data)

@strawberry.type
class ProjectMutation:
    @strawberry.mutation
    async def create_project(self, info, name: str, description: Optional[str] = None) -> Project:
        user = info.context.get("user")
        if not user:
            raise Exception("Unauthorized")
        payload = {"name": name, "description": description}
        data = await project_service.create_project(payload, token=info.context["request"].headers.get("Authorization"))
        return Project(**data)
