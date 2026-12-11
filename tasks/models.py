from django.db import models
class Task(models.Model):
    new_task = models.CharField(max_length=50)
    