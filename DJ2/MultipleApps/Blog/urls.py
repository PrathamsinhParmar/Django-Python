from . import views
from django.urls import path

urlpatterns = [
    path('', views.blogHome, name='blogHome'),
    path('about/', views.blogAbout, name='blogAbout'),
    path('contact/', views.blogContact, name = 'blogContact')
]