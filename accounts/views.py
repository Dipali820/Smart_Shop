from django.shortcuts import render,redirect

#login system
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.



def register_view(request):
    form = UserCreationForm()

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! You can now log in.")
            return redirect("login") 

    return render(request, "registration/register.html", {"form": form})

def login_view(request):
    msg = ""
    
    if request.method == "POST":
        uname = request.POST.get('uname')
        pwd = request.POST.get('password')
        
        user = authenticate(request, username=uname, password=pwd)
        if user:
            login(request, user)
            return redirect("dashboard")
        else:
            msg = "Invalid Username OR Password"

    return render(request, "registration/login.html", {"msg": msg})

def logout_view(request):
    logout(request)
    messages.success(request, "You have successfully logged out.")
    return redirect("login")
  

