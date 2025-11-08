from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('', views.web_tool),   # ← 根路径在这里
    # path('api/test',views.test),
]
