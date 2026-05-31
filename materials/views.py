from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
def professor_materials(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    return render(request, 'accounts/professor/materials.html')

@login_required
def student_materials(request):
    if not hasattr(request.user, 'student_profile'):
        return redirect(reverse('core:login'))
    return render(request, 'accounts/student/materials.html')