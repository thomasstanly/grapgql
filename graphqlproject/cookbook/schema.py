import graphene
from cookbook.schemas.queries import CategoryQuery, IngredientQuery

class Query(
    CategoryQuery,
    IngredientQuery,
    graphene.ObjectType
):
    pass

schema = graphene.Schema(query=Query)