from django.urls import path
from . import views

app_name = 'applications'

urlpatterns = [
    path('apply/<int:job_id>/', views.apply_job, name='apply'),
    path('history/', views.application_history, name='history'),
    path('manage/', views.manage_applications, name='manage'),
    path('update-status/<int:pk>/', views.update_status, name='update_status'),
]
