from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from . models import ProfileData
from django.contrib.auth.decorators import login_required

# Create your views here.
def user_register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        vehicle_registration = request.POST.get('vehicle_registration')

        user = User()
        user.username = full_name
        user.email = email
        user.set_password(password)
        user.save()
        profile_data = ProfileData()
        profile_data.user = user
        profile_data.full_name = full_name
        profile_data.vehicle_registration = vehicle_registration
        profile_data.save()
        return redirect('/user/login/')
    return render(request, 'register.html')

def user_login(request):
    if request.method=='POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        u = User.objects.filter(email__iexact=email).first()
        user = authenticate(request, username=u.username, password=password) if u else None

        if user:
            print(user, "sss")
            login(request, user)
            return redirect('/home/')
    return render(request, 'login.html')

@login_required(login_url='/user/login/')
def user_logout(request):
    logout(request)
    return redirect('/user/login/')

@login_required(login_url='/user/login/')
def home(request):
    return render(request, 'home.html')

