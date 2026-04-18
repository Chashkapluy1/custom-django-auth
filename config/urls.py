from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # path('admin/', admin.site.urls), # Админку не используем
    path('api/', include('core.urls')),
]
