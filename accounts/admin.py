from django.contrib import admin
from .models import User, JobSeekerProfile, RecruiterProfile, Notification

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'is_jobseeker', 'is_recruiter', 'is_staff')
    list_filter = ('is_jobseeker', 'is_recruiter', 'is_staff')

admin.site.register(JobSeekerProfile)
admin.site.register(RecruiterProfile)
admin.site.register(Notification)
