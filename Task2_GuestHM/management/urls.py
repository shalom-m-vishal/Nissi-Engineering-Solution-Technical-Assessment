
from django.urls import path

from . import (
    views,
    user_views,
    bed_views,
    washing_views,
    cleaning_views,
    issue_views,
    guesthouse_views
)


urlpatterns = [

    # Admin Dashboard
    path(
        'dashboard/',
        views.admin_dashboard,
        name='admin_dashboard'
    ),
# Guest House Management

path(
    'guesthouses/',
    guesthouse_views.guesthouse_list,
    name='guesthouse_list'
),

path(
    'guesthouses/add/',
    guesthouse_views.guesthouse_add,
    name='guesthouse_add'
),

path(
    'guesthouses/edit/<int:guesthouse_id>/',
    guesthouse_views.guesthouse_edit,
    name='guesthouse_edit'
),
    # Employee Management
    path('employees/', user_views.employee_list, name='employee_list'),
    path('employees/add/', user_views.employee_add, name='employee_add'),
    path('employees/edit/<int:user_id>/', user_views.employee_edit, name='employee_edit'),
    path('employees/toggle/<int:user_id>/', user_views.employee_toggle_status, name='employee_toggle_status'),

    # Bed Management
    path('beds/', bed_views.bed_list, name='bed_list'),
    path('beds/add/', bed_views.bed_add, name='bed_add'),
    path('beds/assign/<int:bed_id>/', bed_views.bed_assign, name='bed_assign'),
    path('beds/release/<int:bed_id>/', bed_views.bed_release, name='bed_release'),

    # Washing Machine Management
    path('washing-machines/', washing_views.washing_machine_list, name='washing_machine_list'),
    path('washing-machines/add/', washing_views.washing_machine_add, name='washing_machine_add'),
    path('washing-machines/history/', washing_views.washing_usage_history, name='washing_usage_history'),
    path('washing-machines/<int:machine_id>/maintenance/', washing_views.machine_maintenance, name='machine_maintenance'),
    path('washing-machines/<int:machine_id>/available/', washing_views.machine_mark_available, name='machine_mark_available'),
    path('washing-machines/<int:machine_id>/start/', washing_views.start_machine, name='start_machine'),
    path('washing-machines/<int:machine_id>/stop/', washing_views.stop_machine, name='stop_machine'),

    # Cleaning Schedule Management
    path('cleaning-schedules/', cleaning_views.cleaning_schedule_list, name='cleaning_schedule_list'),
    path('cleaning-schedules/add/', cleaning_views.cleaning_schedule_add, name='cleaning_schedule_add'),

    # Issue Management
    path('issues/', issue_views.issue_list, name='admin_issue_list'),
    path(
        'issues/<int:issue_id>/',
        issue_views.issue_detail,
        name='admin_issue_detail'
    ),
    path(
    'issues/<int:issue_id>/update/',
    issue_views.issue_update,
    name='admin_issue_update'
),
path('guesthouse/', views.guesthouse, name='guesthouse'),
]
