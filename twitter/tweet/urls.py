from django.urls import path
from .views import create_tweet, edit_tweet, home, register



urlpatterns = [
    path('', home, name='home'),
    path('edit/<int:tweet_id>/', edit_tweet, name='edit_tweet'),
    path('create/', create_tweet, name='create'),
    path('register/', register, name='register'),
] 
