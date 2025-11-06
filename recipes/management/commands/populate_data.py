from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from recipes.models import Protein, Fat, Vitamin

class Command(BaseCommand):
    help = 'Populate database with sample ingredients'

    def handle(self, *args, **kwargs):
        # Create sample proteins
        proteins = [
            {'name': 'Chicken Breast', 'content_per_gram': 0.31, 'calories_per_gram': 1.65},
            {'name': 'Beef (Lean)', 'content_per_gram': 0.26, 'calories_per_gram': 2.50},
            {'name': 'Salmon', 'content_per_gram': 0.25, 'calories_per_gram': 2.08},
            {'name': 'Turkey', 'content_per_gram': 0.29, 'calories_per_gram': 1.89},
            {'name': 'Eggs', 'content_per_gram': 0.13, 'calories_per_gram': 1.55},
            {'name': 'Lamb', 'content_per_gram': 0.25, 'calories_per_gram': 2.94},
        ]
        
        for protein_data in proteins:
            Protein.objects.get_or_create(**protein_data)
        
        # Create sample fats
        fats = [
            {'name': 'Fish Oil', 'content_per_gram': 1.0, 'calories_per_gram': 9.02},
            {'name': 'Olive Oil', 'content_per_gram': 1.0, 'calories_per_gram': 8.84},
            {'name': 'Coconut Oil', 'content_per_gram': 1.0, 'calories_per_gram': 8.92},
            {'name': 'Chicken Fat', 'content_per_gram': 0.99, 'calories_per_gram': 9.00},
            {'name': 'Flaxseed Oil', 'content_per_gram': 1.0, 'calories_per_gram': 8.84},
        ]
        
        for fat_data in fats:
            Fat.objects.get_or_create(**fat_data)
        
        # Create sample vitamins
        vitamins = [
            {'name': 'Vitamin A', 'content_per_gram': 0.001, 'unit': 'mg'},
            {'name': 'Vitamin D', 'content_per_gram': 0.0001, 'unit': 'mg'},
            {'name': 'Vitamin E', 'content_per_gram': 0.01, 'unit': 'mg'},
            {'name': 'Vitamin K', 'content_per_gram': 0.0001, 'unit': 'mg'},
            {'name': 'Vitamin B1 (Thiamine)', 'content_per_gram': 0.001, 'unit': 'mg'},
            {'name': 'Vitamin B2 (Riboflavin)', 'content_per_gram': 0.001, 'unit': 'mg'},
            {'name': 'Vitamin B6', 'content_per_gram': 0.001, 'unit': 'mg'},
            {'name': 'Vitamin B12', 'content_per_gram': 0.00001, 'unit': 'mg'},
            {'name': 'Vitamin C', 'content_per_gram': 0.05, 'unit': 'mg'},
        ]
        
        for vitamin_data in vitamins:
            Vitamin.objects.get_or_create(**vitamin_data)
        
        # Create a superuser if it doesn't exist
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
            self.stdout.write(self.style.SUCCESS('Created superuser: admin (password: admin123)'))
        
        self.stdout.write(self.style.SUCCESS(f'Successfully populated database with:'))
        self.stdout.write(self.style.SUCCESS(f'- {Protein.objects.count()} proteins'))
        self.stdout.write(self.style.SUCCESS(f'- {Fat.objects.count()} fats'))
        self.stdout.write(self.style.SUCCESS(f'- {Vitamin.objects.count()} vitamins'))
