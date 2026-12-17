
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Task
from .forms import TaskAdding


def home(request):

    return render(request, 'index.html')


@login_required
def addtask(request):

    if request.method == 'POST':

        form = TaskAdding(request.POST)

        if form.is_valid():

            task = form.save(commit=False)

            task.user = request.user

            task.save()

            messages.success(
                request,
                'Task added successfully.'
            )

            return redirect('taskshow')

    else:
        form = TaskAdding()

    return render(request, 'taskpage.html', {
        'form': form
    })


@login_required
def taskshowing(request):

    tasks = Task.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(request, 'taskshow.html', {
        'tasks': tasks
    })


@login_required
def delete_task(request, pk):

    if request.method == 'POST':

        task = get_object_or_404(
            Task,
            pk=pk,
            user=request.user
        )

        task.delete()

        messages.success(
            request,
            'Task deleted successfully.'
        )

    return redirect('taskshow')
