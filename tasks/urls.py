
from django.urls import path
from . import views

urlpatterns = [
    path('taskpage/', views.addtask, name='taskpage'),
    path('taskshow/', views.taskshowing, name='taskshow'),
    path('delete/<int:pk>/', views.delete_task, name='delete_task'),
]
