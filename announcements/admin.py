from django.contrib import admin
from .models import Announcement

@admin.register(Announcement)
class AnnouncementAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_by_role', 'date_posted')
    list_filter = ('created_by_role', 'date_posted')
    search_fields = ('title', 'description')
    readonly_fields = ('date_posted',)
