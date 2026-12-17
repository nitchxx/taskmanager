
from django.contrib import admin
from django.urls import path, include

from tasks import views as task_views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Website
    path('', task_views.home, name='home'),
    path('', include('user.urls')),
    path('task/', include('tasks.urls')),

    # REST API
    path('api/', include('user.api_urls')),
    path('api/tasks/', include('tasks.api_urls')),
]
