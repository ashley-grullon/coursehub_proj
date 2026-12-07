from django.shortcuts import render, redirect, get_object_or_404  # Renders HTML templates and redirects routes 
from django.contrib.auth.models import auth  # session login/logout manager 
from django.contrib.auth import authenticate  # Verifies username + hashed password 
from django.contrib.auth.decorators import login_required  # Blocks unauthenticated visitors 
from django.contrib import messages  # alert banner system 
from .forms import CreateUserForm, LoginForm  # Imports validation forms from forms.py
from .models import Folder, CodeFile



# Page 0: Registration, Login, Logout & Profile
def register(request):  # Does New Student Registration form submission 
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


def my_login(request):  # Displays side-by-side login/register page and processes login 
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
    if request.method == "POST":
        form_type = request.POST.get("form_type")

        if form_type == "create_folder":
            new_folder_name = request.POST.get("folder_name", "").strip()
            if new_folder_name:
                Folder.objects.create(user=request.user, name=new_folder_name)
                messages.success(request, f'Folder "{new_folder_name}" created!')
            else:
                messages.error(request, "Please enter a folder name.")
            return redirect("repositories")

        elif form_type == "upload_file":
            selected_folder_id = request.POST.get("folder_id")
            uploaded_code_file = request.FILES.get("code_file")

            if selected_folder_id and uploaded_code_file:
                chosen_folder = get_object_or_404(Folder, id=selected_folder_id, user=request.user)
                CodeFile.objects.create(
                    folder=chosen_folder,
                    file_name=uploaded_code_file.name,
                    code_file=uploaded_code_file
                )
                messages.success(request, f'Uploaded "{uploaded_code_file.name}" to {chosen_folder.name}!')

            else:
                messages.error(request, "Please select a folder and choose a file to upload.")
            return redirect("repositories")
        
        elif form_type == "rename_folder":
            selected_folder_id = request.POST.get("folder_id")
            updated_folder_name = request.POST.get("new_folder_name", "").strip()
            if selected_folder_id and updated_folder_name:
                chosen_folder = get_object_or_404(Folder, id=selected_folder_id, user=request.user)
                chosen_folder.name = updated_folder_name
                chosen_folder.save()
                messages.success(request, f'Folder renamed to "{updated_folder_name}"!')
            else:
                messages.error(request, "Please enter a new folder name.")
            return redirect("repositories")

        elif form_type == "delete_folder":
            selected_folder_id = request.POST.get("folder_id")
            if selected_folder_id:
                chosen_folder = get_object_or_404(Folder, id=selected_folder_id, user=request.user)
                deleted_name = chosen_folder.name
                chosen_folder.delete()
                messages.success(request, f'Folder "{deleted_name}" deleted.')
            return redirect("repositories")

    all_folders = Folder.objects.filter(user=request.user).order_by("name")
    all_files = CodeFile.objects.filter(folder__user=request.user)
    context = {
        "folders": all_folders,
        "files": all_files,
    }
    return render(request, "hub_app/repositories.html", context)

@login_required(login_url="my-login")
def folder_detail(request, folder_id):
    return render(request, 'hub_app/folder_detail.html')


# Page 5: Assignments & Weighted Grade Calculator
@login_required(login_url="my-login")
def assignments_page(request):
    return render(request, 'hub_app/assignments.html')


