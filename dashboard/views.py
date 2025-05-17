from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Count

from jobs.models import Job, Application


@login_required
def index(request):
    """
    Index view that redirects to appropriate dashboard based on user role
    """
    if request.user.is_employer:
        return redirect('dashboard:employer')
    elif request.user.is_seeker:
        return redirect('dashboard:seeker')
    else:
        messages.warning(request, 'You must be an employer or job seeker to access a dashboard.')
        return redirect('home')


@login_required
def employer_dashboard(request):
    """
    Dashboard for employers to manage their job listings and applications
    """
    if not request.user.is_employer:
        messages.error(request, 'You must be an employer to access this dashboard.')
        return redirect('home')
    
    # Get jobs with application count
    jobs = Job.objects.filter(employer=request.user) \
               .annotate(application_count=Count('applications')) \
               .order_by('-created_at')
    
    # Get recent applications across all jobs
    recent_applications = Application.objects.filter(job__employer=request.user) \
                                   .select_related('job', 'applicant') \
                                   .order_by('-applied_at')[:5]
    
    return render(request, 'dashboard/employer.html', {
        'jobs': jobs,
        'recent_applications': recent_applications,
        'total_jobs': jobs.count(),
        'active_jobs': jobs.filter(is_active=True).count(),
        'total_applications': Application.objects.filter(job__employer=request.user).count(),
        'email_verified': request.user.email_verified
    })


@login_required
def seeker_dashboard(request):
    """
    Dashboard for job seekers to view their job applications
    """
    if not request.user.is_seeker:
        messages.error(request, 'You must be a job seeker to access this dashboard.')
        return redirect('home')
    
    # Get applications made by the user
    applications = Application.objects.filter(applicant=request.user) \
                              .select_related('job', 'job__employer') \
                              .order_by('-applied_at')
    
    return render(request, 'dashboard/seeker.html', {
        'applications': applications,
        'total_applications': applications.count(),
        'pending_applications': applications.filter(status='pending').count(),
        'accepted_applications': applications.filter(status='accepted').count(),
        'email_verified': request.user.email_verified
    })


@login_required
def employer_job_applications(request, job_id):
    """
    View for employers to see applications for a specific job
    """
    if not request.user.is_employer:
        messages.error(request, 'You must be an employer to access this page.')
        return redirect('home')
    
    job = get_object_or_404(Job, pk=job_id, employer=request.user)
    applications = job.applications.all().select_related('applicant').order_by('-applied_at')
    
    return render(request, 'dashboard/job_applications.html', {
        'job': job,
        'applications': applications
    })


@login_required
def update_application_status(request, application_id, status):
    """
    View for employers to update application status
    """
    if not request.user.is_employer:
        messages.error(request, 'You must be an employer to update application status.')
        return redirect('home')
    
    application = get_object_or_404(Application, pk=application_id, job__employer=request.user)
    
    # Validate status
    valid_statuses = [status_choice[0] for status_choice in Application.STATUS_CHOICES]
    if status not in valid_statuses:
        messages.error(request, 'Invalid status.')
        return redirect('dashboard:employer')
    
    # Update status
    application.status = status
    application.save()
    
    messages.success(request, f'Application status updated to {application.get_status_display()}.')
    return redirect('dashboard:job_applications', job_id=application.job.id)
