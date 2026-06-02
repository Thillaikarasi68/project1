from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Company

@login_required
def my_company(request):
    if not request.user.is_recruiter:
        return redirect('dashboard:home')
    
    company = getattr(request.user.recruiter_profile, 'company', None)
    return render(request, 'companies/my_company.html', {'company': company})

@login_required
def edit_company(request):
    if not request.user.is_recruiter:
        return redirect('dashboard:home')
    
    company = getattr(request.user.recruiter_profile, 'company', None)
    
    if request.method == 'POST':
        if company:
            # Update existing company
            company.name = request.POST.get('name')
            company.description = request.POST.get('description')
            company.website = request.POST.get('website')
            company.location = request.POST.get('location')
            company.industry = request.POST.get('industry')
            if request.FILES.get('logo'):
                company.logo = request.FILES.get('logo')
            company.save()
            messages.success(request, "Company details updated!")
        else:
            # Create new company
            Company.objects.create(
                recruiter=request.user.recruiter_profile,
                name=request.POST.get('name'),
                description=request.POST.get('description'),
                website=request.POST.get('website'),
                location=request.POST.get('location'),
                industry=request.POST.get('industry'),
                logo=request.FILES.get('logo')
            )
            messages.success(request, "Company profile created!")
        return redirect('companies:my_company')
        
    return render(request, 'companies/company_form.html', {'company': company})
