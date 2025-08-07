from django.contrib import admin
from .models import Recipe

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ['name', 'author', 'servings', 'prep_time', 'created_at']
    list_filter = ['created_at', 'author']
    search_fields = ['name', 'ingredients']
    readonly_fields = ['created_at', 'updated_at']