from django.shortcuts import render, redirect
from django.contrib import messages
from accounts.permissions import administrator_required
from .forms import ProductForm

@administrator_required
def add_product(request):
    if request.method == 'POST':
        form = ProductForm(
            request.POST,
            request.FILES
        )
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Product added successfully!'
            )
            return redirect('management:index')
    else:
        form = ProductForm()
    return render(
        request,
        'management/add_product.html',
        {'form': form}
    )