from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    # Define your account-related URL patterns here
    path('authority/', views.authority_redirect, name='authority_redirect'),
    path('professor/', views.professor_redirect, name='professor_redirect'),
    path('student/', views.student_redirect, name='student_redirect'),
    
    # Authority URLs
    path('authority/tasks-work/', views.authority_taskswork, name='authority_taskswork'),
    path('authority/announcements/', views.authority_announcements, name='authority_announcements'),
    path('authority/reports/', views.authority_reports, name='authority_reports'),
    path('authority/admission/', views.authority_admission, name='authority_admission'),
    path('authority/admission/submit/', views.authority_admission_submit, name='authority_admission_submit'),
    path('authority/professor/update/', views.authority_professor_update, name='authority_professor_update'),
    path('authority/professor/delete/', views.authority_professor_delete, name='authority_professor_delete'),
    path('authority/concerns/', views.authority_concerns, name='authority_concerns'),
    path('authority/profile/', views.authority_profile, name='authority_profile'),
    path('authority/logout/', views.authority_logout, name='authority_logout'),
    
    # Professor URLs
    path('professor/admission/', views.professor_admission, name='professor_admission'),
    path('professor/admission/submit/', views.professor_admission_submit, name='professor_admission_submit'),
    path('professor/student/update/', views.professor_student_update, name='professor_student_update'),
    path('professor/student/delete/', views.professor_student_delete, name='professor_student_delete'),
    path('professor/view_announcements/', views.professor_view_announcements, name='professor_view_announcements'),
    path('professor/concern/', views.professor_concern, name='professor_concern'),
    path('professor/materials/', views.professor_materials, name='professor_materials'),
    path('professor/tasks/', views.professor_tasks, name='professor_tasks'),
    path('professor/make_announcements/', views.professor_make_announcements, name='professor_make_announcements'),
    path('professor/submission/', views.professor_submission, name='professor_submission'),
    path('professor/profile/', views.professor_profile, name='professor_profile'),
    path('professor/logout/', views.professor_logout, name='professor_logout'),
    
    # Student URLs
    path('student/announcements/', views.student_announcements, name='student_announcements'),
    path('student/materials/', views.student_materials, name='student_materials'),
    path('student/tasks/', views.student_tasks, name='student_tasks'),
    # API for tasks
    path('api/tasks/', views.api_tasks, name='api_tasks'),
    path('student/submissions/', views.student_submissions, name='student_submissions'),
    path('student/concerns/', views.student_concerns, name='student_concerns'),
    path('student/profile/', views.student_profile, name='student_profile'),
    path('student/logout/', views.student_logout, name='student_logout'),
    
    
    
]