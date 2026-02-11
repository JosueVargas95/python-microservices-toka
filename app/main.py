from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
from app.graphql.schemas.schema import schema
from app.graphql.contexts.context import get_context

app = FastAPI(title="GraphQL API Gateway")

graphql_app = GraphQLRouter(schema, context_getter=get_context)
app.include_router(graphql_app, prefix="/graphql")

@app.get("/")
def root():
    return {"message": "GraphQL Gateway running 🚀"}
