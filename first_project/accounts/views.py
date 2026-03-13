from django.shortcuts import render
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import *

def registration(request):
    if request.method == 'POST':
        form  = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('emp_list')
    else:
        form = RegistrationForm()
        print(form.errors)
    return render(request, 'auth/registration.html', {'form' : form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        print(user)
        if user is not None: 
            login(request, user)
            return redirect('emp_list')
        else:
            return render(request, 'auth/login.html')
    return render(request, 'auth/login.html', )


@login_required
def logout_view(request):
    logout(request)
    return redirect('login')