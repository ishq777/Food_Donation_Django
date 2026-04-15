from django.urls import path, include
from .import api_views
from rest_framework.routers import DefaultRouter


router = DefaultRouter()
router.register('menu', api_views.MenuViewSet, basename='menu')
router.register('package', api_views.PackageDescriptionViewSet, basename='package')


urlpatterns = [
    path('home/', api_views.RestaurantProfileView.as_view(), name='home'),
    path('profile/create',api_views.RestaurantProfileCreate.as_view(), name='create_profile'), 
    path('profile/modify',api_views.RestaurantProfileModify.as_view(), name='modify_profile'), 
    path('package/view',api_views.FoodPackageView.as_view(), name='view_package'), 
    path('package/create',api_views.FoodPackageCreate.as_view(), name='create_package'), 
    
    path ('' , include(router.urls)),
]
