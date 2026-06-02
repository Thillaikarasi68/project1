from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Application
from jobs.models import Job
from accounts.models import Notification

@login_required
def apply_job(request, job_id):
    if not request.user.is_jobseeker:
        messages.error(request, "Only job seekers can apply for jobs.")
        return redirect('jobs:detail', pk=job_id)
    
    job = get_object_or_404(Job, id=job_id)
    
    if Application.objects.filter(user=request.user, job=job).exists():
        messages.warning(request, "You have already applied for this job.")
        return redirect('jobs:detail', pk=job_id)
    
    if request.method == 'POST':
        resume = request.FILES.get('resume') or request.user.seeker_profile.resume
        Application.objects.create(
            user=request.user,
            job=job,
            resume=resume
        )
        # Notify recruiter
        recruiter_user = job.company.recruiter.user
        Notification.objects.create(
            user=recruiter_user,
            message=f"New application received for {job.title} from {request.user.username}."
        )
        messages.success(request, "Application submitted successfully!")
        return redirect('applications:history')
        
    return render(request, 'applications/apply_confirm.html', {'job': job})

@login_required
def application_history(request):
    if not request.user.is_jobseeker:
        return redirect('dashboard:home')
    applications = request.user.applications.all()
    return render(request, 'applications/history.html', {'applications': applications})

@login_required
def manage_applications(request):
    if not request.user.is_recruiter:
        return redirect('dashboard:home')
    
    company = getattr(request.user.recruiter_profile, 'company', None)
    if not company:
        return redirect('companies:edit')
        
    applications = Application.objects.filter(job__company=company)
    return render(request, 'applications/manage.html', {'applications': applications})

@login_required
def update_status(request, pk):
    application = get_object_or_404(Application, pk=pk)
    if application.job.company.recruiter.user != request.user:
        return redirect('dashboard:home')
        
    if request.method == 'POST':
        new_status = request.POST.get('status')
        application.status = new_status
        application.save()
        
        # Notify job seeker
        Notification.objects.create(
            user=application.user,
            message=f"Your application status for {application.job.title} has been updated to {new_status}."
        )
        messages.success(request, f"Status updated to {new_status}")
        
    return redirect('applications:manage')
