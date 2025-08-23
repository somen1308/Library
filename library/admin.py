from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Category, Author, Book, Member, Borrowing

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']
    ordering = ['name']

@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name', 'nationality', 'birth_date', 'created_at']
    search_fields = ['name', 'bio', 'nationality']
    list_filter = ['nationality', 'birth_date', 'created_at']
    ordering = ['name']

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'isbn', 'status', 'available_copies', 'total_copies', 'cover_preview']
    list_filter = ['status', 'category', 'language', 'publication_date', 'created_at']
    search_fields = ['title', 'author__name', 'isbn', 'publisher']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['status']
    ordering = ['title']
    
    def cover_preview(self, obj):
        if obj.cover_image:
            return format_html('<img src="{}" style="max-height: 50px; max-width: 50px;" />', obj.cover_image.url)
        return "No cover"
    cover_preview.short_description = 'Cover'

@admin.register(Member)
class MemberAdmin(admin.ModelAdmin):
    list_display = ['user', 'membership_number', 'membership_type', 'phone', 'is_active', 'membership_start_date']
    list_filter = ['membership_type', 'is_active', 'membership_start_date', 'created_at']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'user__email', 'membership_number', 'phone']
    readonly_fields = ['membership_number', 'membership_start_date', 'created_at']
    ordering = ['user__first_name', 'user__last_name']

@admin.register(Borrowing)
class BorrowingAdmin(admin.ModelAdmin):
    list_display = ['book', 'member', 'borrowed_date', 'due_date', 'status', 'is_overdue_display', 'fine_amount']
    list_filter = ['status', 'borrowed_date', 'due_date', 'returned_date']
    search_fields = ['book__title', 'member__user__username', 'member__user__first_name', 'member__user__last_name']
    readonly_fields = ['borrowed_date', 'is_overdue_display', 'days_overdue_display']
    date_hierarchy = 'borrowed_date'
    ordering = ['-borrowed_date']
    
    def is_overdue_display(self, obj):
        if obj.is_overdue:
            return format_html('<span style="color: red; font-weight: bold;">OVERDUE</span>')
        return "On time"
    is_overdue_display.short_description = 'Overdue Status'
    
    def days_overdue_display(self, obj):
        if obj.is_overdue:
            return f"{obj.days_overdue} days"
        return "0 days"
    days_overdue_display.short_description = 'Days Overdue'
