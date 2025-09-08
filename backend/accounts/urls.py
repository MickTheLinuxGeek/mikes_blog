from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    # User profile endpoints
    path('profile/', views.UserProfileView.as_view(), name='user-profile'),
    path('profile/update/', views.UserProfileUpdateView.as_view(), name='profile-update'),
    path('profile/<str:username>/', views.UserProfileDetailView.as_view(), name='user-profile-detail'),
    
    # Current user info
    path('me/', views.current_user, name='current-user'),
    
    # Password management
    path('password/change/', views.PasswordChangeView.as_view(), name='password-change'),
    
    # Email verification endpoints
    path('email/verification-status/', views.email_verification_status, name='email-verification-status'),
    path('email/resend-verification/', views.resend_email_verification, name='resend-email-verification'),
    
    # Utility endpoints
    path('check-exists/', views.user_exists, name='user-exists'),
    path('logout/', views.logout_view, name='logout'),
]