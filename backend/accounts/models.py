from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from PIL import Image
import os


class UserProfile(models.Model):
    """
    Extended user profile model that adds additional fields to Django's User model.
    """
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE,
        related_name='profile'
    )
    
    # Profile information
    bio = models.TextField(
        max_length=500, 
        blank=True, 
        help_text="Brief description about yourself"
    )
    
    avatar = models.ImageField(
        upload_to='avatars/',
        blank=True,
        null=True,
        help_text="Profile picture"
    )
    
    # Contact information
    website = models.URLField(
        blank=True,
        help_text="Personal website URL"
    )
    
    twitter_handle = models.CharField(
        max_length=50,
        blank=True,
        help_text="Twitter username (without @)"
    )
    
    github_username = models.CharField(
        max_length=50,
        blank=True,
        help_text="GitHub username"
    )
    
    linkedin_url = models.URLField(
        blank=True,
        help_text="LinkedIn profile URL"
    )
    
    # Location and timezone
    location = models.CharField(
        max_length=100,
        blank=True,
        help_text="City, Country"
    )
    
    timezone = models.CharField(
        max_length=50,
        default='UTC',
        help_text="User's timezone"
    )
    
    # Privacy settings
    show_email = models.BooleanField(
        default=False,
        help_text="Make email address public"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.user.username}'s Profile"
    
    def get_absolute_url(self):
        return reverse('user_profile', kwargs={'username': self.user.username})
    
    def get_full_name(self):
        """Return the user's full name or username if no full name is set."""
        full_name = f"{self.user.first_name} {self.user.last_name}".strip()
        return full_name if full_name else self.user.username
    
    def get_avatar_url(self):
        """Return the avatar URL or a default avatar."""
        if self.avatar and hasattr(self.avatar, 'url'):
            return self.avatar.url
        return '/static/images/default-avatar.png'
    
    def save(self, *args, **kwargs):
        """Override save to resize avatar images."""
        super().save(*args, **kwargs)
        
        if self.avatar:
            img = Image.open(self.avatar.path)
            if img.height > 300 or img.width > 300:
                output_size = (300, 300)
                img.thumbnail(output_size)
                img.save(self.avatar.path)


# Signal to create UserProfile when User is created
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Create a UserProfile when a new User is created."""
    if created:
        UserProfile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """Save the UserProfile when the User is saved."""
    if hasattr(instance, 'profile'):
        instance.profile.save()
