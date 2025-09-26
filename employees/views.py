from django.shortcuts import render, redirect, get_object_or_404
from .models import EmployeeModel
from django.contrib import messages
from employees.forms import EmployeeForm

# Employee list
def employee_list(request):
    employees = EmployeeModel.objects.all()
    # Use list of tuples (employee, form) for easier template access
    employee_forms = [(emp, EmployeeForm(instance=emp)) for emp in employees]
    add_form = EmployeeForm()
    return render(request, 'employees/employee_list.html', {
        'employee_forms': employee_forms,
        'add_form': add_form
    })

# Add employee
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee added successfully!")
            return redirect('employee_list')
        else:
            employees = EmployeeModel.objects.all()
            employee_forms = [(emp, EmployeeForm(instance=emp)) for emp in employees]
            return render(request, 'employees/employee_list.html', {
                'employee_forms': employee_forms,
                'add_form': form,
                'show_add_modal': True
            })
    return redirect('employee_list')

# Edit employee
def edit_employee(request, employee_id):
    employee = get_object_or_404(EmployeeModel, id=employee_id)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            messages.success(request, "Employee updated successfully!")
            return redirect('employee_list')
        else:
            employees = EmployeeModel.objects.all()
            employee_forms = [(emp, EmployeeForm(instance=emp)) for emp in employees]
            # Replace the form of the employee being edited
            employee_forms = [
                (emp, form if emp.id == employee.id else f) for emp, f in employee_forms
            ]
            return render(request, 'employees/employee_list.html', {
                'employee_forms': employee_forms,
                'add_form': EmployeeForm(),
                'show_edit_modal': employee.id
            })
    return redirect('employee_list')

# Delete employee
def delete_employee(request, employee_id):
    employee = get_object_or_404(EmployeeModel, id=employee_id)
    employee.delete()
    messages.success(request, "Employee deleted successfully!")
    return redirect('employee_list')
