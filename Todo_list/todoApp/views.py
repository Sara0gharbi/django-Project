from django.shortcuts import render,get_object_or_404,redirect
from .models import Todo 
from .forms import TodoForm

# def list_view(request):
#     todos=Todo.objects.all()
#     template = loader.get_template('todoApp/list.html')
#     form = TodoForm()
#     context={
#         'todos':todos,
#         "form": form,
#     }
#     return render(request, "todoApp/list.html", context)
    # return HttpResponse(template.render(context,request))

def list_view(request):
    if request.method == "POST":
        form= TodoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("todoApp:list")
    else:
        form=TodoForm() 
    todos = Todo.objects.all().order_by("-created") 
  
    context={
        "todos":todos,
        "form": form,
        "editing": None,
    }
    return render(request,"todoApp/list.html", context)

def edit_View(request,pk):
    task=get_object_or_404(Todo,pk=pk)
    if request.method == "POST":
        form=TodoForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect("todoApp:list")
        
    form = TodoForm(instance=task)
    tasks = Todo.objects.all().order_by("-created")

    context={
        'form': form,
        'tasks': tasks,
        'editing': task
    }
    return render(request, 'todoApp/list.html', context)


def delete_View(request, pk):
    task = get_object_or_404(Todo, pk=pk)
    task.delete()
    return redirect("todoApp:list")

 
# from django.shortcuts import render, redirect, get_object_or_404
# from .models import Todo
# from .forms import TodoForm


# def list_view(request):
#     if request.method == "POST":
#         form = TodoForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect("list")
#     else:
#         form = TodoForm()

#     tasks = Todo.objects.all().order_by("-created")

#     context = {
#         "form": form,
#         "tasks": tasks,
#         "editing": None,
#     }

#     return render(request, "todoApp/list.html", context)


# def edit_View(request, pk):
#     task = get_object_or_404(Todo, pk=pk)

#     if request.method == "POST":
#         form = TodoForm(request.POST, instance=task)

#         if form.is_valid():
#             form.save()
#             return redirect("list")
#     else:
#         form = TodoForm(instance=task)

#     tasks = Todo.objects.all().order_by("-created")

#     context = {
#         "form": form,
#         "tasks": tasks,
#         "editing": task,
#     }

#     return render(request, "todoApp/list.html", context)


# def delete_View(request, pk):
#     task = get_object_or_404(Todo, pk=pk)
#     task.delete()
#     return redirect("list")
