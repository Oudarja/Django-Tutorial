from django import forms

from .models import Todo


class PersonForm(forms.Form):
    name = forms.CharField(max_length=100)
    # age is an optional field as required is set to False
    # bydefault all fields are required is true in django forms
    age = forms.IntegerField(label='Age', required=False) 

    job = forms.CharField(label='Job', max_length=100)


class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ['title', 'description', 'completed', 'deadline', 'priority']

        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'datetime-local'}),
        }