from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
def professor_submissions(request):
    if not hasattr(request.user, 'professor_profile'):
        return redirect(reverse('core:login'))
    return render(request, 'submissions/professor_submissions.html')

@login_required
def student_submission(request):
    if not hasattr(request.user, 'student_profile'):
        return redirect(reverse('core:login'))
    return render(request, 'submissions/student_submission.html')