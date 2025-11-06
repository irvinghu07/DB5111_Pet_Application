from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

# Strong Entities

class Manager(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    employee_id = models.CharField(max_length=20, unique=True)
    
    def __str__(self):
        return f"Manager: {self.user.username}"

class Pet(models.Model):
    SPECIES_CHOICES = [
        ('dog', 'Dog'),
        ('cat', 'Cat'),
        ('rabbit', 'Rabbit'),
        ('bird', 'Bird'),
    ]
    
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pets')
    name = models.CharField(max_length=100)
    species = models.CharField(max_length=20, choices=SPECIES_CHOICES)
    breed = models.CharField(max_length=100)
    age = models.IntegerField(validators=[MinValueValidator(0)])
    weight = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0.1)])
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.species})"

class Protein(models.Model):
    name = models.CharField(max_length=100, unique=True)
    content_per_gram = models.DecimalField(max_digits=5, decimal_places=2)
    calories_per_gram = models.DecimalField(max_digits=5, decimal_places=2)
    
    def __str__(self):
        return self.name

class Fat(models.Model):
    name = models.CharField(max_length=100, unique=True)
    content_per_gram = models.DecimalField(max_digits=5, decimal_places=2)
    calories_per_gram = models.DecimalField(max_digits=5, decimal_places=2)
    
    def __str__(self):
        return self.name

class Vitamin(models.Model):
    name = models.CharField(max_length=100, unique=True)
    content_per_gram = models.DecimalField(max_digits=8, decimal_places=4)  # Vitamins often in small amounts
    unit = models.CharField(max_length=20, default='mg')
    
    def __str__(self):
        return f"{self.name} ({self.unit})"

# Weak Entity - Recipe depends on Pet
class Recipe(models.Model):
    pet = models.ForeignKey(Pet, on_delete=models.CASCADE, related_name='recipes')
    name = models.CharField(max_length=200)
    description = models.TextField()
    preparation_time = models.IntegerField(help_text="Time in minutes")
    proteins = models.ManyToManyField(Protein, through='RecipeProtein')
    fats = models.ManyToManyField(Fat, through='RecipeFat')
    vitamins = models.ManyToManyField(Vitamin, through='RecipeVitamin')
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} for {self.pet.name}"
    
    def calculate_total_calories(self):
        """Calculate total calories from proteins and fats"""
        protein_calories = sum(
            rp.amount_grams * rp.protein.calories_per_gram 
            for rp in self.recipeprotein_set.all()
        )
        fat_calories = sum(
            rf.amount_grams * rf.fat.calories_per_gram 
            for rf in self.recipefat_set.all()
        )
        return protein_calories + fat_calories

# Intermediate tables for Many-to-Many relationships
class RecipeProtein(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    protein = models.ForeignKey(Protein, on_delete=models.CASCADE)
    amount_grams = models.DecimalField(max_digits=6, decimal_places=2)
    
    class Meta:
        unique_together = ['recipe', 'protein']

class RecipeFat(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    fat = models.ForeignKey(Fat, on_delete=models.CASCADE)
    amount_grams = models.DecimalField(max_digits=6, decimal_places=2)
    
    class Meta:
        unique_together = ['recipe', 'fat']

class RecipeVitamin(models.Model):
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE)
    vitamin = models.ForeignKey(Vitamin, on_delete=models.CASCADE)
    amount_mg = models.DecimalField(max_digits=8, decimal_places=4)
    
    class Meta:
        unique_together = ['recipe', 'vitamin']
