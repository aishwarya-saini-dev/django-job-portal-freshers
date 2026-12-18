from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Job, Application
from .forms import FresherRegisterForm, JobApplicationForm

def register(request):
    if request.method == 'POST':
        form = FresherRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Registration successful! Welcome to Fresher Job Portal.")
            return redirect('job_list')
    else:
        form = FresherRegisterForm()
    return render(request, 'portal/register.html', {'form': form})

def job_list(request):
    query = request.GET.get('q', '').strip()
    jobs = Job.objects.order_by('-created_at')
    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) |
            Q(company_name__icontains=query) |
            Q(location__icontains=query) |
            Q(description__icontains=query)
        )
    return render(request, 'portal/job_list.html', {'jobs': jobs, 'query': query})

def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk)
    already_applied = False
    if request.user.is_authenticated:
        already_applied = Application.objects.filter(job=job, applicant=request.user).exists()
    return render(request, 'portal/job_detail.html', {
        'job': job,
        'already_applied': already_applied
    })

@login_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.info(request, "You have already applied for this job.")
        return redirect('job_detail', pk=job.pk)

    if request.method == 'POST':
        form = JobApplicationForm(request.POST, request.FILES)
        if form.is_valid():
            app_obj = form.save(commit=False)
            app_obj.job = job
            app_obj.applicant = request.user
            app_obj.save()
            messages.success(request, f"Application submitted for {job.title}!")
            return redirect('my_applications')
    else:
        initial_data = {
            'full_name': request.user.get_full_name() or request.user.username,
            'email': request.user.email,
        }
        form = JobApplicationForm(initial=initial_data)
    return render(request, 'portal/apply_job.html', {'form': form, 'job': job})

@login_required
def my_applications(request):
    applications = Application.objects.filter(applicant=request.user).select_related('job').order_by('-applied_at')
    return render(request, 'portal/my_applications.html', {'applications': applications})