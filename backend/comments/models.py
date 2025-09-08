from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from django.core.validators import MinLengthValidator
from blog.models import BlogPost


class Comment(models.Model):
    """
    Comment model with nested comment support for blog posts.
    """
    
    # Content fields
    content = models.TextField(
        validators=[MinLengthValidator(3)],
        help_text="Comment content"
    )
    
    # Relationships
    post = models.ForeignKey(
        BlogPost,
        on_delete=models.CASCADE,
        related_name='comments',
        help_text="The blog post this comment belongs to"
    )
    
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='comments',
        help_text="Comment author (null for guest comments)"
    )
    
    # Nested comment support
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='replies',
        help_text="Parent comment for nested replies"
    )
    
    # Guest user support (for non-registered users)
    guest_name = models.CharField(
        max_length=100,
        blank=True,
        help_text="Name for guest users (when author is None)"
    )
    
    guest_email = models.EmailField(
        blank=True,
        help_text="Email for guest users (when author is None)"
    )
    
    guest_website = models.URLField(
        blank=True,
        help_text="Website for guest users (optional)"
    )
    
    # Moderation fields
    is_approved = models.BooleanField(
        default=True,
        help_text="Whether the comment is approved for display"
    )
    
    is_flagged = models.BooleanField(
        default=False,
        help_text="Whether the comment has been flagged for review"
    )
    
    flag_reason = models.CharField(
        max_length=200,
        blank=True,
        help_text="Reason for flagging the comment"
    )
    
    # IP tracking for spam prevention
    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
        help_text="IP address of the commenter"
    )
    
    user_agent = models.TextField(
        blank=True,
        help_text="User agent string for spam detection"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    approved_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="When the comment was approved"
    )
    
    class Meta:
        verbose_name = "Comment"
        verbose_name_plural = "Comments"
        ordering = ['created_at']
        indexes = [
            models.Index(fields=['post', 'is_approved', 'created_at']),
            models.Index(fields=['author', 'created_at']),
            models.Index(fields=['parent', 'created_at']),
            models.Index(fields=['is_approved', 'created_at']),
        ]
    
    def __str__(self):
        author_name = self.get_author_name()
        content_preview = self.content[:50] + '...' if len(self.content) > 50 else self.content
        return f"Comment by {author_name}: {content_preview}"
    
    def save(self, *args, **kwargs):
        # Set approved_at when comment is approved
        if self.is_approved and not self.approved_at:
            self.approved_at = timezone.now()
        elif not self.is_approved:
            self.approved_at = None
        
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return f"{self.post.get_absolute_url()}#comment-{self.id}"
    
    def get_author_name(self):
        """Return the author name (registered user or guest name)."""
        if self.author:
            return self.author.get_full_name() or self.author.username
        return self.guest_name or "Anonymous"
    
    def get_author_email(self):
        """Return the author email (registered user or guest email)."""
        if self.author:
            return self.author.email
        return self.guest_email
    
    def get_author_avatar_url(self):
        """Return the author's avatar URL."""
        if self.author and hasattr(self.author, 'profile'):
            return self.author.profile.get_avatar_url()
        return '/static/images/default-avatar.png'
    
    def is_reply(self):
        """Check if this comment is a reply to another comment."""
        return self.parent is not None
    
    def get_depth(self):
        """Get the nesting depth of this comment."""
        depth = 0
        parent = self.parent
        while parent:
            depth += 1
            parent = parent.parent
        return depth
    
    def get_thread_root(self):
        """Get the root comment of this thread."""
        if not self.parent:
            return self
        
        root = self
        while root.parent:
            root = root.parent
        return root
    
    def get_replies(self):
        """Get direct replies to this comment."""
        return self.replies.filter(is_approved=True).order_by('created_at')
    
    def get_all_replies(self):
        """Get all nested replies to this comment."""
        replies = []
        for reply in self.get_replies():
            replies.append(reply)
            replies.extend(reply.get_all_replies())
        return replies
    
    def can_be_edited_by(self, user):
        """Check if a user can edit this comment."""
        if not user.is_authenticated:
            return False
        
        # Author can edit their own comments within 15 minutes
        if self.author == user:
            time_limit = timezone.now() - timezone.timedelta(minutes=15)
            return self.created_at > time_limit
        
        # Staff and superusers can always edit
        return user.is_staff or user.is_superuser
    
    def can_be_deleted_by(self, user):
        """Check if a user can delete this comment."""
        if not user.is_authenticated:
            return False
        
        # Author can delete their own comments
        if self.author == user:
            return True
        
        # Staff and superusers can always delete
        return user.is_staff or user.is_superuser
    
    def flag_comment(self, reason="Inappropriate content", user=None):
        """Flag this comment for moderation."""
        self.is_flagged = True
        self.flag_reason = reason
        self.save(update_fields=['is_flagged', 'flag_reason'])
        
        # Create a flag record for tracking
        CommentFlag.objects.create(
            comment=self,
            reason=reason,
            flagged_by=user
        )
    
    def approve(self):
        """Approve this comment."""
        self.is_approved = True
        self.is_flagged = False
        self.flag_reason = ""
        self.approved_at = timezone.now()
        self.save(update_fields=['is_approved', 'is_flagged', 'flag_reason', 'approved_at'])
    
    def reject(self):
        """Reject/hide this comment."""
        self.is_approved = False
        self.approved_at = None
        self.save(update_fields=['is_approved', 'approved_at'])


class CommentFlag(models.Model):
    """
    Model to track comment flags for moderation purposes.
    """
    comment = models.ForeignKey(
        Comment,
        on_delete=models.CASCADE,
        related_name='flags'
    )
    
    reason = models.CharField(
        max_length=200,
        help_text="Reason for flagging"
    )
    
    flagged_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='comment_flags',
        help_text="User who flagged the comment"
    )
    
    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
        help_text="IP address of the flagger"
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    resolved = models.BooleanField(
        default=False,
        help_text="Whether this flag has been resolved"
    )
    
    resolved_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='resolved_flags',
        help_text="Moderator who resolved the flag"
    )
    
    resolved_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text="When the flag was resolved"
    )
    
    class Meta:
        verbose_name = "Comment Flag"
        verbose_name_plural = "Comment Flags"
        ordering = ['-created_at']
        unique_together = ['comment', 'flagged_by', 'ip_address']
        indexes = [
            models.Index(fields=['comment', 'resolved']),
            models.Index(fields=['flagged_by', 'created_at']),
            models.Index(fields=['resolved', 'created_at']),
        ]
    
    def __str__(self):
        return f"Flag for comment {self.comment.id}: {self.reason}"
    
    def resolve(self, resolved_by=None):
        """Mark this flag as resolved."""
        self.resolved = True
        self.resolved_by = resolved_by
        self.resolved_at = timezone.now()
        self.save(update_fields=['resolved', 'resolved_by', 'resolved_at'])


class CommentLike(models.Model):
    """
    Model to track comment likes/reactions.
    """
    comment = models.ForeignKey(
        Comment,
        on_delete=models.CASCADE,
        related_name='likes'
    )
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='comment_likes'
    )
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Comment Like"
        verbose_name_plural = "Comment Likes"
        unique_together = ['comment', 'user']
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['comment', 'created_at']),
            models.Index(fields=['user', 'created_at']),
        ]
    
    def __str__(self):
        return f"{self.user.username} likes comment {self.comment.id}"
