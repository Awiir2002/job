from django import forms
from django.utils import timezone
from datetime import timedelta
from .models import Job, Application


class JobForm(forms.ModelForm):
    """
    Form for creating and editing job listings
    """
    salary = forms.CharField(
        widget=forms.NumberInput(attrs={'class': 'form-control', 'min': '0', 'step': '1000'}),
        help_text="Enter annual salary amount in dollars (numbers only)"
    )
    
    class Meta:
        model = Job
        fields = ['title', 'description', 'location', 'salary', 'is_active']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }


class JobSearchForm(forms.Form):
    """
    Form for searching and filtering jobs
    """
    # Basic search fields
    query = forms.CharField(
        required=False, 
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Search jobs...', 'class': 'form-control px-4 py-2 border rounded-lg'})
    )
    
    location = forms.CharField(
        required=False, 
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Location', 'class': 'form-control px-4 py-2 border rounded-lg'})
    )
    
    # Salary range filters
    min_salary = forms.IntegerField(
        required=False, 
        label='Min Salary',
        widget=forms.NumberInput(attrs={'placeholder': 'Min salary', 'class': 'form-control px-4 py-2 border rounded-lg', 'min': '0'})
    )
    
    max_salary = forms.IntegerField(
        required=False, 
        label='Max Salary',
        widget=forms.NumberInput(attrs={'placeholder': 'Max salary', 'class': 'form-control px-4 py-2 border rounded-lg', 'min': '0'})
    )
    
    # Date posted filter
    DATE_CHOICES = (
        ('', 'Any time'),
        ('1', 'Last 24 hours'),
        ('7', 'Last week'),
        ('30', 'Last month'),
    )
    
    date_posted = forms.ChoiceField(
        required=False,
        choices=DATE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control px-4 py-2 border rounded-lg'})
    )
    
    # Job status filter (for admins/employers)
    STATUS_CHOICES = (
        ('', 'Any status'),
        ('approved', 'Approved'),
        ('pending', 'Pending Approval'),
    )
    
    status = forms.ChoiceField(
        required=False,
        choices=STATUS_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control px-4 py-2 border rounded-lg'})
    )


class ApplicationForm(forms.ModelForm):
    """
    Form for job applications
    """
    class Meta:
        model = Application
        fields = ['resume', 'cover_letter']
        widgets = {
            'resume': forms.FileInput(attrs={'class': 'form-control'}),
            'cover_letter': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }
        
    def clean_resume(self):
        resume = self.cleaned_data.get('resume')
        if resume:
            # Validate file type
            file_extension = resume.name.split('.')[-1].lower()
            if file_extension not in ['pdf', 'doc', 'docx']:
                raise forms.ValidationError("Only PDF, DOC, or DOCX files are allowed for resumes.")
            
            # Validate file size (max 5MB)
            if resume.size > 5 * 1024 * 1024:
                raise forms.ValidationError("File size must be under 5MB.")
                
        return resume 