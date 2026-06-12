from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, Post


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """
    Registers the custom User model on the admin dashboard using
    Django's built-in UserAdmin (gives password hashing, permissions,
    groups, etc. out of the box).
    """
    fieldsets = UserAdmin.fieldsets
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff')


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'text', 'created_at', 'updated_at')
    list_filter = ('created_at', 'user')
    search_fields = ('text', 'user__username')
