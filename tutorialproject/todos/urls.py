from django.urls import path

from . import views


urlpatterns=[
    path('hello',views.hello,name='hello'),
    path('hello-python',views.hello_python,name='hello-python'),
    path('hello-html',views.hello_html_view,name='hello-html'),
    # this is a path converter example where we can pass a variable in the url and 
    # it will be passed to the view function as an argument.
    path('hello/<str:name>',views.hello_path,name='hello-path'),
    path('hello-sum/<int:a>/<int:b>',views.hello_sum,name='hello-sum'),
    path('hello-query',views.hello_query,name='hello-query'),
    path('special',views.special_view,name='special-view'),
    path('post-example',views.post_example,name='post-example'),
    path('submit-endpoint',views.submit_view,name='submit'),
    path('submit-form',views.submit_django_form,name='submit-form'),
    path('template-demo',views.template_view,name='template-demo'),
    path('todos',views.todos_view,name='todos'),
    path('person/<int:person_id>',views.person_details,name='person-details'),
    path('delete-todo/<int:todo_id>',views.delete_todo,name='delete-todo'),
]

