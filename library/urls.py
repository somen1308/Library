from django.urls import path
from . import views

app_name = 'library'

urlpatterns = [
    # Home and main pages
    path('', views.home, name='home'),
    
    # Book related URLs
    path('books/', views.book_list, name='book_list'),
    path('books/<int:book_id>/', views.book_detail, name='book_detail'),
    path('books/<int:book_id>/borrow/', views.borrow_book, name='borrow_book'),
    
    # Author related URLs
    path('authors/', views.author_list, name='author_list'),
    path('authors/<int:author_id>/', views.author_detail, name='author_detail'),
    
    # Category related URLs
    path('categories/', views.category_list, name='category_list'),
    path('categories/<int:category_id>/', views.category_detail, name='category_detail'),
    
    # User borrowing management
    path('my-borrowings/', views.my_borrowings, name='my_borrowings'),
    path('return/<int:borrowing_id>/', views.return_book, name='return_book'),
]
