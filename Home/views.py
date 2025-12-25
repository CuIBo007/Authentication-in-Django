from django.shortcuts import render , redirect , HttpResponse
# Create your views here.
from django.contrib.auth.models import User #this is imported to create user

#the line below is imported to authenticate user during login
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required

# password for user test1 is aserty123@

@login_required(login_url='login')
def index(request):
    return render(request, 'index.html')

def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        if password != confirm_password:
            return HttpResponse("Passwords must match")
        if User.objects.filter(username=username).exists():
            return HttpResponse("Username already exists")
        myuser = User.objects.create_user(username=username, password=password)
        myuser.save()
        return redirect('login')

    return render(request, 'signup.html')

def login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        pass1 = request.POST.get("password")
        user = authenticate(username=username, password=pass1)
        if user is not None:
            auth_login(request, user)
            return redirect('home')
        return HttpResponse("Invalid credentials")

    return render(request, 'login.html')


def logout(request):
    # Only allow logout via POST to avoid CSRF/logged-in state confusion.
    if request.method == 'POST':
        auth_logout(request)
        return redirect('login')
    # For non-POST requests, redirect to home (or login) rather than performing logout.
    return redirect('home')
    