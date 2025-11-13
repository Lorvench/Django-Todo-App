from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import Todo
from .forms import TodoForm   # we'll create this next

def todo_list(request):
    todos = Todo.objects.all()
    form = TodoForm()
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('todo_list')
    return render(request, 'todo/todo_list.html', {'todos': todos, 'form': form})

def toggle_todo(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        todo.completed = not todo.completed
        todo.save()
    return redirect('todo_list')

def delete_todo(request, pk):
    todo = get_object_or_404(Todo, pk=pk)
    if request.method == 'POST':
        todo.delete()
    return redirect('todo_list')