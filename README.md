# Pet Recipe Recommendation System

A Django-based web application for managing pet profiles and providing personalized recipe recommendations based on nutritional needs.

## Features

- User authentication and registration
- Pet profile management (add, edit, delete pets)
- Recipe management with detailed nutritional information
- Ingredient tracking (proteins, fats, vitamins)
- HTMX-powered search functionality
- Django Admin interface for content management
- Responsive Bootstrap UI

## Tech Stack

- Django 5.2.7
- SQLite database
- Django Templates
- HTMX for dynamic updates
- Bootstrap 5 for styling
- Django Admin for management

## Installation

1. Make sure you have Python installed (3.8 or higher)

2. Install Django:
```bash
pip install django --break-system-packages
```

3. Navigate to the project directory:
```bash
cd pet_recipe_system
```

4. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Populate sample data:
```bash
python manage.py populate_data
```

6. Run the development server:
```bash
python manage.py runserver
```

7. Access the application at: http://localhost:8000

## Default Credentials

- **Admin User**: admin / admin123
- Access admin panel at: http://localhost:8000/admin

## Usage

### For Regular Users:
1. Register a new account or login
2. Add your pets with their details (species, breed, age, weight)
3. View recipe recommendations for each pet
4. Search for recipes using the dynamic search feature
5. View detailed nutritional information for each recipe

### For Administrators:
1. Login to Django Admin
2. Manage users, pets, and recipes
3. Add new ingredients (proteins, fats, vitamins)
4. Create custom recipes for specific pets
5. Manage recipe-ingredient relationships

## Project Structure

```
pet_recipe_system/
├── pet_recipe_system/      # Main project directory
│   ├── settings.py        # Django settings
│   ├── urls.py           # Main URL configuration
│   └── wsgi.py
├── recipes/              # Main app
│   ├── models.py        # Database models
│   ├── views.py         # View functions
│   ├── admin.py         # Admin configurations
│   ├── urls.py          # App URLs
│   ├── templates/       # HTML templates
│   └── management/      # Custom commands
└── manage.py
```

## Models

- **User**: Django's built-in User model
- **Manager**: Staff users with additional privileges
- **Pet**: Pet profiles with species, breed, age, weight
- **Recipe**: Meal recipes linked to specific pets
- **Protein/Fat/Vitamin**: Ingredient types with nutritional values
- **RecipeProtein/RecipeFat/RecipeVitamin**: Many-to-many relationships

## Key Features Explained

### Pet Management
- Create detailed profiles for multiple pets
- Track important information like species, breed, age, and weight
- Calculate recommended daily calories based on pet attributes

### Recipe System
- Recipes are created by administrators for specific pets
- Each recipe includes preparation time and detailed ingredients
- Automatic calorie calculation based on ingredients
- Active/inactive status for recipe management

### Nutritional Tracking
- Proteins tracked with content per gram and calories
- Fats tracked with content per gram and calories
- Vitamins tracked with precise measurements
- Complete nutritional breakdown for each recipe

### HTMX Integration
- Real-time recipe search without page refresh
- Dynamic content updates for better user experience
- Responsive search that triggers on user input

## Future Enhancements

- Recipe recommendation algorithm based on pet characteristics
- Meal planning calendar
- Shopping list generation
- Nutritional reports and analytics
- Mobile app integration
- Veterinarian consultation features

## License

This project is developed as part of COMP5111 coursework.
