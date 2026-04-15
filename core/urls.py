from .import views
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from django.conf.urls.static import static

schema_view = get_schema_view(
    openapi.Info(
        title="Client API",
        default_version='v1',
        description="API documentation for Clients project",
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    path('admin/', admin.site.urls),

    #homepage
    path("", views.home, name="home"),

    #apps:
    path('accounts/', include('users.urls')),

    #restaurant app
    path('restaurants/', include('restaurants.urls')),

    #ngo app
    path('ngo/', include('ngo.urls')),


    #api:
    path('api/v1/', include('core.api_urls')),

    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0)),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0)),

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
