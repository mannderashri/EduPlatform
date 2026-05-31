from django.db import models
from django.contrib.auth.models import User
from accounts.models import Department, Authority, Professor, Student

# Create your models here.

class Task(models.Model):
    """Task/Assignment model for assignments created by Authority or Professor"""
    TASK_TYPES = [
        ('Task', 'Task'),
        ('Quiz', 'Quiz'),
    ]
    
    ASSIGNED_TO_CHOICES = [
        ('Professor', 'Professor'),
        ('Student', 'Student'),
    ]
    
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
    ]
    
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_tasks')
    title = models.CharField(max_length=200)
    description = models.TextField()
    task_type = models.CharField(max_length=20, choices=TASK_TYPES, default='Task')
    assigned_to = models.CharField(max_length=20, choices=ASSIGNED_TO_CHOICES, default='Student')
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    deadline = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    progress_percentage = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.task_type}: {self.title} ({self.assigned_to})"
    
    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['created_at']),
            models.Index(fields=['assigned_to']),
            models.Index(fields=['status']),
            models.Index(fields=['deadline']),
            models.Index(fields=['created_by', 'created_at']),
            models.Index(fields=['department', 'assigned_to']),
        ]
