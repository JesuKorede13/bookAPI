from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.BookList.as_view(), name='books'),
    path('books/<pk>/', views.BookDetail.as_view(), name='book-detail'),
]