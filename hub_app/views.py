from django.shortcuts import render, redirect  # Renders HTML templates and redirects routes (replaces Flask's render_template and redirect)
from django.contrib.auth.models import auth  # session login/logout manager (replaces Flask's session['loggedin'] dictionary)
from django.contrib.auth import authenticate  # Verifies username + hashed password (replaces Flask's check_password_hash)
from django.contrib.auth.decorators import login_required  # Blocks unauthenticated visitors (replaces @login_required decorator)
from django.contrib import messages  # alert banner system (replaces Flask's flash() and get_flashed_messages)
from .forms import CreateUserForm, LoginForm  # Imports validation forms from forms.py


# Page 0: Registration, Login, Logout & Profile
def register(request):  # Does New Student Registration form submission (replaces Flask's @app.route('/register')
    if request.method == "POST":  # Checks if the registration form was submitted via POST
        form = CreateUserForm(request.POST)  # connects username, email, and password to CreateUserForm
        if form.is_valid():  #  Runs all validation for (3-20 alphanumeric username, unique email, 8+ password)
            form.save()  # Hashes password and inserts new user into auth_user table 
            messages.success(request, "You have successfully registered! You can now log in.")  
            return redirect("my-login")  
        else:  
            for field_errors in form.errors.values():  # Loops through validation errors returned by CreateUserForm
                for error in field_errors:  # Extracts the error string ("Username must be 3 to 20 letters and numbers!")
                    messages.error(request, error)  # Sends red error banner to template 
    return redirect("my-login")  # Keeps everything on a single side-by-side my-login.html page


def my_login(request):  # Displays side-by-side login/register page and processes login (replaces Flask's @app.route('/') login on Slide 32-33)
    if request.user.is_authenticated: 
        return redirect("home") 

    login_form = LoginForm()  #  Creates empty login form for GET requests
    register_form = CreateUserForm()  # Creates empty registration form for GET requests

    if request.method == "POST":  # Checks if the User Login form was submitted
        login_form = LoginForm(request.POST)  # Reads submitted username and password
        if login_form.is_valid():  # Confirms both fields were filled out
            username = login_form.cleaned_data.get('username').strip()  
            password = login_form.cleaned_data.get('password')  
            user = authenticate(request, username=username, password=password)  # Checks database & hashed password 
            if user is not None:  #True if username exists and password matches
                auth.login(request, user)  # Starts logged-in session 
                return redirect("home")  # Redirects to Page 1 
            else:  
                messages.error(request, "Incorrect username or password!")  

    context = {'loginform': login_form, 'registerform': register_form}  # Passes both forms to our side-by-side template
    return render(request, 'hub_app/my-login.html', context)  # loads Page 0


def user_logout(request):  # Logs user out and clears session 
    auth.logout(request)  # Clears user session 
    messages.success(request, "You have been logged out.")  
    return redirect("my-login") 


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


