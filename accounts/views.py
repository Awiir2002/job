from django.shortcuts import render, redirect
from django.urls import reverse_lazy, reverse
from django.views.generic import CreateView, TemplateView
from django.contrib.auth import login, authenticate, logout as auth_logout
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.core.mail import EmailMessage
from django.contrib import messages
from django.contrib.auth import get_user_model

from .forms import RegistrationForm, LoginForm
from .tokens import email_verification_token

User = get_user_model()


class UserLoginView(LoginView):
    """
    View for user login
    """
    template_name = 'accounts/login.html'
    form_class = LoginForm
    
    def get_success_url(self):
        """Redirect users based on their role"""
        user = self.request.user
        if user.is_employer:
            return reverse('dashboard:employer')
        elif user.is_seeker:
            return reverse('dashboard:seeker')
        return reverse('home')


class UserLogoutView(LogoutView):
    """
    View for user logout
    """
    next_page = reverse_lazy('home')


class UserRegistrationView(CreateView):
    """
    View for user registration
    """
    template_name = 'accounts/register.html'
    form_class = RegistrationForm
    success_url = reverse_lazy('accounts:registration_success')
    
    def get_initial(self):
        initial = super().get_initial()
        # Pre-select role based on URL parameter
        user_type = self.request.GET.get('type')
        if user_type == 'employer':
            initial['role'] = 'employer'
        elif user_type == 'seeker':
            initial['role'] = 'seeker'
        return initial
    
    def form_valid(self, form):
        user = form.save()
        
        # Send verification email
        self.send_verification_email(user)
        
        return super().form_valid(form)
    
    def send_verification_email(self, user):
        current_site = get_current_site(self.request)
        mail_subject = 'Activate your Smart Job Portal account'
        message = render_to_string('accounts/verification_email.html', {
            'user': user,
            'domain': current_site.domain,
            'uid': urlsafe_base64_encode(force_bytes(user.pk)),
            'token': email_verification_token.make_token(user),
        })
        try:
            email = EmailMessage(mail_subject, message, to=[user.email])
            email.send()
            messages.success(self.request, f'Verification email sent to {user.email}. Please check your inbox to activate your account.')
        except Exception as e:
            messages.error(self.request, f'Error sending verification email: {str(e)}. Please contact support.')


class RegistrationSuccessView(TemplateView):
    """
    View for registration success page
    """
    template_name = 'accounts/registration_success.html'


def activate_account(request, uidb64, token):
    """
    View for activating user account from email link
    """
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None
    
    if user is not None and email_verification_token.check_token(user, token):
        user.email_verified = True
        user.save()
        login(request, user)
        messages.success(request, 'Your account has been activated successfully!')
        
        # Redirect based on user role
        if user.is_employer:
            return redirect('dashboard:employer')
        elif user.is_seeker:
            return redirect('dashboard:seeker')
        return redirect('home')
    else:
        messages.error(request, 'Activation link is invalid or has expired!')
        return redirect('home')


def resend_verification_email(request):
    """
    Resend verification email to the user's email address
    """
    if not request.user.is_authenticated:
        messages.error(request, 'You must be logged in to request a verification email.')
        return redirect('accounts:login')
    
    # Only send if email not already verified
    if request.user.email_verified:
        messages.info(request, 'Your email is already verified.')
        if request.user.is_employer:
            return redirect('dashboard:employer')
        elif request.user.is_seeker:
            return redirect('dashboard:seeker')
        return redirect('home')
    
    # Send verification email
    user = request.user
    current_site = get_current_site(request)
    mail_subject = 'Activate your Smart Job Portal account'
    message = render_to_string('accounts/verification_email.html', {
        'user': user,
        'domain': current_site.domain,
        'uid': urlsafe_base64_encode(force_bytes(user.pk)),
        'token': email_verification_token.make_token(user),
    })
    
    try:
        email = EmailMessage(mail_subject, message, to=[user.email])
        email.send()
        messages.success(request, f'Verification email resent to {user.email}. Please check your inbox to activate your account.')
    except Exception as e:
        messages.error(request, f'Error sending verification email: {str(e)}. Please contact support.')
    
    # Redirect back to appropriate dashboard
    if user.is_employer:
        return redirect('dashboard:employer')
    elif user.is_seeker:
        return redirect('dashboard:seeker')
    return redirect('home')


def custom_logout(request):
    """
    Custom logout view that adds a success message
    """
    auth_logout(request)
    messages.success(request, 'You have been successfully logged out.')
    return redirect('home')
