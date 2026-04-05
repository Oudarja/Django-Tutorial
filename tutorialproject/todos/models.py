from django.db import models

# Create your models here.
# it is a database model that we will use to store the todos in the database.
# It has three fields: title, description and completed. The title is a CharField 
# with a maximum length of 200 characters, the description is a TextField and the
#  completed is a BooleanField with a default value of False. We also have a __str__ 
# method that returns the title of the todo when we print the todo object.
class Todo(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(max_length=1000)
    completed = models.BooleanField(default=False)
    



