
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from django.db.models import Q
from django.contrib.auth.decorators import login_required

from .models import Employee, AccessLog
from .forms import EmployeeForm


@login_required
def dashboard(request):
    total_employees = Employee.objects.count()
    active_employees = Employee.objects.filter(is_active=True).count()
    inactive_employees = Employee.objects.filter(is_active=False).count()

    access_allowed = Employee.objects.filter(
        is_active=True,
        access_allowed=True
    ).count()

    access_denied = Employee.objects.filter(
        access_allowed=False
    ).count()

    recent_logs = AccessLog.objects.select_related(
        'employee'
    ).order_by('-timestamp')[:5]

    return render(request, 'employees/dashboard.html', {
        'total_employees': total_employees,
        'active_employees': active_employees,
        'inactive_employees': inactive_employees,
        'access_allowed': access_allowed,
        'access_denied': access_denied,
        'recent_logs': recent_logs,
    })


@login_required
def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(request, 'employees/employee_form.html', {
        'form': form,
        'title': 'Add Employee'
    })


@login_required
def employee_list(request):
    employees = Employee.objects.all().order_by('-created_at')
    search = request.GET.get('search', '').strip()

    if search:
        employees = employees.filter(
            Q(name__icontains=search) |
            Q(employee_id__icontains=search)
        )

    return render(request, 'employees/employee_list.html', {
        'employees': employees,
        'search': search
    })


@login_required
def edit_employee(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)

    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm(instance=employee)

    return render(request, 'employees/employee_form.html', {
        'form': form,
        'title': 'Edit Employee'
    })


@login_required
def delete_employee(request, employee_id):
    employee = get_object_or_404(Employee, id=employee_id)

    if request.method == 'POST':
        employee.delete()
        return redirect('employee_list')

    return render(request, 'employees/confirm_delete.html', {
        'employee': employee
    })


@login_required
@require_POST
def toggle_employee(request, employee_id, action):
    employee = get_object_or_404(Employee, id=employee_id)

    if action == 'active':
        employee.is_active = not employee.is_active
    elif action == 'access':
        employee.access_allowed = not employee.access_allowed
    else:
        return redirect('employee_list')

    employee.save()
    return redirect('employee_list')


@login_required
def access_control(request):
    result = None
    message = ''

    if request.method == 'POST':
        rfid = request.POST.get('rfid', '').strip()
        device_id = request.POST.get('device_id', '').strip()

        try:
            employee = Employee.objects.get(rfid=rfid)

            if (
                employee.is_active
                and employee.access_allowed
                and employee.device_id == device_id
            ):
                result = 'ALLOWED'
                message = 'Access granted successfully.'
            else:
                result = 'DENIED'

                if not employee.is_active:
                    message = 'Access denied: Employee is inactive.'
                elif not employee.access_allowed:
                    message = 'Access denied: Permission is disabled.'
                else:
                    message = 'Access denied: Device ID does not match.'

            AccessLog.objects.create(
                employee=employee,
                attempted_rfid=rfid,
                device_id=device_id,
                result=result,
                device_name=employee.device_name
            )

        except Employee.DoesNotExist:
            result = 'DENIED'
            message = 'Access denied: RFID card not registered.'

            AccessLog.objects.create(
                employee=None,
                attempted_rfid=rfid,
                device_id=device_id,
                result='DENIED',
                device_name='Unknown Device'
            )

    return render(request, 'employees/access_control.html', {
        'result': result,
        'message': message
    })


@login_required
def access_history(request):
    logs = AccessLog.objects.select_related(
        'employee'
    ).order_by('-timestamp')

    result = request.GET.get('result', '').strip()

    if result in ('ALLOWED', 'DENIED'):
        logs = logs.filter(result=result)

    search = request.GET.get('search', '').strip()

    if search:
        logs = logs.filter(
            Q(employee__name__icontains=search) |
            Q(employee__employee_id__icontains=search) |
            Q(attempted_rfid__icontains=search) |
            Q(device_id__icontains=search)
        )

    return render(request, 'employees/access_history.html', {
        'logs': logs,
        'result_filter': result,
        'search': search
    })
