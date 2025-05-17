from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    path('', views.JobListView.as_view(), name='list'),
    path('<int:pk>/', views.JobDetailView.as_view(), name='detail'),
    path('create/', views.JobCreateView.as_view(), name='create'),
    path('<int:pk>/update/', views.JobUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.JobDeleteView.as_view(), name='delete'),
    path('<int:job_id>/apply/', views.apply_to_job, name='apply'),
    path('application/<int:application_id>/resume/', views.resume_preview, name='resume_preview'),
    path('application/<int:application_id>/pdf/', views.serve_pdf_file, name='serve_pdf'),
] 