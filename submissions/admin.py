from django.contrib import admin
from .models import Submission

@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('task_title', 'student', 'status', 'submitted_on')
    list_filter = ('status', 'submitted_on')
    search_fields = ('task_title', 'student__name')
    readonly_fields = ('submitted_on',)
