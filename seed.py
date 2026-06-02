import os
import django
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth import get_user_model
from accounts.models import JobSeekerProfile, RecruiterProfile
from companies.models import Company
from jobs.models import Job

User = get_user_model()

def create_sample_data():
    # Create Recruiter
    recruiter_user, created = User.objects.get_or_create(
        username='google_recruiter',
        email='recruiter@google.com',
        is_recruiter=True
    )
    if created:
        recruiter_user.set_password('pass1234')
        recruiter_user.save()
        rec_profile, _ = RecruiterProfile.objects.get_or_create(user=recruiter_user, phone_number='1234567890')
        
        # Create Company
        Company.objects.create(
            recruiter=rec_profile,
            name='Google',
            description='A global leader in technology.',
            website='https://google.com',
            location='Mountain View, CA',
            industry='Technology'
        )
    
    # Create Job Seeker
    seeker_user, created = User.objects.get_or_create(
        username='john_doe',
        email='john@example.com',
        is_jobseeker=True
    )
    if created:
        seeker_user.set_password('pass1234')
        seeker_user.save()
        JobSeekerProfile.objects.get_or_create(
            user=seeker_user,
            education='BS in Computer Science',
            skills='Python, Django, Bootstrap',
            experience='2 years as Backend Developer'
        )

    # Create Jobs
    company = Company.objects.first()
    if company:
        jobs_data = [
            {
                'title': 'Senior Python Developer',
                'description': 'We are looking for an experienced Python developer to join our team.',
                'required_skills': 'Python, Django, AWS, PostgreSQL',
                'salary_range': '$120k - $150k',
                'experience_required': '5+ years',
                'job_type': 'Full-time',
                'location': 'Remote',
                'location_type': 'Remote',
                'deadline': date.today() + timedelta(days=30)
            },
            {
                'title': 'Frontend Engineer (React)',
                'description': 'Build modern user interfaces with React and TailwindCSS.',
                'required_skills': 'React, JavaScript, CSS3',
                'salary_range': '$100k - $130k',
                'experience_required': '3+ years',
                'job_type': 'Full-time',
                'location': 'New York, NY',
                'location_type': 'Hybrid',
                'deadline': date.today() + timedelta(days=15)
            },
            {
                'title': 'Product Management Intern',
                'description': 'Assis product managers in defining product strategy.',
                'required_skills': 'Analytical skills, Communication',
                'salary_range': '$3k/month',
                'experience_required': 'No experience required',
                'job_type': 'Internship',
                'location': 'San Francisco, CA',
                'location_type': 'On-site',
                'deadline': date.today() + timedelta(days=10)
            }
        ]
        
        for jdata in jobs_data:
            Job.objects.create(company=company, **jdata)
            
    print("Sample data created successfully!")

if __name__ == '__main__':
    create_sample_data()
