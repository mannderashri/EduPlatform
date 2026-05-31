from django.contrib import admin
from .models import LearningMaterial

@admin.register(LearningMaterial)
class LearningMaterialAdmin(admin.ModelAdmin):
    list_display = ('title', 'professor', 'uploaded_on')
    list_filter = ('uploaded_on',)
    search_fields = ('title', 'description')
    readonly_fields = ('uploaded_on',)
