from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import auth
from django.contrib.auth import authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import CreateUserForm, LoginForm
from .models import Folder, CodeFile


# Page 0: Registration, Login, Logout & Profile
def register(request):
    if request.method == "POST":
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "You have successfully registered! You can now log in.")
            return redirect("my-login")
        else:
            for field_errors in form.errors.values():
                for error in field_errors:
                    messages.error(request, error)
    return redirect("my-login")


def my_login(request):
    if request.user.is_authenticated:
        return redirect("home")

    login_form = LoginForm()
    register_form = CreateUserForm()

    if request.method == "POST":
        login_form = LoginForm(request.POST)
        if login_form.is_valid():
            username = login_form.cleaned_data.get('username').strip()
            password = login_form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                auth.login(request, user)
                return redirect("home")
            else:
                messages.error(request, "Incorrect username or password!")

    context = {'loginform': login_form, 'registerform': register_form}
    return render(request, 'hub_app/my-login.html', context)


def user_logout(request):
    auth.logout(request)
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




