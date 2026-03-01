from django.db import models
from django.contrib.auth.models import User

class Job(models.Model):
    """Model to store career/job information"""
    name = models.CharField(max_length=200, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name

class JobMetrics(models.Model):
    """Model to store analyzed metrics for each job"""
    job = models.OneToOneField(Job, on_delete=models.CASCADE, related_name='metrics')
    stress_level = models.FloatField(default=5.0)  # Scale 1-10
    work_life_balance = models.FloatField(default=5.0)  # Scale 1-10
    mental_pressure = models.FloatField(default=5.0)  # Scale 1-10
    description = models.TextField(blank=True)
    skills = models.JSONField(default=list, blank=True)  # List of required skills
    
    def __str__(self):
        return f"Metrics for {self.job.name}"

class UserResponse(models.Model):
    """Model to store user's test responses and fit score"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    answers = models.JSONField()  # Store questions and answers
    fit_score = models.FloatField()  # Percentage 0-100
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ['user', 'job']
    
    def __str__(self):
        return f"{self.user.username} - {self.job.name} ({self.fit_score}%)"

class ComparisonHistory(models.Model):
    """Model to track career comparisons made by users"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    careers_compared = models.JSONField()  # List of job names
    date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.username} - {self.date}"
