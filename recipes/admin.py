from django.contrib import admin
from .models import (
    Manager, Pet, Protein, Fat, Vitamin, Recipe,
    RecipeProtein, RecipeFat, RecipeVitamin
)

# Inline admin for Recipe ingredients
class RecipeProteinInline(admin.TabularInline):
    model = RecipeProtein
    extra = 1

class RecipeFatInline(admin.TabularInline):
    model = RecipeFat
    extra = 1

class RecipeVitaminInline(admin.TabularInline):
    model = RecipeVitamin
    extra = 1

# Admin configurations
@admin.register(Manager)
class ManagerAdmin(admin.ModelAdmin):
    list_display = ['user', 'employee_id']
    search_fields = ['user__username', 'employee_id']

@admin.register(Pet)
class PetAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'species', 'breed', 'age', 'weight']
    list_filter = ['species', 'age']
    search_fields = ['name', 'owner__username', 'breed']

@admin.register(Protein)
class ProteinAdmin(admin.ModelAdmin):
    list_display = ['name', 'content_per_gram', 'calories_per_gram']
    search_fields = ['name']

@admin.register(Fat)
class FatAdmin(admin.ModelAdmin):
    list_display = ['name', 'content_per_gram', 'calories_per_gram']
    search_fields = ['name']

@admin.register(Vitamin)
class VitaminAdmin(admin.ModelAdmin):
    list_display = ['name', 'content_per_gram', 'unit']
    search_fields = ['name']

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ['name', 'pet', 'preparation_time', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'pet__name']
    inlines = [RecipeProteinInline, RecipeFatInline, RecipeVitaminInline]
    
    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
