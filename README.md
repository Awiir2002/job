[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/xhu30z76)

# Smart Job Portal

A Django-based Job Portal web application where users can register as either Job Seekers or Employers. 

## Features

- Multi-user roles (Employers and Job Seekers)
- Job posting and management by Employers
- Job application with resume uploads for Job Seekers
- User authentication with email verification
- Separate dashboards for different user roles

## Setup Instructions

1. Clone the repository
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Unix/MacOS: `source venv/bin/activate`
4. Install requirements: `pip install -r requirements.txt`
5. Run migrations: `python manage.py migrate`
6. Create superuser: `python manage.py createsuperuser`
7. Run the server: `python manage.py runserver`

## Project Structure

- `accounts`: User authentication and management
- `jobs`: Job listing and application management
- `dashboard`: User-specific dashboards
- `core`: Reusable utilities

---

### **Core Features & Requirements**

#### **1. Multi-App Structure**
- `accounts`: Authentication, User model (with seeker/employer role)
- `jobs`: Job listings, job application logic
- `dashboard`: Employer and job seeker dashboards
- `core`: Reusable utilities like email logic, pagination utils, etc.

---

#### **2. Users and Authentication**
- Custom `User` model with role: `is_employer`, `is_seeker`
- Login, logout, registration, password reset via email
- Email verification on signup using Django's email system

---

#### **3. Jobs Module**
- Job model: title, description, location, salary, etc.
- Employer can CRUD jobs (with ModelForm)
- Job list is paginated for seekers
- Job Seeker can apply to jobs (Form with file upload for resume)
- Relationship: `Job` has FK to `User`, `Application` has FK to `Job` and `User`

---

#### **4. Pagination**
- Paginate job listings
- Handle exceptions: `EmptyPage`, `PageNotAnInteger`

---

#### **5. Views**
- Use both Class Based Views (CBV) and Function Based Views (FBV)
  - CBV: `JobListView`, `JobDetailView`, `JobCreateView`
  - FBV: registration, dashboard, job apply, etc.

---

#### **6. Custom Model Managers**
- In `Job` model:
  - Custom manager for active jobs only
  - `Job.objects.active()` filters only active jobs

---

#### **7. Forms & ModelForms**
- Registration form (with conditional logic for roles)
- Job creation/edit form using ModelForm
- Application form using regular Form (file upload)

---

#### **8. Email Sending**
- Email on:
  - Successful registration (welcome mail)
  - Password reset
  - Application received (to employer)

---

#### **9. Dashboard**
- Employers see their job listings and received applications
- Seekers see the jobs they applied to

---

### **Bonus (Optional Stretch Goals)**
- Admin moderation: admin approves jobs before publishing
- Search & filter jobs (by title, location, etc.)
- Resume preview and download

---

