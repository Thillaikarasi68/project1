from django.shortcuts import render
from jobs.models import Job

def home(request):
    if request.user.is_authenticated:
        if request.user.is_jobseeker:
            # Job Seeker Dashboard data
            recent_jobs = Job.objects.filter(is_active=True).order_by('-created_at')[:5]
            apps_count = request.user.applications.count()
            saved_count = request.user.saved_jobs.count()
            return render(request, 'dashboard/seeker_home.html', {
                'recent_jobs': recent_jobs,
                'apps_count': apps_count,
                'saved_count': saved_count
            })
        elif request.user.is_recruiter:
            # Recruiter Dashboard data
            company = getattr(request.user.recruiter_profile, 'company', None)
            if company:
                posted_jobs = company.jobs.all()
                total_apps = sum(job.applicants.count() for job in posted_jobs)
                return render(request, 'dashboard/recruiter_home.html', {
                    'posted_jobs': posted_jobs,
                    'total_apps': total_apps,
                    'active_jobs_count': posted_jobs.filter(is_active=True).count()
                })
            else:
                return render(request, 'dashboard/recruiter_home.html', {'no_company': True})
    
    # Static Landing Page for guests
    return render(request, 'dashboard/index.html')
