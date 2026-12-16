
from django.contrib import admin

from .models import (
    GuestHouse,
    Bed,
    WashingMachine,
    WashingMachineUsage,
    CleaningSchedule,
    Issue,
    IssueStatusHistory
)


@admin.register(GuestHouse)
class GuestHouseAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'city', 'state')
    search_fields = ('name', 'city', 'address')


@admin.register(Bed)
class BedAdmin(admin.ModelAdmin):
    list_display = (
        'bed_number',
        'room_number',
        'guest_house',
        'status',
        'assigned_to'
    )
    list_filter = ('status', 'guest_house')
    search_fields = ('bed_number', 'room_number')


@admin.register(WashingMachine)
class WashingMachineAdmin(admin.ModelAdmin):
    list_display = (
        'machine_name',
        'machine_number',
        'status',
        'current_user',
        'usage_start_time'
    )
    list_filter = ('status',)


@admin.register(WashingMachineUsage)
class WashingMachineUsageAdmin(admin.ModelAdmin):
    list_display = (
        'machine',
        'user',
        'start_time',
        'end_time'
    )


@admin.register(CleaningSchedule)
class CleaningScheduleAdmin(admin.ModelAdmin):
    list_display = (
        'assigned_to',
        'cleaning_date',
        'week_number',
        'status'
    )
    list_filter = ('status', 'cleaning_date')


@admin.register(Issue)
class IssueAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'reported_by',
        'category',
        'status',
        'reported_at'
    )
    list_filter = ('category', 'status')
    search_fields = (
        'title',
        'description',
        'reported_by__username'
    )
    readonly_fields = ('reported_at',)


@admin.register(IssueStatusHistory)
class IssueStatusHistoryAdmin(admin.ModelAdmin):
    list_display = (
        'issue',
        'previous_status',
        'new_status',
        'updated_by',
        'updated_at'
    )
    list_filter = ('new_status',)
