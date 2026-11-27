from django.contrib import admin
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'campaign',
        'assigned_to',
        'created_by',
        'status',
        'priority',
        'due_date',
    )

    list_filter = (
        'status',
        'priority',
        'due_date',
    )

    search_fields = (
        'title',
        'description',
        'campaign__name',
        'assigned_to__username',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    date_hierarchy = 'created_at'
