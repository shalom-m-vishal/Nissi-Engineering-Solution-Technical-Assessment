
from django.contrib import admin
from .models import EmployeeProfile


@admin.register(EmployeeProfile)
class EmployeeProfileAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'user',
        'employee_id',
        'department',
        'mobile_number',
        'created_at'
    )

    search_fields = (
        'employee_id',
        'user__username',
        'user__email',
        'department'
    )

    list_filter = ('department',)
