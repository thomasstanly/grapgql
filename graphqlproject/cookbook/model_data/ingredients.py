from django.db import models

class Ingredient(models.Model):
    name = models.CharField(max_length=100)
    notes = models.TextField()
    category = models.ForeignKey(
        "cookbook.Category", related_name="ingredients", on_delete=models.CASCADE
    )

    def __str__(self):
        return self.name