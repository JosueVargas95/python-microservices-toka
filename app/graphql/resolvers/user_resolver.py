from app.domain.models.user import User
from app.services import user_service

import strawberry

@strawberry.type
class UserMutation:
    @strawberry.mutation
    async def login_user(self, email: str, password: str) -> str:
        payload = {"email": email, "password": password}
        data = await user_service.login_user(payload)
        return data["access_token"]

    @strawberry.mutation
    async def register_user(self, username: str, email: str, password: str) -> User:
        payload = { "username": username, "email": email, "password": password}
        data = await user_service.register_user(payload)
        return data
