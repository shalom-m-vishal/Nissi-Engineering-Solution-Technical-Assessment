
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import user_passes_test
from django.db import transaction
from django.views.decorators.http import require_POST

from accounts.models import EmployeeProfile
from .forms import EmployeeForm


def admin_required(user):
    return user.is_authenticated and user.is_staff


@user_passes_test(admin_required, login_url='login')
def employee_list(request):

    employees = User.objects.filter(
        is_superuser=False,
        is_staff=False,
        employee_profile__isnull=False
    ).select_related('employee_profile').order_by('username')

    search = request.GET.get('search', '').strip()

    if search:
        employees = employees.filter(
            first_name__icontains=search
        ) | employees.filter(
            employee_profile__employee_id__icontains=search
        ) | employees.filter(
            employee_profile__department__icontains=search
        ) | employees.filter(
            email__icontains=search
        )

    return render(
        request,
        'management/employee_list.html',
        {'employees': employees, 'search': search}
    )


@user_passes_test(admin_required, login_url='login')
def employee_add(request):

    if request.method == 'POST':

        form = EmployeeForm(request.POST)

        if form.is_valid():

            data = form.cleaned_data

            with transaction.atomic():

                user = User.objects.create_user(
                    username=data['username'],
                    email=data['email'],
                    password=data['password'],
                    first_name=data['first_name'],
                    last_name=data['last_name'],
                    is_active=True
                )

                EmployeeProfile.objects.create(
                    user=user,
                    employee_id=data['employee_id'],
                    department=data['department'],
                    mobile_number=data['mobile_number']
                )

            messages.success(
                request,
                'Employee added successfully.'
            )

            return redirect('employee_list')

    else:
        form = EmployeeForm()

    return render(
        request,
        'management/employee_form.html',
        {'form': form, 'page_title': 'Add Employee'}
    )


@user_passes_test(admin_required, login_url='login')
def employee_edit(request, user_id):

    employee = get_object_or_404(
        User.objects.select_related('employee_profile'),
        id=user_id,
        is_superuser=False,
        is_staff=False
    )

    if request.method == 'POST':

        form = EmployeeForm(
            request.POST,
            employee=employee
        )

        if form.is_valid():

            data = form.cleaned_data

            with transaction.atomic():

                employee.first_name = data['first_name']
                employee.last_name = data['last_name']
                employee.username = data['username']
                employee.email = data['email']

                if data['password']:
                    employee.set_password(data['password'])

                employee.save()

                profile = employee.employee_profile
                profile.employee_id = data['employee_id']
                profile.department = data['department']
                profile.mobile_number = data['mobile_number']
                profile.save()

            messages.success(
                request,
                'Employee details updated successfully.'
            )

            return redirect('employee_list')

    else:
        form = EmployeeForm(employee=employee)

    return render(
        request,
        'management/employee_form.html',
        {
            'form': form,
            'page_title': 'Edit Employee'
        }
    )


@user_passes_test(admin_required, login_url='login')
@require_POST
def employee_toggle_status(request, user_id):

    employee = get_object_or_404(
        User,
        id=user_id,
        is_superuser=False,
        is_staff=False
    )

    employee.is_active = not employee.is_active
    employee.save(update_fields=['is_active'])

    messages.success(
        request,
        f'Employee account {"activated" if employee.is_active else "deactivated"} successfully.'
    )

    return redirect('employee_list')
