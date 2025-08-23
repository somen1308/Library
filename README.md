# 📚 LibraryHub - Django Library Management System

A modern, comprehensive library management system built with Django, featuring an attractive UI and full CRUD functionality for managing books, authors, categories, and member borrowings.

![LibraryHub](https://img.shields.io/badge/Django-5.2.5-green) ![Python](https://img.shields.io/badge/Python-3.12-blue) ![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3.0-purple)

## 🌟 Features

### 📖 Book Management
- **Complete Book Catalog**: Add, edit, delete, and search books
- **Advanced Search**: Search by title, author, ISBN, or description
- **Filtering**: Filter by category and availability
- **Book Details**: Comprehensive book information with cover images
- **Related Books**: Discover more books by the same author

### 👥 User Management
- **Member Profiles**: Different membership types (Basic, Premium, Student, Senior)
- **Borrowing System**: Borrow and return books with automatic due date calculation
- **Borrowing History**: Track current and past borrowings
- **Fine Management**: Automatic overdue detection and fine calculation

### 👨‍💼 Author & Category Management
- **Author Profiles**: Biographies, book counts, nationality information
- **Category Organization**: Browse books by categories
- **Search Functionality**: Find authors and books easily

### 🎨 Beautiful UI/UX
- **Modern Design**: Bootstrap 5 with custom CSS styling
- **Responsive Layout**: Works perfectly on all devices
- **Interactive Elements**: Hover effects, smooth transitions
- **Professional Icons**: Font Awesome integration
- **Color-coded Status**: Visual indicators for availability and overdue items

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/libraryhub.git
   cd libraryhub
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**
   ```bash
   python manage.py runserver
   ```

7. **Access the application**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## 📁 Project Structure

```
library_management/
├── library/                 # Main Django app
│   ├── models.py           # Database models (Book, Author, Category, Member, Borrowing)
│   ├── views.py            # Business logic and views
│   ├── forms.py            # Form handling and validation
│   ├── admin.py            # Admin interface customization
│   └── urls.py             # URL routing
├── library_management/     # Django project settings
│   ├── settings.py         # Project configuration
│   ├── urls.py             # Main URL configuration
│   └── wsgi.py             # WSGI configuration
├── templates/              # HTML templates
│   ├── base.html           # Base template with navigation
│   └── library/            # App-specific templates
│       ├── home.html       # Homepage
│       ├── book_list.html  # Book listing page
│       ├── book_detail.html # Book details page
│       ├── author_list.html # Author listing
│       ├── category_list.html # Category listing
│       └── ...             # Other templates
├── static/                 # Static files (CSS, JS, images)
├── media/                  # User-uploaded files (book covers)
├── requirements.txt        # Python dependencies
├── manage.py              # Django management script
└── README.md              # This file
```

## 🗄️ Database Models

### Book
- Title, ISBN, description, publication date
- Author (ForeignKey), Category (ForeignKey)
- Status (available, borrowed, reserved, maintenance)
- Total copies and available copies
- Cover image upload

### Author
- Name, biography, birth date, nationality
- Related books (reverse relationship)

### Category
- Name, description
- Related books (reverse relationship)

### Member
- User (OneToOneField with Django User)
- Membership type, phone, address
- Membership number (auto-generated)

### Borrowing
- Book and Member (ForeignKeys)
- Borrowed date, due date, returned date
- Status, fine amount, notes

## 🎯 Key Features

### 🔍 Advanced Search & Filtering
- Search books by title, author, ISBN, or description
- Filter by category and availability
- Pagination for large datasets

### 📚 Borrowing System
- 14-day loan period by default
- Automatic due date calculation
- Overdue detection and fine calculation ($0.50/day)
- Return functionality with status updates

### 👤 User Authentication
- Django's built-in authentication system
- Member profiles with different membership types
- Secure borrowing and return operations

### 🖼️ Media Handling
- Book cover image uploads
- Automatic image processing with Pillow
- Organized file storage in media directory

## 🛠️ Admin Interface

The Django admin interface provides comprehensive management capabilities:

- **Book Management**: Add, edit, delete books with cover images
- **Author Management**: Manage author information and biographies
- **Category Management**: Organize books by categories
- **Member Management**: Handle library memberships
- **Borrowing Management**: Track all borrowing activities

## 🎨 UI/UX Features

### Design Elements
- **Modern Color Scheme**: Professional blue gradient theme
- **Responsive Grid**: Bootstrap 5 grid system
- **Interactive Cards**: Hover effects and smooth transitions
- **Status Badges**: Color-coded availability and status indicators
- **Professional Typography**: Inter font family for readability

### User Experience
- **Intuitive Navigation**: Clear breadcrumbs and navigation
- **Search Functionality**: Real-time search with filters
- **Mobile Responsive**: Optimized for all screen sizes
- **Loading States**: Smooth interactions and feedback

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root for sensitive settings:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Database Configuration
The project uses SQLite by default. For production, consider using PostgreSQL or MySQL.

## 🚀 Deployment

### Production Settings
1. Set `DEBUG = False` in settings.py
2. Configure `ALLOWED_HOSTS`
3. Set up a production database
4. Configure static file serving
5. Set up environment variables

### Recommended Hosting
- **Heroku**: Easy deployment with PostgreSQL
- **DigitalOcean**: VPS with Django deployment
- **AWS**: Scalable cloud hosting
- **PythonAnywhere**: Django-specific hosting

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Django**: The web framework for perfectionists with deadlines
- **Bootstrap**: The most popular CSS framework
- **Font Awesome**: The iconic font and CSS toolkit
- **Pillow**: Python Imaging Library for image processing

## 📞 Support

If you have any questions or need help with the project:

- Create an issue on GitHub
- Contact: your-email@example.com
- Documentation: [Wiki](https://github.com/yourusername/libraryhub/wiki)

---

**Made with ❤️ using Django and Bootstrap**

⭐ **Star this repository if you found it helpful!**
