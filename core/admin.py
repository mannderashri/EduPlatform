from django.contrib import admin
from .models import Task

# Register your models here.

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'task_type', 'assigned_to', 'status', 'deadline', 'created_by', 'created_at')
    list_filter = ('task_type', 'assigned_to', 'status', 'department', 'created_at')
    search_fields = ('title', 'description')
    readonly_fields = ('created_at', 'updated_at')
