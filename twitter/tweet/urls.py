from django.urls import path
from .views import create_tweet, edit_tweet, home



urlpatterns = [
    path('', home, name='home'),
    path('edit/<int:tweet_id>/', edit_tweet, name='edit_tweet'),
    path('create/', create_tweet, name='create'),
] 
