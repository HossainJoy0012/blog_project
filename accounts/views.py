from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib import messages
from .forms import SignUpForm, LogInForm, UpdateForm
from django.contrib.auth.models import User
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.decorators import login_required

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('homepage')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Account created successfully!")
            return redirect('homepage')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('homepage')
    if request.method == 'POST':
        form = LogInForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Logged in successfully!")
            return redirect('homepage')
    else:
        form = LogInForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully!")
    return redirect('homepage')

def profile(request,pk):
    profile = User.objects.get(pk=pk)
    return render(request, 'profile.html', {'profile':profile})

@login_required
def delete_account(request):
        user = request.user
        request.user.delete()
        messages.success(request, "Your account has been deleted successfully.")
        return redirect('homepage') 

@login_required
def update_profile(request):
    if request.method == 'POST':
        form = UpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile has been updated successfully.")
            return redirect('profile', request.user.pk)
    else:
        form = UpdateForm(instance=request.user)

    return render(request, 'update_profile.html', {'form': form})

@login_required
def change_pass(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Your password was updated successfully!")
            return redirect('profile', request.user.pk)
    else:
        form = PasswordChangeForm(user=request.user)

    return render(request, 'change_pass.html', {'form': form})
