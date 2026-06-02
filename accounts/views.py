from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import JobSeekerRegistrationForm, RecruiterRegistrationForm, UserUpdateForm, JobSeekerProfileForm
from .models import Notification

def register_seeker(request):
    if request.method == 'POST':
        form = JobSeekerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful! Welcome to CareerConnect.")
            return redirect('dashboard:home')
    else:
        form = JobSeekerRegistrationForm()
    return render(request, 'accounts/register_seeker.html', {'form': form})

def register_recruiter(request):
    if request.method == 'POST':
        form = RecruiterRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Recruiter registration successful!")
            return redirect('dashboard:home')
    else:
        form = RecruiterRegistrationForm()
    return render(request, 'accounts/register_recruiter.html', {'form': form})

@login_required
def profile_view(request):
    if request.user.is_jobseeker:
        if request.method == 'POST':
            u_form = UserUpdateForm(request.POST, instance=request.user)
            p_form = JobSeekerProfileForm(request.POST, request.FILES, instance=request.user.seeker_profile)
            if u_form.is_valid() and p_form.is_valid():
                u_form.save()
                p_form.save()
                messages.success(request, "Your profile has been updated!")
                return redirect('accounts:profile')
        else:
            u_form = UserUpdateForm(instance=request.user)
            p_form = JobSeekerProfileForm(instance=request.user.seeker_profile)
        
        return render(request, 'accounts/profile.html', {
            'u_form': u_form,
            'p_form': p_form
        })
    else:
        # Recruiter profile is mostly company profile
        return redirect('companies:my_company')

@login_required
def notifications_view(request):
    notifications = request.user.notifications.all()
    notifications.update(is_read=True)
    return render(request, 'accounts/notifications.html', {'notifications': notifications})

def logout_view(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('accounts:login')
