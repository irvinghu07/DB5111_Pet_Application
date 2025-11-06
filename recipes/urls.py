from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Authentication
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='recipes/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Pet management
    path('pets/', views.pet_list, name='pet_list'),
    path('pets/add/', views.add_pet, name='add_pet'),
    path('pets/<int:pk>/', views.pet_detail, name='pet_detail'),
    path('pets/<int:pk>/edit/', views.edit_pet, name='edit_pet'),
    path('pets/<int:pk>/delete/', views.delete_pet, name='delete_pet'),
    
    # Recipe views
    path('recipes/<int:pk>/', views.recipe_detail, name='recipe_detail'),
    path('pets/<int:pet_id>/recommend/', views.recommend_recipes, name='recommend_recipes'),
    path('recipes/search/', views.recipe_search, name='recipe_search'),
    
    # Ingredients
    path('ingredients/', views.ingredient_list, name='ingredient_list'),
]
