from .models import EmployeeModel
from django.contrib import messages
from django import forms

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = EmployeeModel
        fields = '__all__'
