
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),

    path('employees/', views.employee_list, name='employee_list'),
    path('employees/add/', views.add_employee, name='add_employee'),
    path('employees/edit/<int:employee_id>/', views.edit_employee, name='edit_employee'),
    path('employees/delete/<int:employee_id>/', views.delete_employee, name='delete_employee'),

    path(
        'employees/toggle/<int:employee_id>/<str:action>/',
        views.toggle_employee,
        name='toggle_employee'
    ),

    path('access-control/', views.access_control, name='access_control'),
    path('access-history/', views.access_history, name='access_history'),
]
