from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from customer.models import CustomerModel
from customer.forms import CustForm

# ------------------------------
# Customer List with modals
# ------------------------------
def customer_list(request):
    customers = CustomerModel.objects.all()
    forms = {c.id: CustForm(instance=c) for c in customers}  # forms for Edit modals
    add_form = CustForm()  # form for Add modal
    return render(request, 'customer/custlist.html', {
        'customers': customers,
        'forms': forms,
        'add_form': add_form,
    })

# ------------------------------
# Add new customer
# ------------------------------
def add_customer(request):
    if request.method == 'POST':
        form = CustForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer added successfully!")
            return redirect('customer_list')
        else:
            # show Add modal if validation fails
            customers = CustomerModel.objects.all()
            return render(request, 'customer/custlist.html', {
                'customers': customers,
                'add_form': form,
                'show_add_modal': True
            })
    return redirect('customer_list')

# ------------------------------
# Edit customer
# ------------------------------
def edit_customer(request, customer_id):
    customer = get_object_or_404(CustomerModel, id=customer_id)
    if request.method == 'POST':
        form = CustForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer updated successfully!")
            return redirect('customer_list')
        else:
            # show Edit modal if validation fails
            customers = CustomerModel.objects.all()
            forms = {c.id: CustForm(instance=c) for c in customers}
            forms[customer.id] = form
            add_form = CustForm()
            return render(request, 'customer/custlist.html', {
                'customers': customers,
                'forms': forms,
                'add_form': add_form,
                'show_edit_modal': customer.id
            })
    return redirect('customer_list')

# ------------------------------
# Delete customer
# ------------------------------
def delete_customer(request, customer_id):
    customer = get_object_or_404(CustomerModel, id=customer_id)
    if request.method == 'POST':
        customer.delete()
        messages.success(request, "Customer deleted successfully!")
        return redirect('customer_list')
    # Delete directly on GET
    customer.delete()
    messages.success(request, "Customer deleted successfully!")
    return redirect('customer_list')
