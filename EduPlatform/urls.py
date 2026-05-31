"""
URL configuration for EduPlatform project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from core import api_views
from announcements import views as ann_views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls',namespace='core')),   
    path('accounts/', include('accounts.urls',namespace='accounts')),
    path('materials/', include('materials.urls',namespace='materials')),
    path('announcements/', include('announcements.urls',namespace='announcements')),
    path('submissions/', include('submissions.urls',namespace='submissions')),
    path('concerns/', include('concerns.urls',namespace='concerns')),
    
    # API Endpoints
    path('api/announcements/', ann_views.api_announcements, name='api_announcements'),
    path('api/announcements/create/', ann_views.api_create_announcement, name='api_create_announcement'),
    path('api/tasks/', api_views.api_tasks, name='api_tasks'),
    path('api/tasks/create/', api_views.api_create_task, name='api_create_task'),
    path('api/tasks/<int:task_id>/delete/', api_views.api_delete_task, name='api_delete_task'),
    path('api/materials/', api_views.api_materials, name='api_materials'),
    path('api/materials/create/', api_views.api_create_material, name='api_create_material'),
    path('api/materials/<int:material_id>/delete/', api_views.api_delete_material, name='api_delete_material'),
    path('api/submissions/', api_views.api_submissions, name='api_submissions'),
    path('api/submissions/create/', api_views.api_create_submission, name='api_create_submission'),
    path('api/submissions/my/', api_views.api_my_submissions, name='api_my_submissions'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
