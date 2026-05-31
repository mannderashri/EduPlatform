from django.db import models
from accounts.models import Professor

class LearningMaterial(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    file_path = models.FileField(upload_to='materials/')
    uploaded_on = models.DateTimeField(auto_now_add=True)
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE, related_name='materials')
    
    def __str__(self):
        return f"{self.title} - {self.professor.name}"
    
    class Meta:
        ordering = ['-uploaded_on']
