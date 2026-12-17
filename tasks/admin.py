
from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'new_task',
        'user',
        'is_completed',
        'created_at'
    )

    list_filter = ('is_completed', 'created_at')

    search_fields = ('new_task', 'user__username')
