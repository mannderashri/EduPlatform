from django.db import models
from accounts.models import Authority, Professor

class Announcement(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    date_posted = models.DateTimeField(auto_now_add=True)
    created_by_role = models.CharField(max_length=20, choices=[('authority', 'Authority'), ('professor', 'Professor')])
    authority = models.ForeignKey(Authority, on_delete=models.CASCADE, null=True, blank=True, related_name='announcements')
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE, null=True, blank=True, related_name='announcements')
    department = models.ForeignKey('accounts.Department', on_delete=models.SET_NULL, null=True, blank=True, related_name='announcements')
    target_audience = models.CharField(max_length=20, choices=[('professor', 'Professor'), ('student', 'Student'), ('both', 'Both')], default='both')
    
    def __str__(self):
        return f"{self.title} - {self.created_by_role}"
    
    class Meta:
        ordering = ['-date_posted']
