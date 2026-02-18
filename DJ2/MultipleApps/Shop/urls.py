from django.urls import path
from Shop import views

urlpatterns = [
    path('', views.shopHome, name='shopHome'),
    path('about/', views.shopAbout, name='shopAbout'),
    path('contact/', views.shopContact, name = 'shopContact')
]