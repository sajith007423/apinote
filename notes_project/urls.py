from django.contrib import admin
from django.urls import path, include  # Added 'include' here
from drf_spectacular.views import (
    SpectacularAPIView, 
    SpectacularRedocView, 
    SpectacularSwaggerView
)
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from api.views import NoteViewSet, UserCreate # Using absolute import 'api.views' is safer

# 1. Setup the Router
router = DefaultRouter()
router.register(r'notes', NoteViewSet, basename='note')

# 2. Define URL Patterns
urlpatterns = [
    
    path('', include(router.urls)),
    path('register/', UserCreate.as_view(), name='register'),
    path('login/', obtain_auth_token, name='login'), # Returns {'token': '...'}
    
    path('admin/', admin.site.urls),
    
    # API Routes
    path('api/', include(router.urls)),  # Prefixed with 'api/' for better organization
    
    # Documentation Schema
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    
    # Documentation UIs
    path('api/docs/swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/docs/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]