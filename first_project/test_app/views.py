import re

from django.shortcuts import render
from django.shortcuts import redirect

# Create your views here.
from .models import Employee
from .forms import EmpForm



def emp_list(request):
    print(dir(request))
    print(request.META.get('CSRF_TOKEN'))
    employees = Employee.objects.all()
    return render(request, 'employee/emp_list.html', {'employees': employees})


def emp_create(request):
    form = EmpForm(request.POST or None)
    print(request.META.get('CSRF_TOKEN'))

    if request.method == 'POST'  and form.is_valid():
        form.save()
        return redirect('emp_list')
    return render(request, 'employee/emp_create.html', {'form' : form})


def emp_update(request, pk):
    employee = Employee.objects.get(pk=pk)
    if not employee:
        return redirect('emp_list', {'message': 'Employee not found'})
    
    form = EmpForm(request.POST or None, instance=employee)
    if request.method == 'POST'  and form.is_valid():
        form.save()
        return redirect('emp_list')
    return render(request, 'employee/emp_update.html', {'form' : form,  'employee' : employee})

def emp_delete(request, pk):
    employee = Employee.objects.get(pk=pk)
    if request.method == 'POST':
        employee.delete()
        return redirect('emp_list')
    return render(request, 'employee/confirm_delete.html', {'employee' : employee})
