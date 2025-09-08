from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from .models import UserProfile
from .serializers import (
    UserSerializer, 
    UserUpdateSerializer, 
    UserProfileSerializer,
    PasswordChangeSerializer
)


class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    Retrieve and update user profile information.
    GET: Returns current user's profile
    PUT/PATCH: Updates current user's profile
    """
    serializer_class = UserUpdateSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        return self.request.user


class UserProfileDetailView(generics.RetrieveAPIView):
    """
    Retrieve public user profile by username.
    """
    serializer_class = UserSerializer
    lookup_field = 'username'
    queryset = User.objects.select_related('profile').all()


class PasswordChangeView(APIView):
    """
    Change user password with validation.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        serializer = PasswordChangeSerializer(
            data=request.data,
            context={'request': request}
        )
        if serializer.is_valid():
            serializer.save()
            return Response({
                'message': 'Password changed successfully.'
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def current_user(request):
    """
    Get current authenticated user information.
    """
    serializer = UserSerializer(request.user)
    return Response(serializer.data)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def user_exists(request):
    """
    Check if username or email already exists.
    Query parameters: username, email
    """
    username = request.GET.get('username')
    email = request.GET.get('email')
    
    response_data = {}
    
    if username:
        response_data['username_exists'] = User.objects.filter(
            username=username
        ).exists()
    
    if email:
        response_data['email_exists'] = User.objects.filter(
            email=email
        ).exists()
    
    return Response(response_data)


class UserProfileUpdateView(generics.UpdateAPIView):
    """
    Update only the profile fields (not user fields).
    """
    serializer_class = UserProfileSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        return self.request.user.profile


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def logout_view(request):
    """
    Logout endpoint that can be used to perform any cleanup.
    Since we're using JWT, the actual logout is handled client-side
    by removing the token.
    """
    return Response({
        'message': 'Successfully logged out.'
    }, status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def resend_email_verification(request):
    """
    Resend email verification for the current user.
    """
    from allauth.account.models import EmailAddress
    from allauth.account.utils import send_email_confirmation
    
    user = request.user
    
    try:
        email_address = EmailAddress.objects.get(user=user, primary=True)
        if email_address.verified:
            return Response({
                'message': 'Email is already verified.'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        send_email_confirmation(request, user, signup=False)
        return Response({
            'message': 'Verification email sent successfully.'
        }, status=status.HTTP_200_OK)
        
    except EmailAddress.DoesNotExist:
        return Response({
            'error': 'No email address found for this user.'
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def email_verification_status(request):
    """
    Check email verification status for the current user.
    """
    from allauth.account.models import EmailAddress
    
    user = request.user
    
    try:
        email_address = EmailAddress.objects.get(user=user, primary=True)
        return Response({
            'email': email_address.email,
            'verified': email_address.verified,
            'primary': email_address.primary
        })
    except EmailAddress.DoesNotExist:
        return Response({
            'email': user.email,
            'verified': False,
            'primary': False
        })
