from urllib import request

from .models import Todo ,Person
from .forms import PersonForm, TodoForm
from django.shortcuts import redirect, render
from django.http import HttpResponse,HttpResponseNotAllowed

# Create your views here.

def hello(request):
    return HttpResponse("Hello, world. You're at the todos index.")

def hello_python(request):
    return HttpResponse("Hello, Python!")

# when render is used then it looks for the 
# template in the templates folder of the app and then
#  in the subfolder with the same name as the app and then 
# in the html file with the name specified in the render 
# function.
def hello_html_view(request):
    return render(request, 'todos/hello.html')

# this is a path converter example where we can pass a variable in the url and 
# it will be passed to the view function as an argument.
def hello_path(request, name):
    return HttpResponse(f"Hello, {name}!")


def hello_sum(request, a, b):
    return HttpResponse(f"The sum of {a} and {b} is {a + b}.")


def hello_query(request):
    name = request.GET.get('name', 'World')
    return HttpResponse(f"Hello, {name}!")

# how to redirect to another view in django
def special_view(request):
    # redirect to the hello-html view
    # by giving the name of the view as specified in the urls.py file
    return redirect('hello-html')

def submit_view(request):
    return render(request, 'todos/submit.html')


def submit_django_form(request):
    form = PersonForm()
    return render(request, 'todos/submit_form.html', {'form': form})


# this is an example of how to pass context to the template and render
#  it in the template using the context variables.
def template_view(request):
    name = "Tanmoy"
    age = 25
    job = "Software Engineer"
    # context is a dictionary that we can pass to the template and then 
    # we can use the variables in the context in the template to render 
    # the data in the template.
    context = {
        'name': name,
        'age': age,
        'skills': ['Python', 'Django', 'FastAPI','Docker'],
    }
    return render(request, 'todos/template_demo.html', context)


def todos_view(request):
    if request.method == 'POST':
        # handle the post request here
        form=TodoForm(request.POST)

        if form.is_valid():
            form.save()
            return HttpResponse("Todo created successfully!")
    else:
        form=TodoForm()
        todos=Todo.objects.all()
        return render(request, 'todos/todos.html', {'form': form, 'todos': todos})




def person_details(request,person_id):
    person=Person.objects.filter(id=person_id).first()

    return render(request,'todos/person_details.html',{'person': person})

# all are in the above are the views that we have created in the todos app and 
# we will be using these views in the urls.py file of the todos app to map the 
# urls to these views. ALL are these get requests where we client is sending a get
# request to the server and the server is responding with the appropriate response
# based on the view function that is mapped to the url.


# -----------------Now let's see how to handle post request in django-----------------

def post_example(request):
    if request.method == 'POST':
        # handle the post request here
        # make sure to send the post request from the client side using data
        # in the body of the request and not in the url as query parameters
        data = request.POST.get('data')
        return HttpResponse(f"You sent: {data}")
    else:
        return HttpResponseNotAllowed(['POST'], "This view only handles POST requests.")


# using forms in django to handle post request

def post_example(request):
    if request.method == 'POST':
        # handle the post request here
        # make sure to send the post request from the client side using data
        # in the body of the request and not in the url as query parameters
        form = PersonForm(request.POST)

        if form.is_valid():
            name = form.cleaned_data['name']
            age = form.cleaned_data['age']
            job = form.cleaned_data['job']

            return HttpResponse(f"You sent: {name}, {age}, {job}")
    else:
        return HttpResponseNotAllowed(['POST'], "This view only handles POST requests.")



# delete a todo item using post request and form in django

def delete_todo(request, todo_id):
    todo = Todo.objects.filter(id=todo_id).first()
    if todo:
        todo.delete()
        return HttpResponse("Todo deleted successfully!")
    else:
        return HttpResponse("Todo not found.")
    

# def toggle_todo(request, todo_id):
#     todo = Todo.objects.filter(id=todo_id).first()
#     if todo:
#         todo.completed = not todo.completed
#         todo.save()
#         return HttpResponse("Todo toggled successfully!")
#     else:
#         return HttpResponse("Todo not found.")