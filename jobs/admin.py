from django.contrib import admin
from .models import Job, Application


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    """
    Admin class for Job model
    """
    list_display = ('title', 'employer', 'location', 'salary', 'status', 'is_active', 'created_at')
    list_filter = ('status', 'is_active', 'created_at')
    search_fields = ('title', 'description', 'location', 'employer__username')
    date_hierarchy = 'created_at'
    actions = ['approve_jobs', 'reject_jobs']
    
    def approve_jobs(self, request, queryset):
        queryset.update(status='approved')
        self.message_user(request, f"{queryset.count()} jobs have been approved.")
    approve_jobs.short_description = "Approve selected jobs"
    
    def reject_jobs(self, request, queryset):
        queryset.update(status='rejected')
        self.message_user(request, f"{queryset.count()} jobs have been rejected.")
    reject_jobs.short_description = "Reject selected jobs"


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    """
    Admin class for Application model
    """
    list_display = ('job', 'applicant', 'status', 'applied_at')
    list_filter = ('status', 'applied_at')
    search_fields = ('job__title', 'applicant__username', 'applicant__email')
    date_hierarchy = 'applied_at'
