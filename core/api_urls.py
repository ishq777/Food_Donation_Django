
from django.urls import path, include

urlpatterns = [


    #users app
    path('users/', include('users.api_urls')),

    #restaurant app
    path('restaurants/', include('restaurants.api_urls')),
    
    #ngo app
]
