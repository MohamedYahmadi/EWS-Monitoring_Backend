# config/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.url_view if hasattr(admin.site, 'url_view') else admin.site.urls),
    path('api/', include('early_warning.urls')), # Puts your entire backend API under http://127.0.0.1:8000/api/
]