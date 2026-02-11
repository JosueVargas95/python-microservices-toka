from app.domain.models.user import User

import httpx

SERVICE_REST_URL = "http://localhost:8001"

async def login_user(data: dict) -> str:
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{SERVICE_REST_URL}/auth/login", json=data)
        response.raise_for_status()
        return response.json()

async def register_user(data: dict) -> User:
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{SERVICE_REST_URL}/auth/register", json=data)
        response.raise_for_status()
        return response.json()
