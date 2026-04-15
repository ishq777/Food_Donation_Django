from django.urls import path
from .api_views import (
    NGOProfileView,
    NGOProfileCreate,
    NGOProfileModify,
    NGOPackageView,
    NGOPackageAccept
)

urlpatterns = [

    # -------- NGO PROFILE -------- #
    path('ngo/profile/', NGOProfileView.as_view(), name='ngo-profile'),
    path('ngo/profile/create/', NGOProfileCreate.as_view(), name='ngo-create'),
    path('ngo/profile/<int:pk>/update/', NGOProfileModify.as_view(), name='ngo-update'),

    # -------- PACKAGES -------- #
    path('ngo/packages/', NGOPackageView.as_view(), name='ngo-packages'),
    path('ngo/packages/<int:pk>/accept/', NGOPackageAccept.as_view(), name='ngo-accept'),

]