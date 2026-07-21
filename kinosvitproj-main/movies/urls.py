from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('add/', views.add_movie, name='add_movie'),
    path('<int:id>/', views.movie_detail, name='movie_detail'),
    path('movie/<int:movie_id>/edit/', views.movie_edit, name='movie_edit'),
    path('movie/<int:movie_id>/delete/', views.movie_delete, name='movie_delete'),
    path('movie/<int:movie_id>/', views.movie_detail, name='movie_detail'),
    path('author/', views.author_page, name='author'),
    path('movie/<int:movie_id>/rate/', views.add_review, name='add_review'),
    path('movie/<int:movie_id>/reviews/', views.movie_reviews, name='movie_reviews'),
]