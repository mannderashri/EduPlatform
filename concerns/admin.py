from django.contrib import admin
from .models import Concern

@admin.register(Concern)
class ConcernAdmin(admin.ModelAdmin):
    list_display = ['title', 'student', 'recipient_type', 'status', 'created_at']
    list_filter = ['status', 'recipient_type', 'created_at']
    search_fields = ['title', 'message', 'student__name']
