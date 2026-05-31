from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.contrib import messages
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db import IntegrityError, DatabaseError
from .models import Announcement
from accounts.models import Department
from django.utils import timezone

# Create your views here.

# API View to get all announcements
@require_http_methods(["GET"])
def api_announcements(request):
    """API endpoint to fetch all active announcements with pagination"""
    try:
        announcements = Announcement.objects.select_related('authority', 'professor').order_by('-date_posted')
        
        # Pagination
        page = request.GET.get('page', 1)
        per_page = int(request.GET.get('per_page', 50))
        paginator = Paginator(announcements, per_page)
        
        try:
            page_obj = paginator.page(page)
        except PageNotAnInteger:
            page_obj = paginator.page(1)
        except EmptyPage:
            page_obj = paginator.page(paginator.num_pages)
        
        data = []
        for ann in page_obj:
            created_by = ann.authority.name if ann.authority else (ann.professor.name if ann.professor else 'Unknown')
            data.append({
                'id': ann.id,
                'title': ann.title,
                'content': ann.description,
                'created_by': created_by,
                'role': ann.created_by_role,
                'timestamp': ann.date_posted.isoformat(),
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

# API View to create announcement
@require_http_methods(["POST"])
@login_required
def api_create_announcement(request):
    """API endpoint to create a new announcement"""
    title = request.POST.get('title')
    content = request.POST.get('message')
    
    if not title or not content:
        return JsonResponse({'error': 'Title and content are required'}, status=400)
    
    try:
        if hasattr(request.user, 'authority_profile'):
            announcement = Announcement.objects.create(
                title=title,
                description=content,
                created_by_role='authority',
                authority=request.user.authority_profile
            )
        elif hasattr(request.user, 'professor_profile'):
            announcement = Announcement.objects.create(
                title=title,
                description=content,
                created_by_role='professor',
                professor=request.user.professor_profile
            )
        else:
            return JsonResponse({'error': 'Permission denied'}, status=403)
        
        return JsonResponse({
            'id': announcement.id,
            'success': True,
            'message': 'Announcement created successfully'
        })
    except (DatabaseError, IntegrityError) as e:
        return JsonResponse({'error': 'Failed to create announcement'}, status=500)

@login_required
def auth_make_announcement(request):
    if not hasattr(request.user, 'authority_profile'):
        return redirect(reverse('core:login'))
    
    if request.method == 'POST':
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
                created_by_role='authority',
                authority=request.user.authority_profile,
                department=dept
            )
            messages.success(request, 'Announcement created successfully!')
            return redirect(reverse('accounts:authority_announcements'))
        else:
            messages.error(request, 'Please fill in all fields')
    
    departments = Department.objects.all()
    announcements = Announcement.objects.filter(authority=request.user.authority_profile).order_by('-date_posted')
    return render(request, 'accounts/authority/announcement.html', {'departments': departments, 'announcements': announcements})

@login_required
def auth_view_announcements(request):
    if not hasattr(request.user, 'authority_profile'):
        return redirect(reverse('core:login'))
    try:
        # Render the authority announcements page that exists under accounts templates
        announcements = Announcement.objects.select_related('authority', 'professor', 'department').order_by('-date_posted')
        context = {'announcements': announcements, 'departments': Department.objects.all()}
        return render(request, 'accounts/authority/announcement.html', context)
    except (DatabaseError, IntegrityError):
        messages.error(request, 'Error loading announcements')
        return redirect(reverse('accounts:authority_redirect'))

@login_required
def pro_make_announcement(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    
    if request.method == 'POST':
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
    
    departments = Department.objects.all()
    announcements = Announcement.objects.filter(
        professor=request.user.professor_profile
    ).order_by('-date_posted')
    
    return render(request, 'accounts/professor/make-announcement.html', {'announcements': announcements, 'departments': departments})

@login_required
def pro_view_announcements(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    try:
        # Render the professor announcements view under accounts
        announcements = Announcement.objects.select_related('authority', 'professor', 'department').order_by('-date_posted')
        context = {'announcements': announcements, 'departments': Department.objects.all()}
        return render(request, 'accounts/professor/make-announcement.html', context)
    except (DatabaseError, IntegrityError):
        messages.error(request, 'Error loading announcements')
        return redirect(reverse('accounts:professor_redirect'))

@login_required
def stu_view_announcements(request):
    if not hasattr(request.user, 'student_profile'):
        return redirect(reverse('core:login'))
    try:
        # Students should see announcements filtered by department when available
        from django.db.models import Q
        student = request.user.student_profile
        announcements = Announcement.objects.filter(
            Q(department=None) | Q(department=student.department)
        ).select_related('authority', 'professor', 'department').order_by('-date_posted')
        context = {'announcements': announcements}
        return render(request, 'accounts/student/announcements.html', context)
    except (DatabaseError, IntegrityError):
        messages.error(request, 'Error loading announcements')
        return redirect(reverse('accounts:student_redirect'))

@login_required
@require_http_methods(["POST"])
def edit_announcement(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    
    ann_id = request.POST.get('announcement_id')
    title = request.POST.get('title')
    message = request.POST.get('message')
    dept_id = request.POST.get('department')
    
    try:
        announcement = Announcement.objects.get(id=ann_id, professor=request.user.professor_profile)
        announcement.title = title
        announcement.description = message
        announcement.department = Department.objects.get(id=dept_id) if dept_id else None
        announcement.save()
        messages.success(request, 'Announcement updated successfully!')
    except Announcement.DoesNotExist:
        messages.error(request, 'Announcement not found or permission denied')
    except Exception as e:
        messages.error(request, 'Failed to update announcement')
    
    return redirect(reverse('accounts:professor_make_announcements'))

@login_required
@require_http_methods(["POST"])
def delete_announcement(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    
    ann_id = request.POST.get('announcement_id')
    
    try:
        announcement = Announcement.objects.get(id=ann_id, professor=request.user.professor_profile)
        announcement.delete()
        messages.success(request, 'Announcement deleted successfully!')
    except Announcement.DoesNotExist:
        messages.error(request, 'Announcement not found or permission denied')
    except Exception as e:
        messages.error(request, 'Failed to delete announcement')
    
    return redirect(reverse('accounts:professor_make_announcements'))