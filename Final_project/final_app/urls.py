from django.urls import path
from . import views

urlpatterns = [
    path('', views.main),
    path('authors', views.authors),
    path('authors_detail/<int:rank>', views.writers_detail),
    path('books', views.books)
]
