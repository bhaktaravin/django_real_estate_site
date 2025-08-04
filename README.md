# 🏠 Real Estate Platform

A comprehensive Django-based real estate listing platform where users can search properties, save favorites, and agents can manage listings.

## 🚀 Features

### Core Features
- **Property Listings**: Detailed property information with multiple images
- **Advanced Search**: Filter by location, price, type, bedrooms, bathrooms, square footage
- **User Authentication**: Separate roles for buyers, sellers, and agents
- **Favorites System**: Save and manage favorite properties
- **Property Management**: Agents can create, edit, and manage listings
- **Inquiry System**: Contact forms for property inquiries
- **Responsive Design**: Mobile-friendly interface

### Advanced Features
- **Interactive Maps**: Property locations with Leaflet.js
- **Image Galleries**: Multiple property photos with main image selection
- **Property Analytics**: View counts and engagement metrics
- **Email Notifications**: Automated inquiry notifications
- **RESTful API**: Django REST Framework for mobile apps
- **Admin Dashboard**: Comprehensive property and user management

## 🛠️ Technology Stack

- **Backend**: Django 4.2+, Django REST Framework
- **Database**: SQLite (dev) / PostgreSQL (prod)
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Maps**: Leaflet.js
- **Image Processing**: Pillow
- **Authentication**: Django's built-in auth system
- **Forms**: Django Crispy Forms with Bootstrap 5

## 📁 Project Structure

```
realestate_platform/
├── realestate_platform/          # Main project settings
├── accounts/                     # User management app
│   ├── models.py                # Custom User and UserProfile models
│   ├── views.py                 # Authentication views
│   ├── forms.py                 # User registration forms
│   └── templates/accounts/      # Auth templates
├── properties/                   # Property management app
│   ├── models.py                # Property, PropertyImage, Favorite models
│   ├── views.py                 # Property CRUD views
│   ├── forms.py                 # Property search and creation forms
│   └── templates/properties/    # Property templates
├── core/                        # Common utilities
├── dashboard/                   # Admin/agent dashboard
├── static/                      # CSS, JS, images
├── media/                       # User uploaded files
├── templates/                   # Base templates
└── requirements.txt             # Python dependencies
```

## 🔧 Installation & Setup

### Prerequisites
- Python 3.8+
- pip
- virtualenv (recommended)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd realestate_platform
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run setup script** (if available)
   ```bash
   chmod +x setup_project.sh
   ./setup_project.sh
   ```

### Manual Setup

1. **Create Django project**
   ```bash
   django-admin startproject realestate_platform .
   ```

2. **Create apps**
   ```bash
   python manage.py startapp accounts
   python manage.py startapp properties
   python manage.py startapp core
   python manage.py startapp dashboard
   ```

3. **Update settings.py**
   - Add apps to `INSTALLED_APPS`
   - Configure database
   - Set up static/media files
   - Add custom user model

4. **Create and apply migrations**
   ```bash
   python manage.py makemigrations accounts
   python manage.py makemigrations properties
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect static files**
   ```bash
   python manage.py collectstatic
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

## 📊 Database Models

### User Management
- **User**: Extended Django user with email authentication
- **UserProfile**: Additional profile information and user types

### Property Management
- **Property**: Main property model with all listing details
- **PropertyImage**: Multiple images per property
- **Favorite**: User favorites/watchlist
- **PropertyInquiry**: Contact form submissions

## 🎨 Frontend Components

### Templates
- **Base Layout**: Responsive navigation and footer
- **Property List**: Grid view with filtering
- **Property Detail**: Detailed view with image gallery
- **Search Form**: Advanced property search
- **User Dashboard**: Manage listings and favorites

### Static Files
- **CSS**: Custom styles with Bootstrap 5
- **JavaScript**: Interactive features and AJAX
- **Images**: Placeholder images and icons

## 🔒 User Roles & Permissions

- **Buyer**: Search properties, save favorites, submit inquiries
- **Seller**: Create and manage property listings
- **Agent**: Full property management, view inquiries
- **Admin**: Full system access and user management

## 📱 API Endpoints

```
GET    /api/properties/          # List properties
GET    /api/properties/{id}/     # Property detail
POST   /api/properties/          # Create property (authenticated)
PUT    /api/properties/{id}/     # Update property (owner only)
DELETE /api/properties/{id}/     # Delete property (owner only)
POST   /api/favorites/           # Add to favorites
GET    /api/user/favorites/      # User's favorites
```

## 🚀 Deployment

### Environment Variables
```bash
SECRET_KEY=your-secret-key
DEBUG=False
DATABASE_URL=postgresql://user:pass@localhost/dbname
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Production Setup
1. Configure PostgreSQL database
2. Set up static file serving (WhiteNoise or CDN)
3. Configure email backend
4. Set up SSL certificates
5. Use environment variables for sensitive data

## 🧪 Testing

```bash
# Run tests
python manage.py test

# Run with coverage
coverage run --source='.' manage.py test
coverage report
coverage html
```

## 📈 Performance Optimization

- **Database**: Indexes on search fields, select_related/prefetch_related
- **Images**: Optimize and resize uploaded images
- **Caching**: Cache property listings and search results
- **CDN**: Serve static files from CDN in production

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🎯 Portfolio Highlights

This project demonstrates:
- **Full-stack development** with Django
- **Database design** with complex relationships
- **User authentication** and role-based permissions
- **RESTful API** development
- **Responsive web design** with Bootstrap
- **Search and filtering** implementation
- **File upload** and image handling
- **Email integration** for notifications
- **Production-ready** deployment configuration

Perfect for showcasing modern web development skills in your portfolio! 🏆
# django_real_estate_site
