from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from . import validators

urlpatterns = [
    path('login/', views.UserLogin.as_view(), name='login'),
    path('create-account/', views.SignupView.as_view(), name='signup'),
    path('profile', views.profile_view, name='user_profile'),
    path('edit/', views.edit_profile_view, name='edit_profile'),

    path('logout/', views.LogoutUser.as_view(), name='logout'),    
    path('password-reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('password-reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
]

htmx_urlpatterns = [
    path('validate-username/', validators.check_username_exists, name='validate_username'),
    path('validate-email/', validators.email_address_validation, name='validate_email'),
    path('validate-mobile/', validators.mobile_number_validation, name='validate_mobile_number'),
    path('check-password/', validators.password_match_and_length_validation, name='check_password'),
]

urlpatterns += htmx_urlpatterns