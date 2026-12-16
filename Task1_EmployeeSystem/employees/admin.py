
from django.contrib import admin
from .models import Employee, AccessLog


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        'employee_id',
        'name',
        'department',
        'rfid',
        'device_name',
        'is_active',
        'access_allowed',
    )

    search_fields = (
        'employee_id',
        'name',
        'rfid',
        'department',
    )

    list_filter = (
        'department',
        'is_active',
        'access_allowed',
    )


@admin.register(AccessLog)
class AccessLogAdmin(admin.ModelAdmin):

    list_display = (
        'employee',
        'result',
        'device_name',
        'timestamp',
    )

    search_fields = (
        'employee__name',
        'employee__employee_id',
        'device_name',
    )

    list_filter = ('result', 'timestamp')

    readonly_fields = (
        'employee',
        'result',
        'device_name',
        'timestamp',
    )
