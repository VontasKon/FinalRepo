from django.shortcuts import render, redirect
from django.contrib import messages
from accounts.permissions import administrator_required
from .forms import ProductForm, EmployeeForm
@administrator_required
def add_product(request):
    form = ProductForm(prefix='product')
    employee_form = EmployeeForm(prefix='employee')
    if request.method == 'POST':
        if 'add_product' in request.POST:
            form = ProductForm(
                request.POST,
                request.FILES,
                prefix='product'
            )
            if form.is_valid():
                form.save()
                messages.success(
                    request,
                    'Product added successfully!'
                )
                return redirect('management:index')
        elif 'add_employee' in request.POST:
            employee_form = EmployeeForm(
                request.POST,
                request.FILES,
                prefix='employee'
            )
            if employee_form.is_valid():
                employee_form.save()
                messages.success(
                    request,
                    'Employee added successfully!'
                )
                return redirect('management:index')
    context = {
        'form': form,
        'employee_form': employee_form,
    }
    return render(
        request,
        'management/add_product.html',
        context
    )