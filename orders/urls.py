from orders import urls
from django.urls import path
from .views import *

urlpatterns = [
    path('orderlist/', OrderListView.as_view(), name="orderlist"),
    path('ordercreate/', OrderCreateView.as_view(), name='ordercreate'),
    path('orderupdate/<int:pk>/', OrderUpdateView.as_view(), name='orderupdate'),
    path('orderdelete/<int:pk>/', OrderDeleteView.as_view(), name='orderdelete'),
]
