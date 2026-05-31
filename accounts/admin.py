from django.contrib import admin
from .models import Department, Authority, Professor, Student

# Register your models here.

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)

@admin.register(Authority)
class AuthorityAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'designation', 'department', 'created_at')
    list_filter = ('department', 'created_at')
    search_fields = ('name', 'email')

@admin.register(Professor)
class ProfessorAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'department', 'subject', 'created_at')
    list_filter = ('department', 'created_at')
    search_fields = ('name', 'email')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'department', 'class_name', 'created_at')
    list_filter = ('department', 'created_at')
    search_fields = ('name', 'email')
