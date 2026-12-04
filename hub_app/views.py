from django.shortcuts import render, redirect
from django.contrib.auth.models import auth
from django.contrib.auth import authenticate
from django.contrib.auth.decorators import login_required
from .forms import CreateUserForm, LoginForm


# Page 0: Registration, Login, Logout & Profile
def register(request):
    form = CreateUserForm()
    if request.method == "POST":
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("my-login")
    context = {'registerform': form}
    return render(request, 'hub_app/register.html', context)


def my_login(request):
    form = LoginForm()
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth.login(request, user)
                return redirect("home")
    context = {'loginform': form}
    return render(request, 'hub_app/my-login.html', context)


def user_logout(request):
    auth.logout(request)
    return redirect("my-login")


@login_required(login_url="my-login")
def profile_page(request):
    return render(request, 'hub_app/profile.html')


# Page 1: Home
@login_required(login_url="my-login")
def home_page(request):
    return render(request, 'hub_app/index.html')


# Page 2: Class Topics
@login_required(login_url="my-login")
def topics_page(request):
    return render(request, 'hub_app/topics.html')


@login_required(login_url="my-login")
def topic_detail(request, week_num):
    return render(request, 'hub_app/topic_detail.html')


# Page 3: Class Examples
@login_required(login_url="my-login")
def examples_page(request):
    return render(request, 'hub_app/examples.html')


# Page 4: File Repositories
@login_required(login_url="my-login")
def repositories_page(request):
    return render(request, 'hub_app/repositories.html')


@login_required(login_url="my-login")
def folder_detail(request, folder_id):
    return render(request, 'hub_app/folder_detail.html')


# Page 5: Assignments & Weighted Grade Calculator
@login_required(login_url="my-login")
def assignments_page(request):
    return render(request, 'hub_app/assignments.html')

