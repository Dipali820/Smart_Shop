from django  import forms
from customer.models import *
from django.core.validators import *

class CustForm(forms.ModelForm):
    
    class Meta:
        model = CustomerModel
        fields ='__all__'