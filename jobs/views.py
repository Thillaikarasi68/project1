from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from django.db.models import Q
from .models import Job, SavedJob
from companies.models import Company

class JobListView(ListView):
    model = Job
    template_name = 'jobs/job_list.html'
    context_object_name = 'jobs'
    paginate_by = 10

    def get_queryset(self):
        queryset = Job.objects.filter(is_active=True).order_by('-created_at')
        query = self.request.GET.get('q')
        location = self.request.GET.get('location')
        job_type = self.request.GET.get('job_type')
        
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) | 
                Q(description__icontains=query) |
                Q(required_skills__icontains=query)
            )
        if location:
            queryset = queryset.filter(location__icontains=location)
        if job_type:
            queryset = queryset.filter(job_type=job_type)
            
        return queryset

class JobDetailView(DetailView):
    model = Job
    template_name = 'jobs/job_detail.html'

class JobCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Job
    template_name = 'jobs/job_form.html'
    fields = [
        'title', 'description', 'required_skills', 'salary_range', 
        'experience_required', 'job_type', 'location', 'location_type', 'deadline'
    ]

    def form_valid(self, form):
        form.instance.company = self.request.user.recruiter_profile.company
        return super().form_valid(form)

    def test_func(self):
        return self.request.user.is_recruiter and hasattr(self.request.user.recruiter_profile, 'company')

    def get_success_url(self):
        return reverse_lazy('jobs:detail', kwargs={'pk': self.object.pk})

class JobUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Job
    template_name = 'jobs/job_form.html'
    fields = [
        'title', 'description', 'required_skills', 'salary_range', 
        'experience_required', 'job_type', 'location', 'location_type', 'deadline', 'is_active'
    ]

    def test_func(self):
        job = self.get_object()
        return self.request.user.is_recruiter and job.company.recruiter.user == self.request.user

class JobDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Job
    template_name = 'jobs/job_confirm_delete.html'
    success_url = reverse_lazy('dashboard:home')

    def test_func(self):
        job = self.get_object()
        return self.request.user.is_recruiter and job.company.recruiter.user == self.request.user

def save_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    saved_job, created = SavedJob.objects.get_or_create(user=request.user, job=job)
    if not created:
        saved_job.delete()
        messages.info(request, "Job removed from saved items.")
    else:
        messages.success(request, "Job saved!")
    return redirect('jobs:detail', pk=pk)
