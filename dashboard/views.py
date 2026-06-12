from django.shortcuts import render
from tasks.models import Task

def home(request):
    return render(request,'home.html')

def dashboard(request):
    return render(request,'dashboard.html')

def projects(request):
    return render(request,'projects.html')

def tasks(request):
    return render(request,'tasks.html')

def teams(request):
    return render(request,'teams.html')

def ai(request):
    return render(request,'ai.html')

def login_page(request):
    return render(request,'login.html')

def register_page(request):
    return render(request,'register.html')

def dashboard(request):

    total_tasks = Task.objects.count()

    completed_tasks = Task.objects.filter(
        status="Completed"
    ).count()

    pending_tasks = Task.objects.filter(
        status="Pending"
    ).count()

    progress = 0
    if total_tasks > 0:
        progress = (completed_tasks / total_tasks) * 100

    context = {
        "total_tasks": total_tasks,
        "completed_tasks": completed_tasks,
        "pending_tasks": pending_tasks,
        "progress": round(progress, 2)
    }

    return render(request, "dashboard.html", context)





#def dashboard(request):

    total = Task.objects.count()

    completed = Task.objects.filter(
        status='Completed'
    ).count()

    if total > 0:
        percentage = (completed / total) * 100
    else:
        percentage = 0

    context = {
        'total': total,
        'completed': completed,
        'percentage': percentage
    }

    return render(
        request,
        'dashboard.html',
        context
    )