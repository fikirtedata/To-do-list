from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('signup/', views.signup, name='signup'),
    path('done/<int:pk>/', views.mark_done, name='mark_done'),
    path('delete/<int:pk>/', views.delete_task, name='delete_task'),
]