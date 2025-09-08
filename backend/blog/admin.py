from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from django.urls import reverse
from django.db.models import Count
from .models import Category, Tag, BlogPost


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Admin interface for Category model."""
    list_display = (
        'name', 'slug', 'parent', 'get_post_count', 
        'is_active', 'order', 'get_color_display', 'created_at'
    )
    list_filter = ('is_active', 'parent', 'created_at', 'updated_at')
    search_fields = ('name', 'description', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at', 'get_post_count')
    ordering = ('order', 'name')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'description', 'parent')
        }),
        ('Display Settings', {
            'fields': ('color', 'icon', 'order', 'is_active'),
            'classes': ('collapse',)
        }),
        ('SEO', {
            'fields': ('meta_description',),
            'classes': ('collapse',)
        }),
        ('Statistics', {
            'fields': ('get_post_count',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_post_count(self, obj):
        """Display the number of posts in this category."""
        count = obj.posts.filter(status='published').count()
        if count > 0:
            url = reverse('admin:blog_blogpost_changelist') + f'?category__id__exact={obj.id}'
            return format_html('<a href="{}">{} posts</a>', url, count)
        return '0 posts'
    get_post_count.short_description = 'Published Posts'
    
    def get_color_display(self, obj):
        """Display color as a colored box."""
        return format_html(
            '<div style="width: 20px; height: 20px; background-color: {}; border: 1px solid #ccc;"></div>',
            obj.color
        )
    get_color_display.short_description = 'Color'


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    """Admin interface for Tag model."""
    list_display = (
        'name', 'slug', 'get_post_count', 
        'get_color_display', 'created_at'
    )
    list_filter = ('created_at', 'updated_at')
    search_fields = ('name', 'description', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ('created_at', 'updated_at', 'get_post_count')
    ordering = ('name',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'description')
        }),
        ('Display Settings', {
            'fields': ('color',),
            'classes': ('collapse',)
        }),
        ('SEO', {
            'fields': ('meta_description',),
            'classes': ('collapse',)
        }),
        ('Statistics', {
            'fields': ('get_post_count',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_post_count(self, obj):
        """Display the number of posts with this tag."""
        count = obj.posts.filter(status='published').count()
        if count > 0:
            url = reverse('admin:blog_blogpost_changelist') + f'?tags__id__exact={obj.id}'
            return format_html('<a href="{}">{} posts</a>', url, count)
        return '0 posts'
    get_post_count.short_description = 'Published Posts'
    
    def get_color_display(self, obj):
        """Display color as a colored box."""
        return format_html(
            '<div style="width: 20px; height: 20px; background-color: {}; border: 1px solid #ccc;"></div>',
            obj.color
        )
    get_color_display.short_description = 'Color'


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    """Admin interface for BlogPost model."""
    list_display = (
        'title', 'author', 'status', 'category', 
        'is_featured', 'view_count', 'get_comment_count',
        'reading_time', 'published_at', 'created_at'
    )
    list_filter = (
        'status', 'is_featured', 'allow_comments', 'category',
        'tags', 'author', 'published_at', 'created_at'
    )
    search_fields = (
        'title', 'content', 'excerpt', 'slug', 
        'author__username', 'author__first_name', 'author__last_name'
    )
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = (
        'created_at', 'updated_at', 'view_count', 
        'reading_time', 'get_comment_count', 'get_featured_image_preview'
    )
    filter_horizontal = ('tags',)
    date_hierarchy = 'published_at'
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'author', 'excerpt')
        }),
        ('Content', {
            'fields': ('content',)
        }),
        ('Categorization', {
            'fields': ('category', 'tags'),
            'classes': ('collapse',)
        }),
        ('Featured Image', {
            'fields': ('featured_image', 'featured_image_alt', 'get_featured_image_preview'),
            'classes': ('collapse',)
        }),
        ('Publishing', {
            'fields': ('status', 'is_featured', 'allow_comments', 'published_at'),
            'classes': ('collapse',)
        }),
        ('SEO', {
            'fields': ('meta_description', 'meta_keywords'),
            'classes': ('collapse',)
        }),
        ('Statistics', {
            'fields': ('view_count', 'reading_time', 'get_comment_count'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['make_published', 'make_draft', 'make_featured', 'remove_featured']
    
    def get_comment_count(self, obj):
        """Display the number of approved comments."""
        count = obj.comments.filter(is_approved=True).count()
        if count > 0:
            url = reverse('admin:comments_comment_changelist') + f'?post__id__exact={obj.id}'
            return format_html('<a href="{}">{} comments</a>', url, count)
        return '0 comments'
    get_comment_count.short_description = 'Comments'
    
    def get_featured_image_preview(self, obj):
        """Display featured image preview in admin."""
        if obj.featured_image:
            return format_html(
                '<img src="{}" style="max-width: 200px; max-height: 200px;" />',
                obj.featured_image.url
            )
        return "No featured image"
    get_featured_image_preview.short_description = 'Featured Image Preview'
    
    def make_published(self, request, queryset):
        """Action to publish selected posts."""
        updated = queryset.update(status='published')
        self.message_user(request, f'{updated} posts were successfully published.')
    make_published.short_description = "Mark selected posts as published"
    
    def make_draft(self, request, queryset):
        """Action to make selected posts drafts."""
        updated = queryset.update(status='draft')
        self.message_user(request, f'{updated} posts were successfully marked as draft.')
    make_draft.short_description = "Mark selected posts as draft"
    
    def make_featured(self, request, queryset):
        """Action to feature selected posts."""
        updated = queryset.update(is_featured=True)
        self.message_user(request, f'{updated} posts were successfully featured.')
    make_featured.short_description = "Mark selected posts as featured"
    
    def remove_featured(self, request, queryset):
        """Action to remove featured status from selected posts."""
        updated = queryset.update(is_featured=False)
        self.message_user(request, f'{updated} posts were successfully unfeatured.')
    remove_featured.short_description = "Remove featured status from selected posts"
    
    def get_queryset(self, request):
        """Optimize queryset with select_related and prefetch_related."""
        queryset = super().get_queryset(request)
        return queryset.select_related('author', 'category').prefetch_related('tags')


# Customize admin site header and title
admin.site.site_header = "Blog Administration"
admin.site.site_title = "Blog Admin"
admin.site.index_title = "Welcome to Blog Administration"
