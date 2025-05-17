from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.index, name='index'),
    path('employer/', views.employer_dashboard, name='employer'),
    path('seeker/', views.seeker_dashboard, name='seeker'),
    path('employer/jobs/<int:job_id>/applications/', views.employer_job_applications, name='job_applications'),
    path('employer/applications/<int:application_id>/status/<str:status>/', views.update_application_status, name='update_application_status'),
] 