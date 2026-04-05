from django import forms


class PersonForm(forms.Form):
    name = forms.CharField(max_length=100)
    # age is an optional field as required is set to False
    # bydefault all fields are required is true in django forms
    age = forms.IntegerField(label='Age', required=False) 

    job = forms.CharField(label='Job', max_length=100)