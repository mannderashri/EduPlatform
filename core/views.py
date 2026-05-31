from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Create your views here.

def index(request):
    return render(request, 'core/index.html')

def login(request):
    if request.method == 'POST':
        username_or_email = request.POST.get('username')
        password = request.POST.get('password')
        role = request.POST.get('role')
        department_input = request.POST.get('profDept') or request.POST.get('studDept')
        print('DEBUG login POST:', {'username_or_email': username_or_email, 'role': role, 'department_input': department_input})
        
        # Try to authenticate with username first, then email
        # Attempt to authenticate using the supplied value as username
        # Use authenticate without passing the request object to avoid backend differences
        user = authenticate(username=username_or_email, password=password)
        # Debug: if authenticate failed, check whether a user with that username exists and whether password matches
        if user is None:
            try:
                from django.contrib.auth.models import User as _User
                uu = _User.objects.filter(username__iexact=username_or_email).first()
                print('DEBUG lookup by username:', uu)
                if uu:
                    print('DEBUG check_password on user:', uu.check_password(password))
            except Exception as _e:
                print('DEBUG lookup error', _e)
        print('DEBUG authenticate result initial:', user)
        if user is None:
            # If that fails, try to resolve it as an email (case-insensitive) and authenticate
            from django.contrib.auth.models import User
            try:
                user_obj = User.objects.get(email__iexact=username_or_email)
                print('DEBUG lookup by email:', user_obj)
                print('DEBUG lookup by email check_password:', user_obj.check_password(password))
                print('DEBUG lookup by email is_active:', user_obj.is_active)
                user = authenticate(username=user_obj.username, password=password)
                print('DEBUG authenticate result via email lookup:', user)
            except User.DoesNotExist:
                user = None
        
        if user is not None:
            # Check role and department match
            if role == 'authority' and hasattr(user, 'authority_profile'):
                auth_login(request, user)
                return redirect(reverse('accounts:authority_redirect'))
            elif role == 'professor' and hasattr(user, 'professor_profile'):
                profile = user.professor_profile
                if not department_input:
                    messages.error(request, 'Please select a department.')
                elif not profile.department:
                    messages.error(request, 'Your account has no department assigned. Contact administrator.')
                elif profile.department.name != department_input:
                    messages.error(request, 'Department does not match your registered department.')
                else:
                    auth_login(request, user)
                    return redirect(reverse('accounts:professor_redirect'))
            elif role == 'student' and hasattr(user, 'student_profile'):
                profile = user.student_profile
                if not department_input:
                    messages.error(request, 'Please select a department.')
                elif not profile.department:
                    messages.error(request, 'Your account has no department assigned. Contact administrator.')
                elif profile.department.name != department_input:
                    messages.error(request, 'Department does not match your registered department.')
                else:
                    auth_login(request, user)
                    return redirect(reverse('accounts:student_redirect'))
            else:
                messages.error(request, 'Invalid role for this user.')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'core/login.html')

def authority_redirect(request):
    return redirect(reverse('accounts:authority_redirect'))

def professor_redirect(request):
    return redirect(reverse('accounts:professor_redirect'))

def student_redirect(request):
    return redirect(reverse('accounts:student_redirect'))


