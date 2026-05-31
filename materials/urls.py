from django.urls import path
from . import views

app_name = 'materials'

urlpatterns = [
    path('professor/', views.professor_materials, name='professor_materials'),
    path('student/', views.student_materials, name='student_materials'),
]