from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('', include('test_app.urls')),
    path('auth/', include('accounts.urls')),
    path('admin/', admin.site.urls),
]
