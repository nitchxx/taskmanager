
from django.urls import path
from . import api_views

urlpatterns = [
    path(
        '',
        api_views.TaskListCreateAPI.as_view(),
        name='task_list_create_api'
    ),

    path(
        '<int:pk>/',
        api_views.TaskDetailAPI.as_view(),
        name='task_detail_api'
    ),
]
