from django.urls import path
from . import views

app_name = 'submissions'

urlpatterns = [
    path('professor-submissions/', views.professor_submissions, name='professor_submissions'),
    path('student-submission/', views.student_submission, name='student_submission'),
]