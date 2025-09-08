from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from django.utils.html import format_html
from .models import UserProfile


class UserProfileInline(admin.StackedInline):
    """Inline admin for UserProfile to be displayed with User admin."""
    model = UserProfile
    can_delete = False
    verbose_name_plural = 'Profile'
    fields = (
        'bio', 'avatar', 'website', 'twitter_handle', 
        'github_username', 'linkedin_url', 'location', 
        'timezone', 'show_email'
    )


class UserAdmin(BaseUserAdmin):
    """Extended User admin with UserProfile inline."""
    inlines = (UserProfileInline,)
    list_display = (
        'username', 'email', 'first_name', 'last_name', 
        'is_staff', 'is_active', 'date_joined', 'get_profile_info'
    )
    list_filter = BaseUserAdmin.list_filter + ('profile__created_at',)
    
    def get_profile_info(self, obj):
        """Display profile information in the user list."""
        if hasattr(obj, 'profile'):
            profile = obj.profile
            info = []
            if profile.location:
                info.append(f"📍 {profile.location}")
            if profile.website:
                info.append("🌐 Website")
            if profile.twitter_handle:
                info.append("🐦 Twitter")
            if profile.github_username:
                info.append("💻 GitHub")
            return " | ".join(info) if info else "No profile info"
        return "No profile"
    
    get_profile_info.short_description = 'Profile Info'


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """Admin interface for UserProfile model."""
    list_display = (
        'user', 'get_full_name', 'location', 'website', 
        'has_avatar', 'show_email', 'created_at'
    )
    list_filter = (
        'show_email', 'timezone', 'created_at', 'updated_at'
    )
    search_fields = (
        'user__username', 'user__email', 'user__first_name', 
        'user__last_name', 'bio', 'location'
    )
    readonly_fields = ('created_at', 'updated_at', 'get_avatar_preview')
    
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'bio')
        }),
        ('Avatar', {
            'fields': ('avatar', 'get_avatar_preview'),
            'classes': ('collapse',)
        }),
        ('Contact Information', {
            'fields': (
                'website', 'twitter_handle', 'github_username', 'linkedin_url'
            ),
            'classes': ('collapse',)
        }),
        ('Location & Settings', {
            'fields': ('location', 'timezone', 'show_email'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_full_name(self, obj):
        """Display user's full name."""
        return obj.get_full_name()
    get_full_name.short_description = 'Full Name'
    
    def has_avatar(self, obj):
        """Check if user has an avatar."""
        return bool(obj.avatar)
    has_avatar.boolean = True
    has_avatar.short_description = 'Has Avatar'
    
    def get_avatar_preview(self, obj):
        """Display avatar preview in admin."""
        if obj.avatar:
            return format_html(
                '<img src="{}" style="max-width: 100px; max-height: 100px;" />',
                obj.avatar.url
            )
        return "No avatar"
    get_avatar_preview.short_description = 'Avatar Preview'


# Unregister the default User admin and register our custom one
admin.site.unregister(User)
admin.site.register(User, UserAdmin)
