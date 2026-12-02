from django.shortcuts import render
from django.contrib.auth.models import User
from . models import ProfileData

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
    return render(request, 'register.html')