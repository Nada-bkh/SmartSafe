from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('add/', views.device_add, name='device_add'),
    path('edit/<int:pk>/', views.device_edit, name='device_edit'),
    path('delete/<int:pk>/', views.device_delete, name='device_delete'),
]
