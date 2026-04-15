from django.urls import path, include
from .import views


urlpatterns = [
    path('home/', views.ngo_home, name='home'),
    path('profile/', views.ngo_profile, name='profile'),
    path('packages/view', views.ngo_packages, name='view_packages'),
    path('packages/accept', views.accept_package, name='accept_packages'),
    path('packages/status', views.package_status, name='status_packages'),
]
