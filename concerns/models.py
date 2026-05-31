from django.db import models
from accounts.models import Student, Professor, Authority

class Concern(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='concerns')
    title = models.CharField(max_length=200)
    message = models.TextField()
    recipient_type = models.CharField(max_length=20, choices=[('professor', 'Professor'), ('authority', 'Authority'), ('both', 'Both')])
    professor = models.ForeignKey(Professor, on_delete=models.SET_NULL, null=True, blank=True, related_name='received_concerns')
    authority = models.ForeignKey(Authority, on_delete=models.SET_NULL, null=True, blank=True, related_name='received_concerns')
    status = models.CharField(max_length=20, choices=[('open', 'Open'), ('resolved', 'Resolved')], default='open')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.title} - {self.student.name}"
    
    class Meta:
        ordering = ['-created_at']
