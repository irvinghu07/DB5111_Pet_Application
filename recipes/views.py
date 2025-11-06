from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.db.models import Q, Count, Avg
from django.http import HttpResponse
from .models import Pet, Recipe, Protein, Fat, Vitamin, RecipeProtein, RecipeFat, RecipeVitamin
from django.forms import ModelForm
from django import forms

# Forms
class PetForm(ModelForm):
    class Meta:
        model = Pet
        fields = ['name', 'species', 'breed', 'age', 'weight']
        widgets = {
            'species': forms.Select(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'breed': forms.TextInput(attrs={'class': 'form-control'}),
            'age': forms.NumberInput(attrs={'class': 'form-control'}),
            'weight': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class RecipeSearchForm(forms.Form):
    search = forms.CharField(required=False, widget=forms.TextInput(
        attrs={'class': 'form-control', 'placeholder': 'Search recipes...'}
    ))

# Views
def home(request):
    """Home page showing general information"""
    return render(request, 'recipes/home.html')

def register(request):
    """User registration view"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'recipes/register.html', {'form': form})

@login_required
def dashboard(request):
    """User dashboard showing their pets"""
    pets = Pet.objects.filter(owner=request.user)
    return render(request, 'recipes/dashboard.html', {'pets': pets})

@login_required
def pet_list(request):
    """List all pets for the current user"""
    pets = Pet.objects.filter(owner=request.user)
    return render(request, 'recipes/pet_list.html', {'pets': pets})

@login_required
def pet_detail(request, pk):
    """Show pet details and its recipes"""
    pet = get_object_or_404(Pet, pk=pk, owner=request.user)
    recipes = pet.recipes.filter(is_active=True)
    
    # Calculate recommended daily calories based on pet weight
    # This is a simplified calculation - in real app, would be more sophisticated
    if pet.species == 'dog':
        daily_calories = float(pet.weight) * 30
    elif pet.species == 'cat':
        daily_calories = float(pet.weight) * 25
    else:
        daily_calories = float(pet.weight) * 20
    
    return render(request, 'recipes/pet_detail.html', {
        'pet': pet,
        'recipes': recipes,
        'daily_calories': daily_calories
    })

@login_required
def add_pet(request):
    """Add a new pet"""
    if request.method == 'POST':
        form = PetForm(request.POST)
        if form.is_valid():
            pet = form.save(commit=False)
            pet.owner = request.user
            pet.save()
            messages.success(request, f'{pet.name} has been added!')
            return redirect('pet_detail', pk=pet.pk)
    else:
        form = PetForm()
    return render(request, 'recipes/pet_form.html', {'form': form, 'title': 'Add New Pet'})

@login_required
def edit_pet(request, pk):
    """Edit existing pet"""
    pet = get_object_or_404(Pet, pk=pk, owner=request.user)
    if request.method == 'POST':
        form = PetForm(request.POST, instance=pet)
        if form.is_valid():
            form.save()
            messages.success(request, f'{pet.name} has been updated!')
            return redirect('pet_detail', pk=pet.pk)
    else:
        form = PetForm(instance=pet)
    return render(request, 'recipes/pet_form.html', {'form': form, 'title': 'Edit Pet'})

@login_required
def delete_pet(request, pk):
    """Delete pet (with confirmation)"""
    pet = get_object_or_404(Pet, pk=pk, owner=request.user)
    if request.method == 'POST':
        pet.delete()
        messages.success(request, f'{pet.name} has been deleted.')
        return redirect('pet_list')
    return render(request, 'recipes/pet_confirm_delete.html', {'pet': pet})

@login_required
def recipe_detail(request, pk):
    """Show detailed recipe information"""
    recipe = get_object_or_404(Recipe, pk=pk, pet__owner=request.user)
    
    # Get all ingredients
    proteins = RecipeProtein.objects.filter(recipe=recipe)
    fats = RecipeFat.objects.filter(recipe=recipe)
    vitamins = RecipeVitamin.objects.filter(recipe=recipe)
    
    total_calories = recipe.calculate_total_calories()
    
    return render(request, 'recipes/recipe_detail.html', {
        'recipe': recipe,
        'proteins': proteins,
        'fats': fats,
        'vitamins': vitamins,
        'total_calories': total_calories
    })

@login_required
def recommend_recipes(request, pet_id):
    """Generate recipe recommendations for a pet"""
    pet = get_object_or_404(Pet, pk=pet_id, owner=request.user)
    
    # Simple recommendation logic based on pet attributes
    # In a real app, this would be more sophisticated
    existing_recipe_count = pet.recipes.filter(is_active=True).count()
    
    if existing_recipe_count > 0:
        recipes = pet.recipes.filter(is_active=True)
    else:
        # Create sample recipes if none exist
        # This is just for demonstration - in real app, would have better logic
        messages.info(request, "No recipes found. Contact admin to create recipes for your pet.")
        recipes = []
    
    return render(request, 'recipes/recommend_recipes.html', {
        'pet': pet,
        'recipes': recipes
    })

def recipe_search(request):
    """Search recipes using HTMX"""
    form = RecipeSearchForm(request.GET)
    recipes = Recipe.objects.none()
    
    if request.user.is_authenticated:
        recipes = Recipe.objects.filter(
            pet__owner=request.user,
            is_active=True
        )
        
        if form.is_valid() and form.cleaned_data['search']:
            search_term = form.cleaned_data['search']
            recipes = recipes.filter(
                Q(name__icontains=search_term) |
                Q(description__icontains=search_term)
            )
    
    # If HTMX request, return partial template
    if request.headers.get('HX-Request'):
        return render(request, 'recipes/partials/recipe_list.html', {'recipes': recipes})
    
    return render(request, 'recipes/recipe_search.html', {
        'form': form,
        'recipes': recipes
    })

def ingredient_list(request):
    """List all available ingredients"""
    proteins = Protein.objects.all()
    fats = Fat.objects.all()
    vitamins = Vitamin.objects.all()
    
    return render(request, 'recipes/ingredient_list.html', {
        'proteins': proteins,
        'fats': fats,
        'vitamins': vitamins
    })
