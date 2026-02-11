import httpx
from typing import List

SERVICE_REST_URL = "http://localhost:8001"

async def get_tasks() -> List[dict]:
    async with httpx.AsyncClient() as client:
        print("get_task")
        response = await client.get(f"{SERVICE_REST_URL}/tasks")
        response.raise_for_status()
        return response.json()

async def get_task(task_id: int) -> dict:
    async with httpx.AsyncClient() as client:
        print("get_task_by_id", f"{SERVICE_REST_URL}/tasks/{task_id}")
        response = await client.get(f"{SERVICE_REST_URL}/tasks/{task_id}")
        response.raise_for_status()
        return response.json()

async def create_task(data: dict) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.post(f"{SERVICE_REST_URL}/tasks", json=data)
        response.raise_for_status()
        return response.json()

async def update_task(task_id: int, data: dict) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.put(f"{SERVICE_REST_URL}/tasks/{task_id}", json=data)
        response.raise_for_status()
        return response.json()

async def delete_task(task_id: int) -> dict:
    async with httpx.AsyncClient() as client:
        response = await client.delete(f"{SERVICE_REST_URL}/tasks/{task_id}")
        response.raise_for_status()
        return response.json()
