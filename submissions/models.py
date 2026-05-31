from django.db import models
from accounts.models import Student, Professor, Authority

class Submission(models.Model):
    task_title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    due_date = models.DateTimeField()
    submitted_on = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=[('pending', 'Pending'), ('submitted', 'Submitted'), ('graded', 'Graded')], default='pending')
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='submissions')
    professor = models.ForeignKey(Professor, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_submissions')
    authority = models.ForeignKey(Authority, on_delete=models.SET_NULL, null=True, blank=True, related_name='monitored_submissions')
    file = models.FileField(upload_to='submissions/', null=True, blank=True)
    marks = models.IntegerField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.task_title} - {self.student.name}"
    
    class Meta:
        ordering = ['-submitted_on']
