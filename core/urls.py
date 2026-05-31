from django.urls import path
from . import views, api_views
app_name = 'core'

urlpatterns = [
    path('', views.index, name='index'),
    path('login/', views.login, name='login'),
    path('login/authority/', views.authority_redirect, name='authority_redirect'),
    path('login/professor/', views.professor_redirect, name='professor_redirect'),
    path('login/student/', views.student_redirect, name='student_redirect'),
]