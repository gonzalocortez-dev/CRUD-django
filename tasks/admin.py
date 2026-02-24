from django.contrib import admin
from .models import Task

class TaskAdmin(admin.ModelAdmin):
    readonly_fields = ('created_at', 'datecompleted')
  


admin.site.register(Task, TaskAdmin)
# Register your models here.
