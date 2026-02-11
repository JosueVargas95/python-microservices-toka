from dotenv import load_dotenv

import os
load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "secret123")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60
TASKS_SERVICE_URL = os.getenv("TASKS_SERVICE_URL", "http://localhost:8001")