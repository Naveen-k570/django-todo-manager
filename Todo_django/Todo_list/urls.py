from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='list'),
    path('update/<int:pk>/', views.updateTask, name='update_task'),
    path('delete/<int:pk>/', views.deleteTask, name='delete_task'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]