from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.shortcuts import redirect
from .models import OrderModel
from .forms import OrderForm

class OrderListView(ListView):
    model = OrderModel
    template_name = 'orders/order_list.html'
    context_object_name = 'orders'

class OrderCreateView(CreateView):
    model = OrderModel
    form_class = OrderForm
    template_name = 'orders/order_form.html'
    success_url = reverse_lazy('orderlist')

class OrderUpdateView(UpdateView):
    model = OrderModel
    form_class = OrderForm
    template_name = 'orders/order_form.html'
    success_url = reverse_lazy('orderlist')


class OrderDeleteView(DeleteView):
    model = OrderModel
    success_url = reverse_lazy('orderlist')

    def get(self, request, *args, **kwargs):
        """Prevent GET request from rendering confirmation page"""
        return redirect('orderlist')