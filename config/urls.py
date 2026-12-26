from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('accounts.urls')),
    path('internships/', include('internships.urls')),
    path('', include('internships.api_urls')),
    path('api-auth/', include('rest_framework.urls')),  #DRF Browsable API login
    path('', include('lab07.urls')),
]
