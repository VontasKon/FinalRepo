from django.shortcuts import render
from .models import Employee
def about_page(request):
    employees = Employee.objects.all().order_by('id')
    context = {
        'employees': employees,
    }

    return render(
        request,
        'about/about.html',
        context
    )
