from django import forms 
from products.models import * 
from django.core.validators import*

def category_validator(c):
    if c not in ["Grocery & Staples", "Packaged Food", "Beverages", "Personal Care", "Home Care", "Baby & Kids Products", "Apparel", 
                 "Kitchen & Dining", "Home & Living", "Stationery & General Merchandise"]:
        raise forms.ValidationError("product category must be  Grocery & Staples, Packaged Food, Beverages, Personal Care, Home Care, Baby & Kids Products, Apparel, Kitchen & Dining, Home & Living, Stationery & General Merchandise")
    else:
        return c

def capitalize_validator(u):
    if not u[0].isupper():
        raise forms.ValidationError("First letter  must be  in capital")
    else:
        return u
    

class ProductForm(forms.ModelForm):
    product_name=forms.CharField(validators=[capitalize_validator,MinLengthValidator(1),MaxLengthValidator(30)])
    category=forms.CharField(validators=[capitalize_validator,category_validator,MinLengthValidator(1),MaxLengthValidator(30)])
    
    
    class Meta:
        model=ProductModel
        fields=['product_name','price','category','stock_quantity','is_available']