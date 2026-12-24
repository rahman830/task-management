
from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

from django.db.models import Q


# =========================
# TASK LIST + SEARCH + FILTER
# =========================

@login_required
def task_list(request):

    # Logged-in user-এর সব Task
    user_tasks = Task.objects.filter(user=request.user)

    # Search
    tasks = user_tasks

    search = request.GET.get('search', '')

    if search:
        tasks = tasks.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search)
        )

    # Status Filter
    status = request.GET.get('status', '')

    if status:
        tasks = tasks.filter(status=status)

    # Priority Filter
    priority = request.GET.get('priority', '')

    if priority:
        tasks = tasks.filter(priority=priority)

    # Dashboard Statistics
    total_tasks = user_tasks.count()

    completed_tasks = user_tasks.filter(
        status='completed'
    ).count()

    pending_tasks = user_tasks.filter(
        status='pending'
    ).count()

    progress_tasks = user_tasks.filter(
        status='in_progress'
    ).count()

    high_priority_tasks = user_tasks.filter(
        priority='high'
    ).count()

    context = {
        'tasks': tasks,
        'search': search,
        'selected_status': status,
        'selected_priority': priority,

        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
        'pending_tasks': pending_tasks,
        'progress_tasks': progress_tasks,
        'high_priority_tasks': high_priority_tasks,
    }

    return render(request, 'tasks/task_list.html', context)


# =========================
# CREATE TASK
# =========================

@login_required
def task_create(request):

    if request.method == 'POST':

        form = TaskForm(request.POST)

        if form.is_valid():

            task = form.save(commit=False)
            task.user = request.user
            task.save()

            return redirect('task_list')

    else:
        form = TaskForm()

    return render(request, 'tasks/task_create.html', {
        'form': form
    })


# =========================
# UPDATE TASK
# =========================

@login_required
def task_update(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = TaskForm(instance=task)

    return render(request, 'tasks/task_update.html', {
        'form': form
    })


# =========================
# DELETE TASK
# =========================

@login_required
def task_delete(request, pk):

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':

        task.delete()
        return redirect('task_list')

    return render(request, 'tasks/task_confirm_delete.html', {
        'task': task
    })


# =========================
# USER REGISTER
# =========================

def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            user = form.save()
            login(request, user)

            return redirect('task_list')

    else:
        form = UserCreationForm()

    return render(request, 'tasks/register.html', {
        'form': form
    })


# =========================
# USER LOGOUT
# =========================

def user_logout(request):

    if request.method == 'POST':
        logout(request)

    return redirect('login')
