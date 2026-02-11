from app.graphql.resolvers.task_resolver import TaskQuery, TaskMutation
from app.graphql.resolvers.project_resolver import ProjectQuery, ProjectMutation
from app.graphql.resolvers.user_resolver import UserMutation

import strawberry

@strawberry.type
class Query(TaskQuery, ProjectQuery):
    pass

@strawberry.type
class Mutation(TaskMutation, ProjectMutation, UserMutation):
    pass

schema = strawberry.Schema(query=Query, mutation=Mutation)
