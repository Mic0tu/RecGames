from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('game/<int:game_id>/', views.game_detail, name='game_detail'), 
    path('recommendations/', views.recommendations, name='recommendations'),
    path('recommendations/get/', views.get_recommendations, name='get_recommendations'), 
    path('search/', views.search, name='search'),
    path('favorites/', views.favorites, name='favorites'),
    path('collections/', views.collections, name='collections'),
    path('profile/', views.profile, name='profile'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('feedback/', views.feedback_list, name='feedback_list'),
]
