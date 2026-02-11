# app/graphql/contexts/context.py
from jose import jwt, JWTError
from fastapi import Request

SECRET_KEY = "supersecret"
ALGORITHM = "HS256"

async def get_context(request: Request):
    token = request.headers.get("Authorization")
    user = None
    if token and token.startswith("Bearer "):
        try:
            payload = jwt.decode(token.split(" ")[1], SECRET_KEY, algorithms=[ALGORITHM])
            user = {
                "id": payload["sub"],
                "email": payload["email"],
                "role": payload["role"],
            }
        except JWTError:
            user = None
    return {"request": request, "user": user}
