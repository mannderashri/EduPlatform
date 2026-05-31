from django.urls import path
from . import views

app_name = 'announcements'

urlpatterns = [
    # API endpoints
    path('api/', views.api_announcements, name='api_announcements'),
    path('api/create/', views.api_create_announcement, name='api_create_announcement'),
    
    # Page views
    path('authority-make-announcement/', views.auth_make_announcement, name='auth_make_announcement'),
    path('authority-view-announcements/', views.auth_view_announcements, name='auth_view_announcements'),
    path('pro-make-announcement/', views.pro_make_announcement, name='pro_make_announcement'),
    path('pro-view-announcements/', views.pro_view_announcements, name='pro_view_announcements'),
    path('student-announcements/', views.stu_view_announcements, name='stu_view_announcements'),
    path('edit/', views.edit_announcement, name='edit_announcement'),
    path('delete/', views.delete_announcement, name='delete_announcement'),
]