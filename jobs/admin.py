from django.contrib import admin
from .models import Job, SavedJob

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ('title', 'company', 'job_type', 'location', 'is_active', 'created_at')
    list_filter = ('job_type', 'is_active', 'location_type')
    search_fields = ('title', 'description', 'required_skills')

admin.site.register(SavedJob)
