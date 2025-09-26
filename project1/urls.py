from django.contrib import admin
from django.urls import path, include
from products.views import *
from customer.views import *
from employees import views
from dashboard.views import *
from orders.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('orders/', include("orders.urls")), 
    path('', include("products.urls")),
    path('', include("customer.urls")),
    path('employees/', include("employees.urls")),
    path('', include("dashboard.urls")),
    path('',include("accounts.urls")),
    path("accounts/", include("accounts.urls"))
]