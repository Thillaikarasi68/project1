from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('', views.JobListView.as_view(), name='list'),
    path('<int:pk>/', views.JobDetailView.as_view(), name='detail'),
    path('post/', views.JobCreateView.as_view(), name='post'),
    path('<int:pk>/edit/', views.JobUpdateView.as_view(), name='edit'),
    path('<int:pk>/delete/', views.JobDeleteView.as_view(), name='delete'),
    path('<int:pk>/save/', views.save_job, name='save'),
]
