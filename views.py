from django.shortcuts import render, redirect
from .models import Task
from django.contrib import messages

# Task List View
def task_list(request):
    tasks = Task.objects.all()
    completed_count = tasks.filter(completed=True).count()
    pending_count = tasks.filter(completed=False).count()
    
    if request.method == "POST":
        title = request.POST.get("title")
        if title:
            Task.objects.create(title=title)
            return redirect("task_list")
    
    return render(request, "list/task_list.html", {
        "tasks": tasks,
        "completed_count": completed_count,
        "pending_count": pending_count,
    })

# Delete Task
def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect("task_list")

# Toggle Task
def toggle_task(request, id):
    task = Task.objects.get(id=id)
    task.completed = not task.completed
    task.save()
    return redirect("task_list")

