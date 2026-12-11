
from django.urls import path
from tasks import views

urlpatterns = [
    path('', views.home, name='home'),
    path('taskpage/', views.addtask, name='taskpage'),
    path('taskshow/', views.taskshowing, name='taskshow'),
]