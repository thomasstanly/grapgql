import graphene

from cookbook.models import Category, Ingredient
from .types import CategoryType, IngredientType


class CategoryQuery(graphene.ObjectType):
    category_by_name = graphene.Field(
        CategoryType,
        asd=graphene.Int(required=True)
    )

    def resolve_category_by_name(root, info,asd):
        try:
            return Category.objects.get(id=asd)
        except Category.DoesNotExist:
            return None

class IngredientQuery(graphene.ObjectType):
    all_ingredients = graphene.List(IngredientType)
    def resolve_all_ingredients(root, info):
        return Ingredient.objects.select_related("category").all()
    
    ingredient_by_category = graphene.List(
        IngredientType,
        id = graphene.Int(required=True)
    )
    def resolve_ingredient_by_category(root, info, id):
         return Ingredient.objects.select_related("category").filter(category_id=id)
    