from django.contrib.auth import login, authenticate, logout
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Song
from django.contrib.auth.decorators import login_required
# Create your views here.
@login_required
def home(request):
    query = request.GET.get('q')

    if query:
        songs = Song.objects.filter(title__icontains=query)
    else:
        songs = Song.objects.all()
    return render(request,'home.html',{'songs':songs})

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        User.objects.create_user(username=username,password=password)
        return redirect('login')
    return render(request,'register.html')

def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('home')
    return render(request,'login.html')

def logout_user(request):
    logout(request)
    return redirect('login')
