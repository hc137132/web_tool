from django.contrib import admin
from django.urls import path
from app import views
from django.views.static import serve
from django.conf import settings

urlpatterns = [
    path('', views.web_tool),   # ← 根路径在这里
    path('favicon.ico', serve, {'path': 'favicon.ico', 'document_root': settings.STATICFILES_DIRS[0]}),
    path('robots.txt', serve, {'path': 'robots.txt', 'document_root': settings.STATICFILES_DIRS[0]}),
    # path('api/test',views.test),
]
