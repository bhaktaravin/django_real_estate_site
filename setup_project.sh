#!/bin/bash

# Real Estate Platform Setup Script

echo "🏠 Setting up Real Estate Platform..."

# Create virtual environment
echo "📦 Creating virtual environment..."
python -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create Django project
echo "🚀 Creating Django project..."
django-admin startproject realestate_platform .

# Create apps
echo "📱 Creating Django apps..."
cd realestate_platform || exit
python manage.py startapp accounts
python manage.py startapp properties
python manage.py startapp core
python manage.py startapp dashboard

# Create directories
echo "📁 Creating project directories..."
mkdir -p static/css static/js static/images
mkdir -p media/properties media/avatars
mkdir -p templates/accounts templates/properties templates/core templates/dashboard
mkdir -p templates/includes

# Database setup
echo "🗄️ Setting up database..."
python manage.py makemigrations
python manage.py migrate

# Create superuser
echo "👤 Creating superuser..."
echo "You'll need to create a superuser account:"
python manage.py createsuperuser

echo "✅ Real Estate Platform setup complete!"
echo ""
echo "🎯 Next steps:"
echo "1. Move the model files to their respective apps"
echo "2. Update settings.py with app configurations"
echo "3. Create templates and static files"
echo "4. Run: python manage.py runserver"
echo ""
echo "📁 Project structure created:"
echo "├── realestate_platform/"
echo "├── accounts/"
echo "├── properties/"
echo "├── core/"
echo "├── dashboard/"
echo "├── static/"
echo "├── media/"
echo "└── templates/"
