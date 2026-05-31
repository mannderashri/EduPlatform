from django.urls import path
from . import views

app_name = 'concerns'

urlpatterns = [
    path('student/', views.student_concerns, name='student_concerns'),
    path('professor/', views.professor_concerns, name='professor_concerns'),
    path('authority/', views.authority_concerns, name='authority_concerns'),
]
