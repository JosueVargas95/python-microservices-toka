import httpx
from typing import List

SERVICE_REST_URL = "http://localhost:8001"

async def get_projects(token: str) -> List[dict]:
    headers = {"Authorization": token}
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SERVICE_REST_URL}/projects", headers=headers)
        response.raise_for_status()
        return response.json()

async def get_project(project_id: int, token: str) -> dict:
    headers = {"Authorization": token}
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SERVICE_REST_URL}/projects/{project_id}", headers=headers)
        response.raise_for_status()
        return response.json()

async def create_project(data: dict, token: str) -> dict:
    headers = {"Authorization": token}
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{SERVICE_REST_URL}/projects", json=data, headers=headers)
        response.raise_for_status()
        return response.json()

async def update_project(project_id: int, data: dict, token: str) -> dict:
    headers = {"Authorization": token}
    async with httpx.AsyncClient() as client:
        response = await client.put(f"{SERVICE_REST_URL}/projects/{project_id}", json=data, headers=headers)
        response.raise_for_status()
        return response.json()

async def delete_project(project_id: int, token: str) -> dict:
    headers = {"Authorization": token}
    async with httpx.AsyncClient() as client:
        response = await client.delete(f"{SERVICE_REST_URL}/projects/{project_id}", headers=headers)
        response.raise_for_status()
        return response.json()
