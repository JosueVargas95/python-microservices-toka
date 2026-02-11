import strawberry
from typing import Callable, Any
from functools import wraps

def requires_auth(resolver: Callable) -> Callable:
    @wraps(resolver)
    async def wrapper(*args: Any, info: strawberry.types.Info, **kwargs: Any) -> Any:
        user = info.context.get("user")
        if not user:
            raise Exception("Authentication required")
        return await resolver(*args, info=info, **kwargs)
    return wrapper
