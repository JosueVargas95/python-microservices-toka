# 🧠 Toka Backend — Documentación Técnica
## 📘 Descripción General

Sistema backend basado en microservicios para la gestión de usuarios, proyectos y tareas, protegido con JWT.
Consta de dos servicios:

##### API Gateway (GraphQL - Strawberry):

* Orquesta las peticiones al microservicio REST.

* Maneja autenticación y autorización.

* Expone un esquema GraphQL con queries y mutations.

* Project/Task/User Service (REST - FastAPI):

##### Implementa CRUDs para User, Project, Task.

* Usa SQLAlchemy ORM.

* Expone endpoints REST protegidos con middleware JWT.

# Stack

```sh
| Capa            | Tecnología                 |
| --------------- | -------------------------- |
| Lenguaje        | Python 3.11                |
| Framework API   | FastAPI                    |
| Gateway GraphQL | Strawberry                 |
| ORM             | SQLAlchemy                 |
| DB              | PostgreSQL                 |
| Autenticación   | JWT (python-jose)          |
| Cliente HTTP    | httpx                      |
| Infraestructura | Docker-ready microservices |
```

# Diagrama C4 con markdown

## Contexto

```sh
System: Toka Task Management System

Users ---[uses GraphQL API]---> API Gateway (GraphQL)
API Gateway ---[HTTP calls]---> Project/Task/User Service (REST)
REST Service ---[reads/writes]---> PostgreSQL Database
```

## Contenedores

```sh
+--------------------------------------------------+
|                 Toka System                      |
|                                                  |
|  +-------------------+       +-----------------+ |
|  |  API Gateway      | --->  |  REST Service   | |
|  | (GraphQL, JWT)    |       | (CRUD, FastAPI) | |
|  +-------------------+       +-----------------+ |
|              |                        |          |
|              v                        v          |
|          Client UI              PostgreSQL DB    |
+--------------------------------------------------+

```

## Componentes

```sh
API Gateway
├── config/config
├── domain/
|   ├── models/
|       ├── user.py
├── graphql/
|   ├── contexts/
|   |   ├── context.py
|   ├── resolvers/
|   |   ├── task_resolver.py
|   │   ├── project_resolver.py
|   │   └── user_resolver.py
|   ├── schemas/
|   |   ├── schema.py
|   ├── types/
|       ├── task.py
|       ├── user.py
├── services/
│   ├── project_service.py
│   ├── task_service.py
│   └── auth_service.py
└── infrastructure/
    ├── encryption/bcrypt.py

REST Service
├── config/config.py
├── interfaces/
|   ├── controllers/
|   |   ├── auth_controller.py
|   |   ├── project_controller.py
|   |   ├── task_controller.py
|   ├── middlewares/auth.py
│   ├── routers/
|   │   ├── auth_router.py
│   │   ├── project_router.py
│   │   └── task_router.py
│   └── schemas/
|       ├── project_router.py
|       ├── auth_router.py
|       ├── user_router.py
├── application/use_cases/
│   |── auth_use_case.py
│   |── project_use_case.py
│   |── task_use_case.py
├── infrastructure/
│   ├── repositories/
│   |── orm/config.py
│   |── bcrypt/config.py
│   └── encryption/config.py
└── domain/
    ├── entities/
    ├── enums/
    └── interfaces/
```

# Endpoint Rest
| Método   | Endpoint         | Descripción                |
| -------- | ---------------- | -------------------------- |
| `GET`    | `/projects`      | Listar todos los proyectos |
| `GET`    | `/projects/{id}` | Obtener un proyecto        |
| `POST`   | `/projects`      | Crear un nuevo proyecto    |
| `PUT`    | `/projects/{id}` | Actualizar un proyecto     |
| `DELETE` | `/projects/{id}` | Eliminar un proyecto       |

| Método   | Endpoint      | Descripción             |
| -------- | ------------- | ----------------------- |
| `GET`    | `/tasks`      | Listar todas las tareas |
| `GET`    | `/tasks/{id}` | Obtener una tarea       |
| `POST`   | `/tasks`      | Crear una nueva tarea   |
| `PUT`    | `/tasks/{id}` | Actualizar una tarea    |
| `DELETE` | `/tasks/{id}` | Eliminar una tarea      |


# Levantar servicios
```sh
cd apigateway && uvicorn main:app --reload --port 8000
cd project_task_user && uvicorn main:app --reload --port 8001

docker compose up -d
```

# Crear tablas
```sh
poetry run python -m app.infrastructure.orm.config
```