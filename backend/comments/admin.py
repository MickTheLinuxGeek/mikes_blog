from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Comment, CommentFlag, CommentLike


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Admin interface for Comment model."""
    list_display = (
        'get_content_preview', 'get_author_display', 'post', 
        'is_approved', 'is_flagged', 'get_depth_display',
        'get_likes_count', 'created_at'
    )
    list_filter = (
        'is_approved', 'is_flagged', 'created_at', 'updated_at',
        'post__category', 'post__author'
    )
    search_fields = (
        'content', 'author__username', 'author__email',
        'guest_name', 'guest_email', 'post__title'
    )
    readonly_fields = (
        'created_at', 'updated_at', 'approved_at', 'ip_address',
        'user_agent', 'get_depth_display', 'get_likes_count',
        'get_thread_info'
    )
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Content', {
            'fields': ('content', 'post')
        }),
        ('Author Information', {
            'fields': ('author', 'guest_name', 'guest_email', 'guest_website'),
            'classes': ('collapse',)
        }),
        ('Thread Information', {
            'fields': ('parent', 'get_depth_display', 'get_thread_info'),
            'classes': ('collapse',)
        }),
        ('Moderation', {
            'fields': ('is_approved', 'is_flagged', 'flag_reason', 'approved_at'),
            'classes': ('collapse',)
        }),
        ('Tracking', {
            'fields': ('ip_address', 'user_agent'),
            'classes': ('collapse',)
        }),
        ('Statistics', {
            'fields': ('get_likes_count',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['approve_comments', 'reject_comments', 'flag_comments']
    
    def get_content_preview(self, obj):
        """Display a preview of the comment content."""
        preview = obj.content[:100] + '...' if len(obj.content) > 100 else obj.content
        return format_html('<span title="{}">{}</span>', obj.content, preview)
    get_content_preview.short_description = 'Content'
    
    def get_author_display(self, obj):
        """Display author information with avatar if available."""
        author_name = obj.get_author_name()
        if obj.author:
            url = reverse('admin:auth_user_change', args=[obj.author.id])
            return format_html('<a href="{}">{}</a>', url, author_name)
        else:
            return format_html('<em>{}</em> (Guest)', author_name)
    get_author_display.short_description = 'Author'
    
    def get_depth_display(self, obj):
        """Display the nesting depth of the comment."""
        depth = obj.get_depth()
        if depth == 0:
            return "Root comment"
        return f"Reply (depth: {depth})"
    get_depth_display.short_description = 'Thread Depth'
    
    def get_likes_count(self, obj):
        """Display the number of likes for this comment."""
        count = obj.likes.count()
        if count > 0:
            url = reverse('admin:comments_commentlike_changelist') + f'?comment__id__exact={obj.id}'
            return format_html('<a href="{}">{} likes</a>', url, count)
        return '0 likes'
    get_likes_count.short_description = 'Likes'
    
    def get_thread_info(self, obj):
        """Display thread information."""
        if obj.parent:
            parent_url = reverse('admin:comments_comment_change', args=[obj.parent.id])
            info = format_html('Reply to: <a href="{}">{}</a>', parent_url, obj.parent.get_content_preview())
        else:
            info = "Root comment"
        
        replies_count = obj.replies.count()
        if replies_count > 0:
            replies_url = reverse('admin:comments_comment_changelist') + f'?parent__id__exact={obj.id}'
            info += format_html('<br><a href="{}">{} replies</a>', replies_url, replies_count)
        
        return mark_safe(info)
    get_thread_info.short_description = 'Thread Info'
    
    def approve_comments(self, request, queryset):
        """Action to approve selected comments."""
        for comment in queryset:
            comment.approve()
        count = queryset.count()
        self.message_user(request, f'{count} comments were successfully approved.')
    approve_comments.short_description = "Approve selected comments"
    
    def reject_comments(self, request, queryset):
        """Action to reject selected comments."""
        for comment in queryset:
            comment.reject()
        count = queryset.count()
        self.message_user(request, f'{count} comments were successfully rejected.')
    reject_comments.short_description = "Reject selected comments"
    
    def flag_comments(self, request, queryset):
        """Action to flag selected comments."""
        for comment in queryset:
            comment.flag_comment("Flagged by admin", request.user)
        count = queryset.count()
        self.message_user(request, f'{count} comments were successfully flagged.')
    flag_comments.short_description = "Flag selected comments"
    
    def get_queryset(self, request):
        """Optimize queryset with select_related and prefetch_related."""
        queryset = super().get_queryset(request)
        return queryset.select_related('author', 'post', 'parent').prefetch_related('likes')


@admin.register(CommentFlag)
class CommentFlagAdmin(admin.ModelAdmin):
    """Admin interface for CommentFlag model."""
    list_display = (
        'comment', 'reason', 'flagged_by', 'resolved', 
        'resolved_by', 'created_at'
    )
    list_filter = (
        'resolved', 'created_at', 'resolved_at'
    )
    search_fields = (
        'reason', 'comment__content', 'flagged_by__username'
    )
    readonly_fields = (
        'created_at', 'resolved_at', 'ip_address'
    )
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    
    fieldsets = (
        ('Flag Information', {
            'fields': ('comment', 'reason', 'flagged_by', 'ip_address')
        }),
        ('Resolution', {
            'fields': ('resolved', 'resolved_by', 'resolved_at'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['resolve_flags']
    
    def resolve_flags(self, request, queryset):
        """Action to resolve selected flags."""
        for flag in queryset:
            flag.resolve(request.user)
        count = queryset.count()
        self.message_user(request, f'{count} flags were successfully resolved.')
    resolve_flags.short_description = "Resolve selected flags"
    
    def get_queryset(self, request):
        """Optimize queryset with select_related."""
        queryset = super().get_queryset(request)
        return queryset.select_related('comment', 'flagged_by', 'resolved_by')


@admin.register(CommentLike)
class CommentLikeAdmin(admin.ModelAdmin):
    """Admin interface for CommentLike model."""
    list_display = (
        'comment', 'user', 'created_at'
    )
    list_filter = (
        'created_at',
    )
    search_fields = (
        'comment__content', 'user__username', 'user__email'
    )
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    
    def get_queryset(self, request):
        """Optimize queryset with select_related."""
        queryset = super().get_queryset(request)
        return queryset.select_related('comment', 'user')
