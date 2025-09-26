from django.urls import path
from .views import *

urlpatterns = [
    path('custcreate/', add_customer, name='custcreate'),
    #path('custupdate/<int:pk>/', custupdateview.as_view(), name='custupdate'),
    #path('custdelete/<int:pk>/', custdeleteview.as_view(), name='custdelete'),
    path('editcustomer/<int:p_id>/', edit_customer, name='editcustomer'),
    path('deletec/<int:p_id>/', delete_customer, name='deletecustomer'),
    path('custlist/', customer_list, name='custlist'),
]
