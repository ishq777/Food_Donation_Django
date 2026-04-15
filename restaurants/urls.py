from django.urls import path, include
from .import views


urlpatterns = [
    path('home/', views.restaurant, name='home'),
    path('profile/', views.restaurant_profile, name='profile'),
    path('package/create/', views.package_create, name='package_create'),
    path('package/details', views.package_details, name='package_details'),
    path('package/status/', views.package_status, name='package_status'),
    path('menu/details/<int:pk>/', views.package_details, name='menu_details'),

]
