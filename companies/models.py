from django.db import models
from accounts.models import RecruiterProfile

class Company(models.Model):
    recruiter = models.OneToOneField(RecruiterProfile, on_delete=models.CASCADE, related_name='company')
    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='company_logos/', null=True, blank=True)
    description = models.TextField()
    website = models.URLField(blank=True)
    location = models.CharField(max_length=100)
    industry = models.CharField(max_length=100)
    
    def __str__(self):
        return self.name
