'''
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required

from .models import *
from .forms import *
'''

# with Using python #decorator which is already there in the django built-in functionality


# @login_required
# def index(request):

#     tasks = Task.objects.filter(
#         user=request.user
#     ).order_by('-created')

#     form = TaskForm()

#     if request.method == 'POST':
#         form = TaskForm(request.POST)

#         if form.is_valid():
#             task = form.save(commit=False)
#             task.user = request.user
#             task.save()

#             return redirect('list')

#     context = {
#         'tasks': tasks,
#         'form': form
#     }

#     return render(request, 'index.html', context)


# @login_required
# def updateTask(request, pk):

#     task = get_object_or_404(
#         Task,
#         pk=pk,
#         user=request.user
#     )

#     form = TaskForm(instance=task)

#     if request.method == 'POST':
#         form = TaskForm(request.POST, instance=task)

#         if form.is_valid():
#             form.save()
#             return redirect('list')

#     context = {
#         'form': form
#     }

#     return render(request, 'update.html', context)


# @login_required
# def deleteTask(request, pk):

#     task = get_object_or_404(
#         Task,
#         pk=pk,
#         user=request.user
#     )

#     if request.method == 'POST':
#         task.delete()
#         return redirect('list')

#     context = {
#         'task': task
#     }

#     return render(request, 'delete.html', context)


# without using python @decorator concept


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout

from .models import Task
from .forms import TaskForm


# Display tasks and add new tasks
def index(request):

    if not request.user.is_authenticated:
        return redirect('login')

    tasks = Task.objects.filter(
        user=request.user
    ).order_by('-created')

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()

            return redirect('list')
    else:
        form = TaskForm()

    context = {
        'tasks': tasks,
        'form': form
    }

    return render(request, 'index.html', context)


# Update an existing task
def updateTask(request, pk):

    if not request.user.is_authenticated:
        return redirect('login')

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)

        if form.is_valid():
            form.save()
            return redirect('list')
    else:
        form = TaskForm(instance=task)

    context = {
        'form': form
    }

    return render(request, 'update.html', context)


# Delete an existing task
def deleteTask(request, pk):

    if not request.user.is_authenticated:
        return redirect('login')

    task = get_object_or_404(
        Task,
        pk=pk,
        user=request.user
    )

    if request.method == 'POST':
        task.delete()
        return redirect('list')

    context = {
        'task': task
    }

    return render(request, 'delete.html', context)


# Register a new user
def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})


# Login an existing user
def login_view(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('list')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


# Logout the logged-in user
def logout_view(request):

    if request.method == 'POST':
        logout(request)
        return redirect('login')

    return redirect('list')
