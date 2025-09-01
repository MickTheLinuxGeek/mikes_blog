"""
Django Admin Site Configuration for Blog Backend

This module contains the main admin site configuration and customizations.
"""

from django.contrib import admin
from django.contrib.admin import AdminSite
from django.contrib.auth.models import User, Group
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin, GroupAdmin as BaseGroupAdmin
from django.utils.html import format_html


class BlogAdminSite(AdminSite):
    """
    Custom admin site for the blog application.
    """
    site_header = 'Blog Administration'
    site_title = 'Blog Admin'
    index_title = 'Welcome to Blog Administration'
    site_url = '/api/'  # Link to the API root
    
    def get_app_list(self, request, app_label=None):
        """
        Return a sorted list of all the installed apps that have been
        registered in this site.
        """
        app_dict = self._build_app_dict(request, app_label)
        
        # Sort the apps alphabetically
        app_list = sorted(app_dict.values(), key=lambda x: x['name'].lower())
        
        # Custom ordering for our apps
        app_order = ['accounts', 'blog', 'comments', 'auth']
        
        def get_app_priority(app):
            try:
                return app_order.index(app['app_label'])
            except ValueError:
                return len(app_order)
        
        app_list.sort(key=get_app_priority)
        
        return app_list


# Create custom admin site instance
admin_site = BlogAdminSite(name='blog_admin')


class CustomUserAdmin(BaseUserAdmin):
    """
    Custom User admin with additional functionality.
    """
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active', 'date_joined')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'date_joined')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    ordering = ('-date_joined',)
    
    readonly_fields = ('last_login', 'date_joined')


class CustomGroupAdmin(BaseGroupAdmin):
    """
    Custom Group admin with additional functionality.
    """
    list_display = ('name', 'get_permissions_count')
    search_fields = ('name',)
    
    def get_permissions_count(self, obj):
        """Return the number of permissions for this group."""
        return obj.permissions.count()
    get_permissions_count.short_description = 'Permissions Count'


# Register models with custom admin site
admin_site.register(User, CustomUserAdmin)
admin_site.register(Group, CustomGroupAdmin)

# Also register with default admin site for compatibility
admin.site.unregister(User)
admin.site.unregister(Group)
admin.site.register(User, CustomUserAdmin)
admin.site.register(Group, CustomGroupAdmin)

# Customize default admin site
admin.site.site_header = 'Blog Administration'
admin.site.site_title = 'Blog Admin'
admin.site.index_title = 'Welcome to Blog Administration'