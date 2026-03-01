from django.contrib import admin
from .models import Job, JobMetrics, UserResponse, ComparisonHistory

@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['name', 'created_at', 'updated_at']
    search_fields = ['name']

@admin.register(JobMetrics)
class JobMetricsAdmin(admin.ModelAdmin):
    list_display = ['job', 'stress_level', 'work_life_balance', 'mental_pressure']
    list_filter = ['stress_level', 'work_life_balance', 'mental_pressure']

@admin.register(UserResponse)
class UserResponseAdmin(admin.ModelAdmin):
    list_display = ['user', 'job', 'fit_score', 'created_at']
    list_filter = ['fit_score', 'created_at']
    search_fields = ['user__username', 'job__name']

@admin.register(ComparisonHistory)
class ComparisonHistoryAdmin(admin.ModelAdmin):
    list_display = ['user', 'date']
    list_filter = ['date']
    search_fields = ['user__username']
