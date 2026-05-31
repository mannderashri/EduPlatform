from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from accounts.models import Department, Professor, Student
from announcements.models import Announcement
import secrets
from django.conf import settings

# Create your views here.

@login_required
def authority_redirect(request):
    # Verify user has authority profile
    if not hasattr(request.user, 'authority_profile'):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect(reverse('core:login'))
    return render(request, 'accounts/authority.html')

@login_required
def professor_redirect(request):
    # Verify user has professor profile
    if not hasattr(request.user, 'professor_profile'):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect(reverse('core:login'))
    return render(request, 'accounts/professor.html')

@login_required
def student_redirect(request):
    # Verify user has student profile
    if not hasattr(request.user, 'student_profile'):
        messages.error(request, 'You do not have permission to access this page.')
        return redirect(reverse('core:login'))
    return render(request, 'accounts/student.html')

# Authority Views
@login_required
def authority_taskswork(request):
    if not hasattr(request.user, 'authority_profile'):
        return redirect(reverse('core:login'))
    return render(request, 'accounts/authority/tasks-work.html')

@login_required
def authority_announcements(request):
    if not hasattr(request.user, 'authority_profile'):
        return redirect(reverse('core:login'))
    from announcements.models import Announcement
    from django.db.models import Q
    
    if request.method == 'POST':
        title = request.POST.get('title')
        message = request.POST.get('message')
        dept_id = request.POST.get('department')
        target_audience = request.POST.get('target_audience', 'both')
        
        if title and message:
            dept = None
            if dept_id:
                dept = Department.objects.filter(id=dept_id).first()
            
            Announcement.objects.create(
                title=title,
                description=message,
                created_by_role='authority',
                authority=request.user.authority_profile,
                department=dept,
                target_audience=target_audience
            )
            messages.success(request, 'Announcement created successfully!')
            return redirect(reverse('accounts:authority_announcements'))
        else:
            messages.error(request, 'Please fill in all fields')
    
    my_announcements = Announcement.objects.filter(authority=request.user.authority_profile).select_related('department')
    
    # Filter by department
    dept_id = request.GET.get('department')
    if dept_id:
        my_announcements = my_announcements.filter(Q(department_id=dept_id) | Q(department__isnull=True))
    
    # Sort order
    order = request.GET.get('order', 'latest')
    if order == 'oldest':
        my_announcements = my_announcements.order_by('date_posted')
    else:
        my_announcements = my_announcements.order_by('-date_posted')
    
    departments = Department.objects.all()
    return render(request, 'accounts/authority/announcement.html', {
        'my_announcements': my_announcements,
        'departments': departments,
    })

@login_required
def authority_reports(request):
    if not hasattr(request.user, 'authority_profile'):
        return redirect(reverse('core:login'))
    return render(request, 'accounts/authority/reports.html')

@login_required
def authority_admission(request):
    if not hasattr(request.user, 'authority_profile'):
        return redirect(reverse('core:login'))
    from accounts.models import Professor, Student
    from django.db.models import Q
    
    departments = Department.objects.all()
    professors = Professor.objects.select_related('user', 'department', 'authority')
    
    # Search filter
    search = request.GET.get('search', '').strip()
    if search:
        professors = professors.filter(Q(name__icontains=search) | Q(email__icontains=search) | Q(user__username__icontains=search))
    
    # Department filter
    dept_id = request.GET.get('department')
    if dept_id:
        professors = professors.filter(department_id=dept_id)
    
    # Sorting
    sort = request.GET.get('sort', 'name_asc')
    if sort == 'name_desc':
        professors = professors.order_by('-name')
    elif sort == 'email_asc':
        professors = professors.order_by('email')
    elif sort == 'email_desc':
        professors = professors.order_by('-email')
    elif sort == 'dept_asc':
        professors = professors.order_by('department__name', 'name')
    elif sort == 'dept_desc':
        professors = professors.order_by('-department__name', 'name')
    elif sort == 'date_desc':
        professors = professors.order_by('-created_at')
    elif sort == 'date_asc':
        professors = professors.order_by('created_at')
    else:
        professors = professors.order_by('name')
    
    students = Student.objects.select_related('user', 'department', 'professor').order_by('name')
    return render(request, 'accounts/authority/admission.html', {
        'departments': departments,
        'professors': professors,
        'students': students,
    })

@login_required
def authority_professor_delete(request):
    if not hasattr(request.user, 'authority_profile'):
        return JsonResponse({'error': 'Permission denied'}, status=403)
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    
    prof_id = request.POST.get('professor_id')
    professor = Professor.objects.filter(id=prof_id).first()
    if not professor:
        return JsonResponse({'error': 'Professor not found'}, status=404)
    
    professor.user.delete()
    professor.delete()
    
    return JsonResponse({'success': True})

@login_required
def authority_professor_update(request):
    if not hasattr(request.user, 'authority_profile'):
        return JsonResponse({'error': 'Permission denied'}, status=403)
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    
    prof_id = request.POST.get('professor_id')
    name = request.POST.get('name')
    email = request.POST.get('email')
    dept_name = request.POST.get('department')
    
    professor = Professor.objects.filter(id=prof_id).first()
    if not professor:
        return JsonResponse({'error': 'Professor not found'}, status=404)
    
    professor.name = name
    professor.email = email
    if dept_name:
        dept, _ = Department.objects.get_or_create(name=dept_name)
        professor.department = dept
    professor.save()
    
    professor.user.email = email
    professor.user.save()
    
    return JsonResponse({'success': True})

@login_required
def authority_admission_submit(request):
    if not hasattr(request.user, 'authority_profile'):
        # If non-AJAX, redirect to login page; otherwise return JSON
        if request.headers.get('x-requested-with') == 'XMLHttpRequest' or 'application/json' in request.META.get('HTTP_ACCEPT', ''):
            return JsonResponse({'error': 'Permission denied'}, status=403)
        messages.error(request, 'You do not have permission to perform this action.')
        return redirect(reverse('core:login'))
    if request.method != 'POST':
        if request.headers.get('x-requested-with') == 'XMLHttpRequest' or 'application/json' in request.META.get('HTTP_ACCEPT', ''):
            return JsonResponse({'error': 'Method not allowed'}, status=405)
        messages.error(request, 'Invalid request method')
        return redirect(reverse('accounts:authority_admission'))

    full_name = request.POST.get('name') or ''
    username_raw = request.POST.get('username') or ''
    email = request.POST.get('email') or ''
    password = request.POST.get('password') or ''
    department_raw = request.POST.get('department') or ''

    # Validation
    if len(full_name.strip()) < 2:
        return JsonResponse({'error': 'Name is required'}, status=400)
    try:
        validate_email(email)
    except ValidationError:
        return JsonResponse({'error': 'Invalid email'}, status=400)
    if password and len(password) < 8:
        return JsonResponse({'error': 'Password must be at least 8 characters'}, status=400)
    
    # Check if email already exists
    if User.objects.filter(email=email).exists() or Professor.objects.filter(email=email).exists():
        return JsonResponse({'error': 'Email already exists'}, status=400)

    # Determine username: prefer provided username, otherwise derive from email prefix
    def _make_unique(base):
        uname = base
        suffix = 1
        while User.objects.filter(username=uname).exists():
            uname = f"{base}{suffix}"
            suffix += 1
        return uname

    if username_raw:
        # sanitize whitespace
        base_username = username_raw.strip()
        username = _make_unique(base_username)
    else:
        base_username = email.split('@')[0]
        username = _make_unique(base_username)

    # Department by name (create if not exists to match UI)
    department = None
    if department_raw:
        department, _ = Department.objects.get_or_create(name=department_raw)

    # Create user (generate a password if not provided so the account is immediately usable)
    generated_password = None
    if not password:
        generated_password = secrets.token_urlsafe(12)
    final_password = password or generated_password
    user = User.objects.create_user(
        username=username,
        email=email,
        password=final_password,
        first_name=full_name.split(' ')[0],
        last_name=' '.join(full_name.split(' ')[1:]) if len(full_name.split(' ')) > 1 else ''
    )

    # Informative message in case username was adjusted
    if username_raw and username != username_raw.strip():
        messages.warning(request, f'Username "{username_raw.strip()}" was already taken; created as "{username}"')

    # Create Professor profile with authority FK
    Professor.objects.create(
        user=user,
        name=full_name,
        email=email,
        department=department,
        authority=request.user.authority_profile
    )

    # If request is AJAX return JSON, otherwise redirect to the admission page with a success message
    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or 'application/json' in request.META.get('HTTP_ACCEPT', ''):
        payload = {
            'id': user.id,
            'username': username,
            'email': email,
            'department': department.name if department else None
        }
        if generated_password:
            payload['password'] = generated_password
        return JsonResponse(payload)
    if generated_password:
        messages.success(request, f'Professor created successfully. Generated password: {generated_password}')
    else:
        messages.success(request, 'Professor created successfully')
    return redirect(reverse('accounts:authority_admission'))

@login_required
def authority_profile(request):
    if not hasattr(request.user, 'authority_profile'):
        return redirect(reverse('core:login'))
    
    profile = request.user.authority_profile
    
    if request.method == 'POST':
        profile.name = request.POST.get('name', profile.name)
        profile.email = request.POST.get('email', profile.email)
        profile.designation = request.POST.get('designation', profile.designation)
        profile.save()
        
        request.user.email = profile.email
        request.user.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect(reverse('accounts:authority_profile'))
    
    return render(request, 'accounts/authority/profile.html', {'profile': profile})

@login_required
def authority_concerns(request):
    if not hasattr(request.user, 'authority_profile'):
        return redirect(reverse('core:login'))
    from concerns.models import Concern
    concerns = Concern.objects.filter(
        authority=request.user.authority_profile
    ).select_related('student', 'student__department').order_by('-created_at')
    return render(request, 'accounts/authority/concerns.html', {'concerns': concerns})

@login_required
def authority_logout(request):
    if confirm := request.GET.get('confirm'):
        auth_logout(request)
        return redirect(reverse('core:index'))
    return redirect(reverse('core:index'))

# Professor Views
@login_required
def professor_admission(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    from accounts.models import Student
    from django.db.models import Q
    students = Student.objects.select_related('user', 'department', 'professor')
    
    # Search filter
    search = request.GET.get('search', '').strip()
    if search:
        students = students.filter(Q(name__icontains=search) | Q(email__icontains=search) | Q(user__username__icontains=search))
    
    # Department filter
    dept_id = request.GET.get('department')
    if dept_id:
        students = students.filter(department_id=dept_id)
    
    # Advanced sorting
    sort = request.GET.get('sort', 'name_asc')
    if sort == 'name_desc':
        students = students.order_by('-name')
    elif sort == 'email_asc':
        students = students.order_by('email')
    elif sort == 'email_desc':
        students = students.order_by('-email')
    elif sort == 'dept_asc':
        students = students.order_by('department__name', 'name')
    elif sort == 'dept_desc':
        students = students.order_by('-department__name', 'name')
    elif sort == 'date_desc':
        students = students.order_by('-created_at')
    elif sort == 'date_asc':
        students = students.order_by('created_at')
    else:  # name_asc (default)
        students = students.order_by('name')
    
    departments = Department.objects.all()
    return render(request, 'accounts/professor/admission.html', {'departments': departments, 'students': students})

@login_required
def professor_student_delete(request):
    if not hasattr(request.user, 'professor_profile'):
        return JsonResponse({'error': 'Permission denied'}, status=403)
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    
    stud_id = request.POST.get('student_id')
    student = Student.objects.filter(id=stud_id).first()
    if not student:
        return JsonResponse({'error': 'Student not found'}, status=404)
    
    student.user.delete()
    student.delete()
    
    return JsonResponse({'success': True})

@login_required
def professor_student_update(request):
    if not hasattr(request.user, 'professor_profile'):
        return JsonResponse({'error': 'Permission denied'}, status=403)
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    
    stud_id = request.POST.get('student_id')
    name = request.POST.get('name')
    email = request.POST.get('email')
    dept_name = request.POST.get('department')
    
    student = Student.objects.filter(id=stud_id).first()
    if not student:
        return JsonResponse({'error': 'Student not found'}, status=404)
    
    student.name = name
    student.email = email
    if dept_name:
        dept, _ = Department.objects.get_or_create(name=dept_name)
        student.department = dept
    student.save()
    
    student.user.email = email
    student.user.save()
    
    return JsonResponse({'success': True})

@login_required
def professor_admission_submit(request):
    if not hasattr(request.user, 'professor_profile'):
        if request.headers.get('x-requested-with') == 'XMLHttpRequest' or 'application/json' in request.META.get('HTTP_ACCEPT', ''):
            return JsonResponse({'error': 'Permission denied'}, status=403)
        messages.error(request, 'You do not have permission to perform this action.')
        return redirect(reverse('core:login'))
    if request.method != 'POST':
        if request.headers.get('x-requested-with') == 'XMLHttpRequest' or 'application/json' in request.META.get('HTTP_ACCEPT', ''):
            return JsonResponse({'error': 'Method not allowed'}, status=405)
        messages.error(request, 'Invalid request method')
        return redirect(reverse('accounts:professor_admission'))

    full_name = request.POST.get('name') or ''
    email = request.POST.get('email') or ''
    password = request.POST.get('password') or ''
    department_raw = request.POST.get('department') or ''

    # Validation
    if len(full_name.strip()) < 2:
        return JsonResponse({'error': 'Name is required'}, status=400)
    try:
        validate_email(email)
    except ValidationError:
        return JsonResponse({'error': 'Invalid email'}, status=400)
    if password and len(password) < 8:
        return JsonResponse({'error': 'Password must be at least 8 characters'}, status=400)
    
    # Check if email already exists
    if User.objects.filter(email=email).exists() or Student.objects.filter(email=email).exists():
        return JsonResponse({'error': 'Email already exists'}, status=400)

    # Username from email prefix
    base_username = email.split('@')[0]
    username = base_username
    suffix = 1
    while User.objects.filter(username=username).exists():
        username = f"{base_username}{suffix}"
        suffix += 1

    # Department by name
    department = None
    if department_raw:
        department, _ = Department.objects.get_or_create(name=department_raw)

    # Create user (generate a password if not provided so the account is immediately usable)
    generated_password = None
    if not password:
        generated_password = secrets.token_urlsafe(12)
    final_password = password or generated_password
    user = User.objects.create_user(
        username=username,
        email=email,
        password=final_password,
        first_name=full_name.split(' ')[0],
        last_name=' '.join(full_name.split(' ')[1:]) if len(full_name.split(' ')) > 1 else ''
    )

    # Create Student profile with professor and authority FK
    Student.objects.create(
        user=user,
        name=full_name,
        email=email,
        department=department,
        professor=request.user.professor_profile,
        authority=request.user.professor_profile.authority
    )

    # If AJAX return JSON, otherwise redirect to the professor admission page
    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or 'application/json' in request.META.get('HTTP_ACCEPT', ''):
        payload = {
            'id': user.id,
            'username': username,
            'email': email,
            'department': department.name if department else None
        }
        if generated_password:
            payload['password'] = generated_password
        return JsonResponse(payload)
    if generated_password:
        messages.success(request, f'Student admitted successfully. Generated password: {generated_password}')
    else:
        messages.success(request, 'Student admitted successfully')
    return redirect(reverse('accounts:professor_admission'))

@login_required
def professor_view_announcements(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    from django.db.models import Q, Case, When, Value, CharField
    announcements = Announcement.objects.select_related('authority', 'professor', 'department')
    
    # Filter by department
    dept_id = request.GET.get('department')
    if dept_id:
        announcements = announcements.filter(Q(department_id=dept_id) | Q(department__isnull=True))
    
    # Filter by author name
    author = request.GET.get('author', '').strip()
    if author:
        announcements = announcements.filter(Q(authority__name__icontains=author) | Q(professor__name__icontains=author))
    
    # Advanced sorting
    sort = request.GET.get('sort', 'date_desc')
    if sort == 'date_asc':
        announcements = announcements.order_by('date_posted')
    elif sort == 'title_asc':
        announcements = announcements.order_by('title')
    elif sort == 'title_desc':
        announcements = announcements.order_by('-title')
    elif sort == 'author_asc':
        announcements = announcements.annotate(
            author_name=Case(
                When(authority__isnull=False, then='authority__name'),
                When(professor__isnull=False, then='professor__name'),
                default=Value(''),
                output_field=CharField()
            )
        ).order_by('author_name')
    elif sort == 'author_desc':
        announcements = announcements.annotate(
            author_name=Case(
                When(authority__isnull=False, then='authority__name'),
                When(professor__isnull=False, then='professor__name'),
                default=Value(''),
                output_field=CharField()
            )
        ).order_by('-author_name')
    else:  # date_desc (default)
        announcements = announcements.order_by('-date_posted')
    
    departments = Department.objects.all()
    return render(request, 'accounts/professor/announcement.html', {'announcements': announcements, 'departments': departments})

@login_required
def professor_concern(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    return render(request, 'accounts/professor/concern.html')

@login_required
def professor_make_announcements(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    
    if request.method == 'POST':
        from announcements.models import Announcement
        title = request.POST.get('title')
        message = request.POST.get('message')
        dept_id = request.POST.get('department')
        
        if title and message:
            dept = None
            if dept_id:
                dept = Department.objects.filter(id=dept_id).first()
            
            Announcement.objects.create(
                title=title,
                description=message,
                created_by_role='professor',
                professor=request.user.professor_profile,
                department=dept
            )
            messages.success(request, 'Announcement created successfully!')
            return redirect(reverse('accounts:professor_make_announcements'))
        else:
            messages.error(request, 'Please fill in all fields')
    
    from announcements.models import Announcement
    from django.db.models import Q
    announcements = Announcement.objects.filter(professor=request.user.professor_profile)
    
    # Filter by department
    dept_id = request.GET.get('department')
    if dept_id:
        announcements = announcements.filter(Q(department_id=dept_id) | Q(department__isnull=True))
    
    # Sort order
    order = request.GET.get('order', 'latest')
    if order == 'oldest':
        announcements = announcements.order_by('date_posted')
    else:
        announcements = announcements.order_by('-date_posted')
    
    departments = Department.objects.all()
    return render(request, 'accounts/professor/make-announcement.html', {'announcements': announcements, 'departments': departments})

@login_required
def professor_materials(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    from materials.models import LearningMaterial

    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        uploaded_file = request.FILES.get('file')
        if not title or not uploaded_file:
            messages.error(request, 'Please provide a title and a file to upload.')
            return redirect(reverse('accounts:professor_materials'))

        LearningMaterial.objects.create(
            title=title,
            description=description or '',
            file_path=uploaded_file,
            professor=request.user.professor_profile
        )
        messages.success(request, 'Material uploaded successfully.')
        return redirect(reverse('accounts:professor_materials'))

    materials = LearningMaterial.objects.filter(professor=request.user.professor_profile)
    
    # Sort order
    order = request.GET.get('order', 'latest')
    if order == 'oldest':
        materials = materials.order_by('uploaded_on')
    else:
        materials = materials.order_by('-uploaded_on')
    
    return render(request, 'accounts/professor/material.html', {'materials': materials})

@login_required
def professor_tasks(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    from core.models import Task
    from django.db.models import Q
    tasks = Task.objects.filter(Q(assigned_to='Professor') | Q(created_by=request.user)).select_related('created_by', 'department').order_by('-created_at')
    return render(request, 'accounts/professor/tasks.html', {'tasks': tasks})

@login_required
def professor_submission(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    from submissions.models import Submission
    from django.db.models import Q
    submissions = Submission.objects.filter(professor=request.user.professor_profile).select_related('student')
    
    # Filter by student name
    student_name = request.GET.get('student', '').strip()
    if student_name:
        submissions = submissions.filter(student__name__icontains=student_name)
    
    # Filter by status
    status = request.GET.get('status')
    if status:
        submissions = submissions.filter(status=status)
    
    # Advanced sorting
    sort = request.GET.get('sort', 'date_desc')
    if sort == 'date_asc':
        submissions = submissions.order_by('submitted_on')
    elif sort == 'student_asc':
        submissions = submissions.order_by('student__name')
    elif sort == 'student_desc':
        submissions = submissions.order_by('-student__name')
    elif sort == 'task_asc':
        submissions = submissions.order_by('task_title')
    elif sort == 'task_desc':
        submissions = submissions.order_by('-task_title')
    elif sort == 'status_asc':
        submissions = submissions.order_by('status')
    elif sort == 'marks_desc':
        submissions = submissions.order_by('-marks')
    elif sort == 'marks_asc':
        submissions = submissions.order_by('marks')
    else:  # date_desc (default)
        submissions = submissions.order_by('-submitted_on')
    
    return render(request, 'accounts/professor/submissions.html', {'submissions': submissions})

@login_required
def professor_profile(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    
    profile = request.user.professor_profile
    
    if request.method == 'POST':
        profile.name = request.POST.get('name', profile.name)
        profile.email = request.POST.get('email', profile.email)
        profile.subject = request.POST.get('subject', profile.subject)
        profile.save()
        
        request.user.email = profile.email
        request.user.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect(reverse('accounts:professor_profile'))
    
    return render(request, 'accounts/professor/profile.html', {'profile': profile})

@login_required
def professor_logout(request):
    if confirm := request.GET.get('confirm'):
        auth_logout(request)
        return redirect(reverse('core:index'))
    return redirect(reverse('core:index'))

# Student Views
@login_required
def student_announcements(request):
    if not hasattr(request.user, 'student_profile'):
        return redirect(reverse('core:login'))
    from announcements.models import Announcement
    from django.db.models import Q
    student = request.user.student_profile
    announcements = Announcement.objects.filter(
        Q(department=None) | Q(department=student.department)
    ).select_related('authority', 'professor', 'department')
    
    # Filter by department
    dept_id = request.GET.get('department')
    if dept_id:
        announcements = announcements.filter(Q(department_id=dept_id) | Q(department__isnull=True))
    
    # Filter by author name
    author = request.GET.get('author', '').strip()
    if author:
        announcements = announcements.filter(Q(authority__name__icontains=author) | Q(professor__name__icontains=author))
    
    # Sort order
    order = request.GET.get('order', 'latest')
    if order == 'oldest':
        announcements = announcements.order_by('date_posted')
    else:
        announcements = announcements.order_by('-date_posted')
    
    # Separate by role
    authority_announcements = announcements.filter(created_by_role='authority')
    professor_announcements = announcements.filter(created_by_role='professor')
    
    departments = Department.objects.all()
    return render(request, 'accounts/student/announcements.html', {
        'authority_announcements': authority_announcements,
        'professor_announcements': professor_announcements,
        'departments': departments
    })

@login_required
def student_materials(request):
    if not hasattr(request.user, 'student_profile'):
        return redirect(reverse('core:login'))
    from materials.models import LearningMaterial
    student = request.user.student_profile
    # Show materials uploaded by professors from the student's department (or all if no department)
    if student.department:
        materials = LearningMaterial.objects.filter(professor__department=student.department).select_related('professor').order_by('-uploaded_on')
    else:
        materials = LearningMaterial.objects.select_related('professor').order_by('-uploaded_on')
    return render(request, 'accounts/student/materials.html', {'materials': materials})

@login_required
def student_tasks(request):
    if not hasattr(request.user, 'student_profile'):
        return redirect(reverse('core:login'))
    from core.models import Task
    from django.db.models import Q
    student = request.user.student_profile
    prof_user = student.professor.user if student.professor else None
    tasks = Task.objects.filter(Q(assigned_to='Student') & (Q(department__isnull=True) | Q(department=student.department) | Q(created_by=prof_user))).select_related('created_by', 'department').order_by('-created_at')
    return render(request, 'accounts/student/tasks.html', {'tasks': tasks})


@login_required
def api_tasks(request):
    """Handle GET for students to fetch tasks and POST for professors/authority to create tasks.
    Endpoint: /accounts/api/tasks/
    """
    from django.db.models import Q
    from .models import Task, Department

    # GET: students fetch tasks relevant to them
    if request.method == 'GET':
        if not hasattr(request.user, 'student_profile'):
            return JsonResponse({'error': 'Permission denied'}, status=403)
        student = request.user.student_profile
        qs = Task.objects.filter(active=True).filter(
            Q(department__isnull=True) | Q(department=student.department) | Q(professor=student.professor)
        ).order_by('-created_at')
        tasks = []
        for t in qs:
            tasks.append({
                'id': t.id,
                'title': t.title,
                'description': t.description,
                'deadline': t.deadline.isoformat() if t.deadline else None,
                'assigned_to': t.assigned_to,
                'created_at': t.created_at.isoformat(),
            })
        return JsonResponse(tasks, safe=False)

    # POST: create a new task (professor or authority)
    if request.method == 'POST':
        if hasattr(request.user, 'professor_profile'):
            role = 'professor'
            prof = request.user.professor_profile
            authority = prof.authority
        elif hasattr(request.user, 'authority_profile'):
            role = 'authority'
            prof = None
            authority = request.user.authority_profile
        else:
            return JsonResponse({'error': 'Permission denied'}, status=403)

        title = request.POST.get('title') or request.body and request.POST.get('title')
        description = request.POST.get('description') or ''
        deadline = request.POST.get('deadline') or None
        dept_id = request.POST.get('department') or None
        assigned_to = request.POST.get('assigned_to') or 'Student'

        if not title:
            return JsonResponse({'error': 'Title required'}, status=400)

        dept = None
        if dept_id:
            dept = Department.objects.filter(id=dept_id).first()

        Task.objects.create(
            title=title,
            description=description,
            deadline=deadline or None,
            assigned_to=assigned_to,
            department=dept,
            professor=prof,
            authority=authority,
            created_by_role=role
        )
        return JsonResponse({'status': 'ok'})

@login_required
def student_submissions(request):
    if not hasattr(request.user, 'student_profile'):
        return redirect(reverse('core:login'))
    from submissions.models import Submission
    from core.models import Task
    
    if request.method == 'POST':
        from django.utils import timezone
        action = request.POST.get('action')
        
        # Handle edit submission
        if action == 'edit':
            submission_id = request.POST.get('submission_id')
            submission = Submission.objects.filter(id=submission_id, student=request.user.student_profile).first()
            if submission:
                submission.description = request.POST.get('edit_description', submission.description)
                if request.FILES.get('edit_file'):
                    submission.file = request.FILES.get('edit_file')
                submission.save()
                messages.success(request, 'Submission updated successfully!')
            else:
                messages.error(request, 'Submission not found.')
            return redirect(reverse('accounts:student_submissions'))
        
        # Handle new submission
        task_id = request.POST.get('task_id')
        file = request.FILES.get('file')
        
        if not file:
            messages.error(request, 'Please upload a file.')
            return redirect(reverse('accounts:student_submissions'))
        
        student = request.user.student_profile
        
        if task_id == 'custom':
            title = request.POST.get('custom_title')
            description = request.POST.get('custom_description', '')
            due_date_str = request.POST.get('custom_due_date')
            
            if not title or not due_date_str:
                messages.error(request, 'Please provide title and due date for custom submission.')
                return redirect(reverse('accounts:student_submissions'))
            
            from datetime import datetime
            due_date = datetime.fromisoformat(due_date_str)
            
            Submission.objects.create(
                task_title=title,
                description=description,
                due_date=due_date,
                student=student,
                professor=student.professor,
                authority=student.authority,
                file=file,
                status='submitted'
            )
        else:
            if not task_id:
                messages.error(request, 'Please select a task.')
                return redirect(reverse('accounts:student_submissions'))
            
            task = Task.objects.filter(id=task_id).first()
            if not task:
                messages.error(request, 'Invalid task selected.')
                return redirect(reverse('accounts:student_submissions'))
            
            Submission.objects.create(
                task_title=task.title,
                description=task.description,
                due_date=task.deadline,
                student=student,
                professor=student.professor,
                authority=student.authority,
                file=file,
                status='submitted'
            )
        
        messages.success(request, 'Submission uploaded successfully!')
        return redirect(reverse('accounts:student_submissions'))
    
    student = request.user.student_profile
    submissions = Submission.objects.filter(student=student).order_by('-submitted_on')
    tasks = Task.objects.filter(assigned_to='Student').order_by('-deadline')
    return render(request, 'accounts/student/submission.html', {'submissions': submissions, 'tasks': tasks})

@login_required
def student_profile(request):
    if not hasattr(request.user, 'student_profile'):
        return redirect(reverse('core:login'))
    
    profile = request.user.student_profile
    
    if request.method == 'POST':
        profile.name = request.POST.get('name', profile.name)
        profile.email = request.POST.get('email', profile.email)
        profile.class_name = request.POST.get('class_name', profile.class_name)
        profile.save()
        
        request.user.email = profile.email
        request.user.save()
        
        messages.success(request, 'Profile updated successfully!')
        return redirect(reverse('accounts:student_profile'))
    
    return render(request, 'accounts/student/profile.html', {'profile': profile})

@login_required
def student_concerns(request):
    if not hasattr(request.user, 'student_profile'):
        return redirect(reverse('core:login'))
    return render(request, 'accounts/student/concerns.html')

@login_required
def student_logout(request):
    if confirm := request.GET.get('confirm'):
        auth_logout(request)
        return redirect(reverse('core:index'))
    return redirect(reverse('core:index'))

