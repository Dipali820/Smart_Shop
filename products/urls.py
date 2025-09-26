from django.urls import path
from .views import *

urlpatterns = [
    path('addproduct/', addproduct_view, name='addproduct'),
    path('editproduct/<int:pk>/', editproduct_view, name='editproduct'),
    path('deleteproduct/<int:p_id>/', deleteproduct, name='deleteproduct'),
    path('productlist/', productlist_view, name='productlist'),
]
