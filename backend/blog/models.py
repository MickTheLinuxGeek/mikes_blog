from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.text import slugify
from django.utils import timezone
from django.core.validators import MinLengthValidator
import re


class Category(models.Model):
    """
    Category model with hierarchical support for organizing blog posts.
    """
    name = models.CharField(
        max_length=100,
        unique=True,
        help_text="Category name"
    )
    
    slug = models.SlugField(
        max_length=100,
        unique=True,
        help_text="URL-friendly version of the name"
    )
    
    description = models.TextField(
        blank=True,
        help_text="Category description"
    )
    
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='children',
        help_text="Parent category for hierarchical structure"
    )
    
    # SEO fields
    meta_description = models.CharField(
        max_length=160,
        blank=True,
        help_text="Meta description for SEO"
    )
    
    # Display settings
    color = models.CharField(
        max_length=7,
        default='#007bff',
        help_text="Hex color code for category display"
    )
    
    icon = models.CharField(
        max_length=50,
        blank=True,
        help_text="Icon class name (e.g., 'fas fa-code')"
    )
    
    # Ordering and visibility
    order = models.PositiveIntegerField(
        default=0,
        help_text="Order for displaying categories"
    )
    
    is_active = models.BooleanField(
        default=True,
        help_text="Whether this category is active"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Category"
        verbose_name_plural = "Categories"
        ordering = ['order', 'name']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['parent', 'is_active']),
            models.Index(fields=['order', 'name']),
            models.Index(fields=['is_active', 'created_at']),
        ]
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('category_detail', kwargs={'slug': self.slug})
    
    def get_full_path(self):
        """Return the full hierarchical path of the category."""
        if self.parent:
            return f"{self.parent.get_full_path()} > {self.name}"
        return self.name
    
    def get_post_count(self):
        """Return the number of published posts in this category."""
        return self.posts.filter(status='published').count()


class Tag(models.Model):
    """
    Tag model for labeling and organizing blog posts.
    """
    name = models.CharField(
        max_length=50,
        unique=True,
        help_text="Tag name"
    )
    
    slug = models.SlugField(
        max_length=50,
        unique=True,
        help_text="URL-friendly version of the name"
    )
    
    description = models.TextField(
        blank=True,
        help_text="Tag description"
    )
    
    # SEO fields
    meta_description = models.CharField(
        max_length=160,
        blank=True,
        help_text="Meta description for SEO"
    )
    
    # Display settings
    color = models.CharField(
        max_length=7,
        default='#6c757d',
        help_text="Hex color code for tag display"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Tag"
        verbose_name_plural = "Tags"
        ordering = ['name']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['name']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('tag_detail', kwargs={'slug': self.slug})
    
    def get_post_count(self):
        """Return the number of published posts with this tag."""
        return self.posts.filter(status='published').count()


class BlogPost(models.Model):
    """
    Main blog post model with all required fields for a modern blog.
    """
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    ]
    
    # Basic fields
    title = models.CharField(
        max_length=200,
        validators=[MinLengthValidator(5)],
        help_text="Post title"
    )
    
    slug = models.SlugField(
        max_length=200,
        unique=True,
        help_text="URL-friendly version of the title"
    )
    
    excerpt = models.TextField(
        max_length=300,
        blank=True,
        help_text="Brief summary of the post"
    )
    
    content = models.TextField(
        validators=[MinLengthValidator(50)],
        help_text="Main content of the post"
    )
    
    # Author and relationships
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts',
        help_text="Post author"
    )
    
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='posts',
        help_text="Post category"
    )
    
    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name='posts',
        help_text="Post tags"
    )
    
    # Featured image
    featured_image = models.ImageField(
        upload_to='blog/featured/',
        blank=True,
        null=True,
        help_text="Featured image for the post"
    )
    
    featured_image_alt = models.CharField(
        max_length=200,
        blank=True,
        help_text="Alt text for featured image"
    )
    
    # Status and publishing
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='draft',
        help_text="Post status"
    )
    
    is_featured = models.BooleanField(
        default=False,
        help_text="Mark as featured post"
    )
    
    allow_comments = models.BooleanField(
        default=True,
        help_text="Allow comments on this post"
    )
    
    # SEO fields
    meta_description = models.CharField(
        max_length=160,
        blank=True,
        help_text="Meta description for SEO"
    )
    
    meta_keywords = models.CharField(
        max_length=200,
        blank=True,
        help_text="Meta keywords for SEO (comma-separated)"
    )
    
    # Analytics and engagement
    view_count = models.PositiveIntegerField(
        default=0,
        help_text="Number of views"
    )
    
    reading_time = models.PositiveIntegerField(
        default=0,
        help_text="Estimated reading time in minutes"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    published_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="When the post was published"
    )
    
    class Meta:
        verbose_name = "Blog Post"
        verbose_name_plural = "Blog Posts"
        ordering = ['-published_at', '-created_at']
        indexes = [
            models.Index(fields=['status', 'published_at']),
            models.Index(fields=['author', 'status']),
            models.Index(fields=['category', 'status']),
            models.Index(fields=['slug']),
        ]
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        # Auto-generate slug if not provided
        if not self.slug:
            self.slug = slugify(self.title)
        
        # Set published_at when status changes to published
        if self.status == 'published' and not self.published_at:
            self.published_at = timezone.now()
        elif self.status != 'published':
            self.published_at = None
        
        # Calculate reading time (average 200 words per minute)
        if self.content:
            # Remove HTML tags and count words
            clean_content = re.sub(r'<[^>]+>', '', self.content)
            word_count = len(clean_content.split())
            self.reading_time = max(1, round(word_count / 200))
        
        # Auto-generate excerpt if not provided
        if not self.excerpt and self.content:
            # Remove HTML tags and get first 200 characters
            clean_content = re.sub(r'<[^>]+>', '', self.content)
            self.excerpt = clean_content[:200] + '...' if len(clean_content) > 200 else clean_content
        
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('post_detail', kwargs={'slug': self.slug})
    
    def get_featured_image_url(self):
        """Return the featured image URL or a default image."""
        if self.featured_image and hasattr(self.featured_image, 'url'):
            return self.featured_image.url
        return '/static/images/default-post-image.jpg'
    
    def increment_view_count(self):
        """Increment the view count for this post."""
        self.view_count += 1
        self.save(update_fields=['view_count'])
    
    def get_related_posts(self, limit=3):
        """Get related posts based on tags and category."""
        related_posts = BlogPost.objects.filter(
            status='published'
        ).exclude(id=self.id)
        
        if self.tags.exists():
            related_posts = related_posts.filter(
                tags__in=self.tags.all()
            ).distinct()
        elif self.category:
            related_posts = related_posts.filter(category=self.category)
        
        return related_posts[:limit]
    
    def get_next_post(self):
        """Get the next published post."""
        return BlogPost.objects.filter(
            status='published',
            published_at__gt=self.published_at
        ).order_by('published_at').first()
    
    def get_previous_post(self):
        """Get the previous published post."""
        return BlogPost.objects.filter(
            status='published',
            published_at__lt=self.published_at
        ).order_by('-published_at').first()
    
    @property
    def is_published(self):
        """Check if the post is published."""
        return self.status == 'published' and self.published_at is not None
    
    @property
    def comment_count(self):
        """Get the number of approved comments."""
        return self.comments.filter(is_approved=True).count()
