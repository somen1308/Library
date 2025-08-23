from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Count
from django.core.paginator import Paginator
from django.utils import timezone
from datetime import timedelta
from .models import Book, Author, Category, Member, Borrowing
from .forms import BookSearchForm, BorrowingForm

def home(request):
    """Home page with featured books and statistics"""
    # Get featured books (most borrowed)
    featured_books = Book.objects.filter(status='available')[:6]
    
    # Get recent additions
    recent_books = Book.objects.order_by('-created_at')[:6]
    
    # Get statistics
    total_books = Book.objects.count()
    total_members = Member.objects.filter(is_active=True).count()
    total_borrowings = Borrowing.objects.filter(status='borrowed').count()
    overdue_books = Borrowing.objects.filter(status='borrowed', due_date__lt=timezone.now()).count()
    
    context = {
        'featured_books': featured_books,
        'recent_books': recent_books,
        'total_books': total_books,
        'total_members': total_members,
        'total_borrowings': total_borrowings,
        'overdue_books': overdue_books,
    }
    return render(request, 'library/home.html', context)

def book_list(request):
    """Display all books with search and filter functionality"""
    books = Book.objects.select_related('author', 'category').all()
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        books = books.filter(
            Q(title__icontains=search_query) |
            Q(author__name__icontains=search_query) |
            Q(isbn__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    # Filter by category
    category_id = request.GET.get('category')
    if category_id:
        books = books.filter(category_id=category_id)
    
    # Filter by availability
    availability = request.GET.get('availability')
    if availability == 'available':
        books = books.filter(available_copies__gt=0, status='available')
    elif availability == 'borrowed':
        books = books.filter(available_copies=0)
    
    # Pagination
    paginator = Paginator(books, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    # Get categories for filter
    categories = Category.objects.all()
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'search_query': search_query,
        'selected_category': category_id,
        'selected_availability': availability,
    }
    return render(request, 'library/book_list.html', context)

def book_detail(request, book_id):
    """Display detailed information about a specific book"""
    book = get_object_or_404(Book, id=book_id)
    borrowings = book.borrowings.filter(status='borrowed').select_related('member__user')
    
    # Check if user can borrow this book
    can_borrow = False
    if request.user.is_authenticated:
        try:
            member = request.user.member_profile
            if member.is_active and book.is_available:
                # Check if user has already borrowed this book
                existing_borrowing = Borrowing.objects.filter(
                    book=book, 
                    member=member, 
                    status='borrowed'
                ).exists()
                can_borrow = not existing_borrowing
        except Member.DoesNotExist:
            pass
    
    context = {
        'book': book,
        'borrowings': borrowings,
        'can_borrow': can_borrow,
    }
    return render(request, 'library/book_detail.html', context)

@login_required
def borrow_book(request, book_id):
    """Handle book borrowing"""
    book = get_object_or_404(Book, id=book_id)
    
    if not book.is_available:
        messages.error(request, 'This book is not available for borrowing.')
        return redirect('book_detail', book_id=book.id)
    
    try:
        member = request.user.member_profile
        if not member.is_active:
            messages.error(request, 'Your membership is not active.')
            return redirect('book_detail', book_id=book.id)
    except Member.DoesNotExist:
        messages.error(request, 'You need to be a library member to borrow books.')
        return redirect('book_detail', book_id=book.id)
    
    # Check if user has already borrowed this book
    existing_borrowing = Borrowing.objects.filter(
        book=book, 
        member=member, 
        status='borrowed'
    ).exists()
    
    if existing_borrowing:
        messages.error(request, 'You have already borrowed this book.')
        return redirect('book_detail', book_id=book.id)
    
    if request.method == 'POST':
        # Create borrowing record
        due_date = timezone.now() + timedelta(days=14)  # 2 weeks loan period
        borrowing = Borrowing.objects.create(
            book=book,
            member=member,
            due_date=due_date
        )
        
        # Update book availability
        book.available_copies -= 1
        if book.available_copies == 0:
            book.status = 'borrowed'
        book.save()
        
        messages.success(request, f'Successfully borrowed "{book.title}". Due date: {due_date.strftime("%B %d, %Y")}')
        return redirect('my_borrowings')
    
    context = {
        'book': book,
        'due_date': timezone.now() + timedelta(days=14),
    }
    return render(request, 'library/borrow_book.html', context)

@login_required
def my_borrowings(request):
    """Display user's current borrowings"""
    try:
        member = request.user.member_profile
        borrowings = Borrowing.objects.filter(member=member).select_related('book__author').order_by('-borrowed_date')
        
        # Separate current and past borrowings
        current_borrowings = borrowings.filter(status='borrowed')
        past_borrowings = borrowings.filter(status__in=['returned', 'overdue', 'lost'])
        
        context = {
            'current_borrowings': current_borrowings,
            'past_borrowings': past_borrowings,
        }
        return render(request, 'library/my_borrowings.html', context)
    except Member.DoesNotExist:
        messages.error(request, 'You need to be a library member to view borrowings.')
        return redirect('home')

@login_required
def return_book(request, borrowing_id):
    """Handle book return"""
    borrowing = get_object_or_404(Borrowing, id=borrowing_id, member__user=request.user)
    
    if borrowing.status != 'borrowed':
        messages.error(request, 'This book has already been returned or is not in borrowed status.')
        return redirect('my_borrowings')
    
    if request.method == 'POST':
        # Update borrowing status
        borrowing.status = 'returned'
        borrowing.returned_date = timezone.now()
        borrowing.save()
        
        # Update book availability
        book = borrowing.book
        book.available_copies += 1
        if book.status == 'borrowed' and book.available_copies > 0:
            book.status = 'available'
        book.save()
        
        messages.success(request, f'Successfully returned "{book.title}".')
        return redirect('my_borrowings')
    
    context = {
        'borrowing': borrowing,
    }
    return render(request, 'library/return_book.html', context)

def author_list(request):
    """Display all authors"""
    authors = Author.objects.annotate(book_count=Count('books')).order_by('name')
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        authors = authors.filter(
            Q(name__icontains=search_query) |
            Q(bio__icontains=search_query) |
            Q(nationality__icontains=search_query)
        )
    
    # Pagination
    paginator = Paginator(authors, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
    }
    return render(request, 'library/author_list.html', context)

def author_detail(request, author_id):
    """Display detailed information about a specific author"""
    author = get_object_or_404(Author, id=author_id)
    books = author.books.all()
    
    context = {
        'author': author,
        'books': books,
    }
    return render(request, 'library/author_detail.html', context)

def category_list(request):
    """Display all categories"""
    categories = Category.objects.annotate(book_count=Count('books')).order_by('name')
    
    context = {
        'categories': categories,
    }
    return render(request, 'library/category_list.html', context)

def category_detail(request, category_id):
    """Display books in a specific category"""
    category = get_object_or_404(Category, id=category_id)
    books = category.books.all()
    
    # Pagination
    paginator = Paginator(books, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'category': category,
        'page_obj': page_obj,
    }
    return render(request, 'library/category_detail.html', context)
