
from django import forms
from .models import Task


class TaskAdding(forms.ModelForm):

    class Meta:
        model = Task
        fields = ['new_task']

        widgets = {
            'new_task': forms.TextInput(attrs={
                'class': 'form-control task-input',
                'placeholder': 'What needs to be done?',
                'required': True
            })
        }
