from django.shortcuts import render,redirect
from products.models import ProductModel
from customer.models import CustomerModel
from employees.models import EmployeeModel
from orders.models import OrderModel
from django.contrib.auth.decorators import login_required


@login_required(login_url='/accounts/login/')
def dashboard_view(request):
    total_products = ProductModel.objects.count()
    total_customers = CustomerModel.objects.count()
    total_employees = EmployeeModel.objects.count()
    total_orders = OrderModel.objects.count()
    low_stock = ProductModel.objects.filter(stock_quantity__lt=5).count()

    context = {
        'total_products': total_products,
        'total_customers': total_customers,
        'total_employees': total_employees,
        'total_orders': total_orders,
        'low_stock': low_stock
    }
    return render(request, 'dashboard/dashboard.html',context)

