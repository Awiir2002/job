from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings


def send_welcome_email(user):
    """
    Send welcome email to new users
    """
    subject = 'Welcome to Smart Job Portal!'
    message = f'''
    Hi {user.username},
    
    Welcome to Smart Job Portal! We're excited to have you on board.
    
    {'Start your job search and find your dream job today!' if user.is_seeker else 'Start posting jobs and find the perfect candidates today!'}
    
    Best regards,
    Smart Job Portal Team
    '''
    
    send_mail(
        subject,
        message,
        'noreply@smartjobportal.com',
        [user.email],
        fail_silently=True,
    )


def send_application_notification(application):
    """
    Send email notification to employer when a new application is received
    """
    subject = f'New Application for: {application.job.title}'
    message = f'''
    Hi {application.job.employer.username},
    
    You have received a new application from {application.applicant.email} for the job: {application.job.title}.
    
    Login to your dashboard to view the application and resume.
    
    Best regards,
    Smart Job Portal Team
    '''
    
    send_mail(
        subject,
        message,
        'noreply@smartjobportal.com',
        [application.job.employer.email],
        fail_silently=True,
    )


def send_status_update_notification(application):
    """
    Send email notification to applicant when their application status is updated
    """
    subject = f'Application Status Update: {application.job.title}'
    message = f'''
    Hi {application.applicant.username},
    
    The status of your application for {application.job.title} has been updated to: {application.get_status_display()}.
    
    Login to your dashboard to view more details.
    
    Best regards,
    Smart Job Portal Team
    '''
    
    send_mail(
        subject,
        message,
        'noreply@smartjobportal.com',
        [application.applicant.email],
        fail_silently=True,
    ) 


def send_job_status_update(job):
    """
    Notify employer when job status changes
    """
    subject = f'Job Posting Status Update: {job.title}'
    
    if job.status == 'approved':
        message = f'''
        Hi {job.employer.username},
        
        Your job posting "{job.title}" has been approved and is now visible to job seekers.
        
        Best regards,
        Smart Job Portal Team
        '''
    elif job.status == 'rejected':
        message = f'''
        Hi {job.employer.username},
        
        Your job posting "{job.title}" was not approved.
        
        Admin notes: {job.admin_notes or "No specific reason provided."}
        
        Please review and update your posting before submitting again.
        
        Best regards,
        Smart Job Portal Team
        '''
    else:
        message = f'''
        Hi {job.employer.username},
        
        Your job posting "{job.title}" status has been updated to: {job.get_status_display()}.
        
        Best regards,
        Smart Job Portal Team
        '''
    
    send_mail(
        subject,
        message,
        'noreply@smartjobportal.com',
        [job.employer.email],
        fail_silently=True,
    ) 