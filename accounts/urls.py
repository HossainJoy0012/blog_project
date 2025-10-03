from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/<int:pk>', views.profile, name='profile'),
    path('update_profile/', views.update_profile, name='update_profile'),
    path('change_pass/', views.change_pass, name='change_pass'),
    path('delete_account/', views.delete_account, name='delete_account'),
]