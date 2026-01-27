# WatchMate - Django REST Framework API

A comprehensive Django REST Framework project for managing a watchlist of movies/shows across different streaming platforms. This project demonstrates best practices in building scalable REST APIs with authentication, permissions, throttling, filtering, and pagination.

## 📋 Project Overview

**WatchMate** is a complete REST API backend application that allows users to:
- Manage a personal watchlist of movies and TV shows
- Track streaming platforms and their content
- Write and rate reviews for content
- Filter and search through watchlist items
- Access authenticated endpoints with JWT tokens

## 🎯 Features

- **User Authentication**: JWT-based authentication with Simple JWT
- **Watchlist Management**: Create, read, update, and delete watchlist items
- **Streaming Platforms**: Manage different streaming platforms (Netflix, Amazon Prime, etc.)
- **Review System**: Users can write reviews and rate content (1-5 stars)
- **Permissions**: 
  - Admin-only content modification
  - User-only review editing
  - Read-only access for anonymous users
- **Throttling**: Rate limiting for API endpoints to prevent abuse
- **Filtering & Search**: Filter watchlists by platform and search by title
- **Pagination**: Organized review listing with pagination
- **User Profiles**: Extended user management with custom user app

## 🏗️ Project Structure

```
watchmate/
├── watchmate/              # Main project settings
│   ├── settings.py        # Django configuration
│   ├── urls.py            # Main URL routing
│   ├── wsgi.py            # WSGI configuration
│   └── asgi.py            # ASGI configuration
├── watchlist_app/         # Main watchlist application
│   ├── models.py          # Database models (WatchList, StreamPlatform, Review)
│   ├── admin.py           # Django admin configuration
│   ├── api/
│   │   ├── views.py       # API viewsets and views
│   │   ├── serializers.py # DRF serializers
│   │   ├── urls.py        # API URL routing
│   │   ├── permissions.py # Custom permission classes
│   │   ├── throttling.py  # Custom throttle classes
│   │   └── pagination.py  # Custom pagination classes
│   └── migrations/        # Database migrations
├── user_app/              # User management application
│   └── api/               # User-related API endpoints
├── manage.py              # Django management script
└── db.sqlite3             # SQLite database
```

## 📦 Dependencies

- **Django**: 6.0.1 - Web framework
- **Django REST Framework**: 3.16.1 - REST API toolkit
- **Simple JWT**: 5.5.1 - JWT authentication
- **django-filter**: 25.2 - Advanced filtering
- **PyJWT**: 2.10.1 - JWT library
- **sqlparse**: 0.5.5 - SQL parsing

See [requirements.txt](requirements.txt) for complete list of dependencies.

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip or conda

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/abduIIahKhaIid/Django-Rest-Framework-Practice.git
cd Django-Rest-Framework-Practice
```

2. **Create and activate virtual environment**
```bash
python -m venv menv
source menv/bin/activate  # On Windows: menv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run migrations**
```bash
cd watchmate
python manage.py migrate
```

5. **Create superuser (admin account)**
```bash
python manage.py createsuperuser
```

6. **Start development server**
```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/`

## 📚 API Endpoints

### Stream Platforms
- `GET /api/platforms/` - List all streaming platforms
- `POST /api/platforms/` - Create a new platform (Admin only)
- `GET /api/platforms/<id>/` - Get platform details
- `PUT /api/platforms/<id>/` - Update platform (Admin only)
- `DELETE /api/platforms/<id>/` - Delete platform (Admin only)

### Watchlist
- `GET /api/watchlist/` - List all watchlist items
- `POST /api/watchlist/` - Add item to watchlist (Authenticated)
- `GET /api/watchlist/<id>/` - Get watchlist item details
- `PUT /api/watchlist/<id>/` - Update watchlist item (Admin only)
- `DELETE /api/watchlist/<id>/` - Delete from watchlist (Admin only)

### Reviews
- `GET /api/reviews/` - List all reviews (Paginated)
- `POST /api/reviews/` - Create a new review (Authenticated, Rate limited)
- `GET /api/reviews/<id>/` - Get review details
- `PUT /api/reviews/<id>/` - Update review (Own review or Admin)
- `DELETE /api/reviews/<id>/` - Delete review (Own review or Admin)
- `GET /api/user-reviews/?username=<username>` - Get reviews by specific user

### User Endpoints
- User registration and authentication endpoints in `user_app`

## 🔐 Authentication

The API uses **JWT (JSON Web Tokens)** for authentication via Simple JWT.

### Getting a Token
```bash
POST /api-token-auth/
{
    "username": "your_username",
    "password": "your_password"
}
```

### Using the Token
Include the token in the `Authorization` header:
```
Authorization: Bearer <your_token>
```

## ⚙️ Key Features Explained

### Permissions
- **IsAdminOrReadOnly**: Only admins can modify; everyone can read
- **ReviewUserOrReadOnly**: Only review author or admin can modify
- **IsAuthenticated**: Only authenticated users can access

### Throttling
- **ReviewCreateThrottle**: Rate limit for creating reviews
- **ReviewListThrottle**: Rate limit for listing reviews
- Prevents abuse and ensures fair API usage

### Filtering & Pagination
- Filter watchlists by streaming platform
- Search by title
- Paginated review listings for better performance

## 🧪 Testing

```bash
# Run tests
python manage.py test

# Run tests with verbose output
python manage.py test --verbosity=2
```

## 📝 Database Models

### WatchList
- title (CharField)
- description (CharField)
- platform (ForeignKey to StreamPlatform)
- active (BooleanField)
- avg_rating (FloatField)
- number_rating (IntegerField)
- created_at (DateTimeField)

### StreamPlatform
- name (CharField)
- about (CharField)
- website (URLField)

### Review
- review_user (ForeignKey to User)
- rating (PositiveIntegerField, 1-5)
- description (CharField)
- watchlist (ForeignKey to WatchList)
- active (BooleanField)
- created_at (DateTimeField)
- updated_at (DateTimeField)

## 🔄 Django Admin

Access the Django admin panel at `http://127.0.0.1:8000/admin/` with your superuser credentials to manage:
- Users
- WatchList items
- Streaming Platforms
- Reviews

## 📌 Configuration

Edit `watchmate/settings.py` for:
- Database configuration
- Installed apps
- REST Framework settings
- JWT authentication settings
- Throttle rates
- Pagination settings

## 🐛 Troubleshooting

**Port 8000 already in use?**
```bash
python manage.py runserver 8001
```

**Database errors?**
```bash
python manage.py migrate --run-syncdb
```

**Clear pycache?**
```bash
find . -type d -name __pycache__ -exec rm -r {} +
```

## 📖 Learning Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Simple JWT Documentation](https://django-rest-framework-simplejwt.readthedocs.io/)
- [django-filter Documentation](https://django-filter.readthedocs.io/)

## 🤝 Contributing

Feel free to fork this repository and submit pull requests for any improvements.

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

**Abdullahi (abduIIahKhaIid)**

## 📞 Support

For issues and questions, please create an issue on GitHub.

---

**Happy Coding!** 🚀
