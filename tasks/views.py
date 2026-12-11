
from django.shortcuts import render, redirect
from .forms import TakAdding
from .models import Task
def home(request):
    return render(request,'index.html')
def addtask(request):
    if request.method == 'POST':
        form = TakAdding(request.POST)
        if form.is_valid():
            tasks = form.save()
            return redirect('taskshow')
    else:
        form = TakAdding()
    return render(request,'taskpage.html',{'form':form})

def taskshowing(request):
    tasks = Task.objects.all()
    return render(request, 'taskshow.html', {
        'tasks': tasks
    })