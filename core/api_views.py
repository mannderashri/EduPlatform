"""
API views for Tasks, Materials, and Submissions
"""
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db import IntegrityError, DatabaseError
from .models import Task
from materials.models import LearningMaterial
from submissions.models import Submission
from accounts.models import Department
from django.utils import timezone
from django.shortcuts import get_object_or_404
import os
from django.db.models import Q


# ===================== TASKS API =====================

@require_http_methods(["GET"])
def api_tasks(request):
    """Get all tasks - filtered by role with pagination"""
    try:
        if request.user.is_authenticated:
            # Authority sees all tasks
            if hasattr(request.user, 'authority_profile'):
                tasks = Task.objects.select_related('created_by', 'department').order_by('-created_at')

            # Professors: show tasks assigned to professors OR tasks they created (including student tasks they created)
            elif hasattr(request.user, 'professor_profile'):
                tasks = Task.objects.select_related('created_by', 'department').filter(
                    Q(assigned_to='Professor') | Q(created_by=request.user)
                ).order_by('-created_at')

            # Students: show tasks assigned_to Student and targeted to their department or created by their professor or global
            elif hasattr(request.user, 'student_profile'):
                student = request.user.student_profile
                prof_user = student.professor.user if student.professor else None
                tasks = Task.objects.select_related('created_by', 'department').filter(
                    Q(assigned_to='Student') & (
                        Q(department__isnull=True) | Q(department=student.department) | Q(created_by=prof_user)
                    )
                ).order_by('-created_at')
            else:
                tasks = Task.objects.none()
        else:
            tasks = Task.objects.select_related('created_by', 'department').order_by('-created_at')
        
        # Pagination
        page = request.GET.get('page', 1)
        per_page = int(request.GET.get('per_page', 50))
        paginator = Paginator(tasks, per_page)
        
        try:
            page_obj = paginator.page(page)
        except PageNotAnInteger:
            page_obj = paginator.page(1)
        except EmptyPage:
            page_obj = paginator.page(paginator.num_pages)
        
        data = []
        for task in page_obj:
            data.append({
                'id': task.id,
                'title': task.title,
                'description': task.description,
                'type': task.task_type,
                'assigned_to': task.assigned_to,
                'department': task.department.name if task.department else 'All',
                'deadline': task.deadline.isoformat(),
                'status': task.status,
                'progress': task.progress_percentage,
                'created_by': task.created_by.username,
                'timestamp': task.created_at.isoformat(),
            })
        
        return JsonResponse({
            'data': data,
            'pagination': {
                'page': page_obj.number,
                'per_page': per_page,
                'total_pages': paginator.num_pages,
                'total_items': paginator.count,
                'has_next': page_obj.has_next(),
                'has_previous': page_obj.has_previous(),
            }
        }, safe=False)
    except (DatabaseError, IntegrityError) as e:
        return JsonResponse({'error': 'Database error occurred'}, status=500)


@require_http_methods(["POST"])
@login_required
def api_create_task(request):
    """Create a new task"""
    title = request.POST.get('title')
    description = request.POST.get('desc')
    task_type = request.POST.get('type', 'Task')
    assigned_to = request.POST.get('assigned_to', 'Student')
    department_id = request.POST.get('department')
    deadline_str = request.POST.get('deadline')
    
    if not title or not description or not deadline_str:
        return JsonResponse({'error': 'Title, description, and deadline are required'}, status=400)
    
    # Parse deadline
    try:
        deadline = timezone.datetime.fromisoformat(deadline_str.replace('Z', '+00:00'))
        deadline = timezone.make_aware(deadline) if timezone.is_naive(deadline) else deadline
    except (ValueError, AttributeError) as e:
        return JsonResponse({'error': f'Invalid deadline format: {str(e)}'}, status=400)
    
    department = None
    if department_id:
        try:
            department = Department.objects.get(id=department_id)
        except Department.DoesNotExist:
            pass
    
    task = Task.objects.create(
        created_by=request.user,
        title=title,
        description=description,
        task_type=task_type,
        assigned_to=assigned_to,
        department=department,
        deadline=deadline
    )
    
    return JsonResponse({
        'id': task.id,
        'success': True,
        'message': 'Task created successfully'
    })


@require_http_methods(["DELETE"])
@login_required
def api_delete_task(request, task_id):
    """Delete a task"""
    task = get_object_or_404(Task, id=task_id)
    
    # Only creator can delete
    if task.created_by != request.user:
        return JsonResponse({'error': 'Permission denied'}, status=403)
    
    task.delete()
    return JsonResponse({'success': True, 'message': 'Task deleted'})


# ===================== MATERIALS API =====================

@require_http_methods(["GET"])
def api_materials(request):
    """Get all materials with pagination"""
    try:
        materials = LearningMaterial.objects.select_related('professor').order_by('-uploaded_on')
        
        # Pagination
        page = request.GET.get('page', 1)
        per_page = int(request.GET.get('per_page', 50))
        paginator = Paginator(materials, per_page)
        
        try:
            page_obj = paginator.page(page)
        except PageNotAnInteger:
            page_obj = paginator.page(1)
        except EmptyPage:
            page_obj = paginator.page(paginator.num_pages)
        
        data = []
        for mat in page_obj:
            data.append({
                'id': mat.id,
                'title': mat.title,
                'description': mat.description,
                'file': mat.file_path.url if mat.file_path else None,
                'department': mat.professor.department.name if mat.professor and mat.professor.department else 'All',
                'uploaded_by': mat.professor.name if mat.professor else 'Unknown',
                'timestamp': mat.uploaded_on.isoformat(),
            })
        
        return JsonResponse({
            'data': data,
            'pagination': {
                'page': page_obj.number,
                'per_page': per_page,
                'total_pages': paginator.num_pages,
                'total_items': paginator.count,
                'has_next': page_obj.has_next(),
                'has_previous': page_obj.has_previous(),
            }
        }, safe=False)
    except (DatabaseError, IntegrityError) as e:
        return JsonResponse({'error': 'Database error occurred'}, status=500)


@require_http_methods(["POST"])
@login_required
def api_create_material(request):
    """Upload a new material with file validation"""
    title = request.POST.get('title')
    description = request.POST.get('description', '')
    file_obj = request.FILES.get('file')
    department_id = request.POST.get('department')
    
    if not title or not file_obj:
        return JsonResponse({'error': 'Title and file are required'}, status=400)
    
    # File validation
    MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB
    ALLOWED_EXTENSIONS = ['.pdf', '.doc', '.docx', '.txt', '.zip', '.rar', '.ppt', '.pptx', '.xls', '.xlsx', '.jpg', '.jpeg', '.png', '.gif']
    
    # Check file size
    if file_obj.size > MAX_FILE_SIZE:
        return JsonResponse({'error': f'File size exceeds maximum allowed size of {MAX_FILE_SIZE / (1024*1024):.0f}MB'}, status=400)
    
    # Check file extension
    file_ext = os.path.splitext(file_obj.name)[1].lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        return JsonResponse({'error': f'File type not allowed. Allowed types: {", ".join(ALLOWED_EXTENSIONS)}'}, status=400)
    
    department = None
    if department_id:
        try:
            department = Department.objects.get(id=department_id)
        except Department.DoesNotExist:
            pass
    
    try:
        if not hasattr(request.user, 'professor_profile'):
            return JsonResponse({'error': 'Only professors can upload materials'}, status=403)
        
        material = LearningMaterial.objects.create(
            professor=request.user.professor_profile,
            title=title,
            description=description,
            file_path=file_obj
        )
        
        return JsonResponse({
            'id': material.id,
            'success': True,
            'message': 'Material uploaded successfully'
        })
    except (DatabaseError, IntegrityError) as e:
        return JsonResponse({'error': 'Failed to save material'}, status=500)


@require_http_methods(["DELETE"])
@login_required
def api_delete_material(request, material_id):
    """Delete a material"""
    material = get_object_or_404(LearningMaterial, id=material_id)
    
    # Only uploader can delete
    if not hasattr(request.user, 'professor_profile') or material.professor != request.user.professor_profile:
        return JsonResponse({'error': 'Permission denied'}, status=403)
    
    material.delete()
    return JsonResponse({'success': True, 'message': 'Material deleted'})


# ===================== SUBMISSIONS API =====================

@require_http_methods(["GET"])
def api_submissions(request):
    """Get submissions with pagination based on role"""
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    try:
        # Role-based visibility: authority/professor see all; students see only own via api_my_submissions
        if hasattr(request.user, 'professor_profile') or hasattr(request.user, 'authority_profile'):
            submissions = Submission.objects.select_related('student', 'professor', 'authority').order_by('-submitted_on')
        else:
            if hasattr(request.user, 'student_profile'):
                submissions = Submission.objects.select_related('student', 'professor', 'authority').filter(student=request.user.student_profile).order_by('-submitted_on')
            else:
                submissions = Submission.objects.none()
        
        # Pagination
        page = request.GET.get('page', 1)
        per_page = int(request.GET.get('per_page', 50))
        paginator = Paginator(submissions, per_page)
        
        try:
            page_obj = paginator.page(page)
        except PageNotAnInteger:
            page_obj = paginator.page(1)
        except EmptyPage:
            page_obj = paginator.page(paginator.num_pages)
        
        data = []
        for sub in page_obj:
            data.append({
                'id': sub.id,
                'task_title': sub.task_title,
                'description': sub.description,
                'submitted_by': sub.student.name if sub.student else 'Unknown',
                'file': sub.file.url if sub.file else None,
                'status': sub.status,
                'marks': sub.marks,
                'due_date': sub.due_date.isoformat(),
                'timestamp': sub.submitted_on.isoformat(),
            })
        
        return JsonResponse({
            'data': data,
            'pagination': {
                'page': page_obj.number,
                'per_page': per_page,
                'total_pages': paginator.num_pages,
                'total_items': paginator.count,
                'has_next': page_obj.has_next(),
                'has_previous': page_obj.has_previous(),
            }
        }, safe=False)
    except (DatabaseError, IntegrityError) as e:
        return JsonResponse({'error': 'Database error occurred'}, status=500)


@require_http_methods(["POST"])
@login_required
def api_create_submission(request):
    """Submit a task/quiz with file validation"""
    if not hasattr(request.user, 'student_profile'):
        return JsonResponse({'error': 'Only students can submit'}, status=403)
    
    task_title = request.POST.get('task_title')
    description = request.POST.get('description', '')
    file_obj = request.FILES.get('file')
    due_date_str = request.POST.get('due_date')
    
    if not task_title or not due_date_str:
        return JsonResponse({'error': 'Task title and due date are required'}, status=400)
    
    # Parse due date
    try:
        due_date = timezone.datetime.fromisoformat(due_date_str.replace('Z', '+00:00'))
        due_date = timezone.make_aware(due_date) if timezone.is_naive(due_date) else due_date
    except (ValueError, AttributeError):
        return JsonResponse({'error': 'Invalid due date format'}, status=400)
    
    # File validation
    if file_obj:
        MAX_FILE_SIZE = 50 * 1024 * 1024
        ALLOWED_EXTENSIONS = ['.pdf', '.doc', '.docx', '.txt', '.zip', '.rar', '.ppt', '.pptx', '.xls', '.xlsx', '.jpg', '.jpeg', '.png', '.gif', '.py', '.java', '.cpp', '.c', '.js', '.html', '.css']
        
        if file_obj.size > MAX_FILE_SIZE:
            return JsonResponse({'error': f'File size exceeds {MAX_FILE_SIZE / (1024*1024):.0f}MB'}, status=400)
        
        file_ext = os.path.splitext(file_obj.name)[1].lower()
        if file_ext not in ALLOWED_EXTENSIONS:
            return JsonResponse({'error': 'File type not allowed'}, status=400)
    
    try:
        submission = Submission.objects.create(
            student=request.user.student_profile,
            task_title=task_title,
            description=description,
            due_date=due_date,
            file=file_obj,
            status='submitted',
            professor=request.user.student_profile.professor,
            authority=request.user.student_profile.authority
        )
        
        return JsonResponse({
            'id': submission.id,
            'success': True,
            'message': 'Submission created successfully'
        })
    except (DatabaseError, IntegrityError) as e:
        return JsonResponse({'error': 'Failed to save submission'}, status=500)


@require_http_methods(["GET"])
def api_my_submissions(request):
    """Get current user's submissions with pagination"""
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    try:
        if not hasattr(request.user, 'student_profile'):
            return JsonResponse({'error': 'Only students can view their submissions'}, status=403)
        
        submissions = Submission.objects.select_related('student', 'professor', 'authority').filter(
            student=request.user.student_profile
        ).order_by('-submitted_on')
        
        # Pagination
        page = request.GET.get('page', 1)
        per_page = int(request.GET.get('per_page', 50))
        paginator = Paginator(submissions, per_page)
        
        try:
            page_obj = paginator.page(page)
        except PageNotAnInteger:
            page_obj = paginator.page(1)
        except EmptyPage:
            page_obj = paginator.page(paginator.num_pages)
        
        data = []
        for sub in page_obj:
            data.append({
                'id': sub.id,
                'task_title': sub.task_title,
                'description': sub.description,
                'due_date': sub.due_date.isoformat(),
                'status': sub.status,
                'marks': sub.marks,
                'file': sub.file.url if sub.file else None,
                'timestamp': sub.submitted_on.isoformat(),
            })
        
        return JsonResponse({
            'data': data,
            'pagination': {
                'page': page_obj.number,
                'per_page': per_page,
                'total_pages': paginator.num_pages,
                'total_items': paginator.count,
                'has_next': page_obj.has_next(),
                'has_previous': page_obj.has_previous(),
            }
        }, safe=False)
    except (DatabaseError, IntegrityError) as e:
        return JsonResponse({'error': 'Database error occurred'}, status=500)

