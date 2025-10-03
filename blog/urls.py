from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from . import views

urlpatterns = [
    path('all_posts/', views.all_posts, name='all_posts'),
    path('my_posts/', views.my_posts, name='my_posts'),
    path('posts_by_categories', views.posts_by_categories, name='posts_by_categories'),
    path('posts_by_author/<int:pk>', views.posts_by_author, name='posts_by_author'),
    path('add_post/', views.add_post, name='add_post'),
    path('post_details/<int:pk>/', views.post_details, name='post_details'),
    path('categories/', views.categories, name='categories'),
    path('edit_post/<int:pk>/', views.edit_post, name='edit_post'),
    path('delete_post/<int:pk>/', views.delete_post, name='delete_post'),
]
