from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.urls import reverse
from .models import Concern
from accounts.models import Professor, Authority

@login_required
def student_concerns(request):
    if not hasattr(request.user, 'student_profile'):
        return redirect(reverse('core:login'))
    
    if request.method == 'POST':
        title = request.POST.get('title')
        message = request.POST.get('message')
        recipient_type = request.POST.get('recipient_type')
        
        if title and message and recipient_type:
            from django.contrib import messages as django_messages
            
            concern = Concern.objects.create(
                student=request.user.student_profile,
                title=title,
                message=message,
                recipient_type=recipient_type,
                professor=request.user.student_profile.professor if recipient_type in ['professor', 'both'] else None,
                authority=request.user.student_profile.authority if recipient_type in ['authority', 'both'] else None
            )
            django_messages.success(request, 'Concern submitted successfully!')
            return redirect(reverse('accounts:student_concerns'))
        else:
            from django.contrib import messages as django_messages
            django_messages.error(request, 'Please fill in all fields')
    
    concerns = Concern.objects.filter(student=request.user.student_profile).order_by('-created_at')
    
    return render(request, 'accounts/student/concerns.html', {'concerns': concerns})

@login_required
def professor_concerns(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    
    concerns = Concern.objects.filter(
        professor=request.user.professor_profile
    ).select_related('student', 'student__department').order_by('-created_at')
    
    return render(request, 'accounts/professor/concern.html', {'concerns': concerns})

@login_required
def authority_concerns(request):
    if not hasattr(request.user, 'authority_profile'):
        return redirect(reverse('core:login'))
    
    concerns = Concern.objects.filter(
        authority=request.user.authority_profile
    ).select_related('student', 'student__department').order_by('-created_at')
    
    return render(request, 'accounts/authority/concerns.html', {'concerns': concerns})
