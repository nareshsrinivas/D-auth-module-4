# accounts/urls.py
from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    UserSignupView,
    UserLoginView,
    UserProfileView,
    ChangePasswordView,
    UserLogoutView,
    UserListView
)

urlpatterns = [
    # Authentication endpoints
    path('signup/', UserSignupView.as_view(), name='user-signup'),
    path('login/', UserLoginView.as_view(), name='user-login'),
    path('logout/', UserLogoutView.as_view(), name='user-logout'),
    
    # Token refresh
    path('token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    
    # User profile CRUD
    path('profile/', UserProfileView.as_view(), name='user-profile'),
    path('change-password/', ChangePasswordView.as_view(), name='change-password'),
    
    # List all users (admin)
    path('users/', UserListView.as_view(), name='user-list'),
]