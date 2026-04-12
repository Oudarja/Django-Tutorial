from django.db import models


class Person(models.Model):
    def __str__(self):
        return f"{self.id} - {self.name}"


class PriorityChoices(models.IntegerChoices):
    LOW = 1, 'Low'
    MEDIUM = 2, 'Medium'
    HIGH = 3, 'High'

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
    deadline= models.DateTimeField(null=True, blank=True)
    priority=models.IntegerField(choices=PriorityChoices.choices, null=True,blank=True)
    
    # this is a string representation of the model that will be used 
    # in the admin panel and in the shell when we print the todo object.
    def __str__(self):
        return f"{self.id} - {self.title}"



    



