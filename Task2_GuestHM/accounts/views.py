
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction

from .forms import (
    EmployeeLoginForm,
    EmployeeRegistrationForm
)

from .models import EmployeeProfile


def login_view(request):

    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')

        return redirect('user_dashboard')

    if request.method == 'POST':

        form = EmployeeLoginForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            if user.is_staff:
                return redirect('admin_dashboard')

            return redirect('user_dashboard')

        else:
            messages.error(
                request,
                'Invalid username or password.'
            )

    else:
        form = EmployeeLoginForm()

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )


def register_view(request):

    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect('admin_dashboard')

        return redirect('user_dashboard')

    if request.method == 'POST':

        form = EmployeeRegistrationForm(request.POST)

        if form.is_valid():

            with transaction.atomic():

                user = form.save(commit=False)

                user.email = form.cleaned_data['email']
                user.first_name = form.cleaned_data['first_name']

                # Public registration must never create admin accounts.
                user.is_staff = False
                user.is_superuser = False

                user.save()

                EmployeeProfile.objects.create(
                    user=user,
                    employee_id=form.cleaned_data['employee_id'],
                    department=form.cleaned_data['department'],
                    mobile_number=form.cleaned_data['mobile_number']
                )

            messages.success(
                request,
                'Registration successful! Please log in.'
            )

            return redirect('login')

        else:
            messages.error(
                request,
                'Please correct the errors in the registration form.'
            )

    else:
        form = EmployeeRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


@login_required
def logout_view(request):

    logout(request)

    messages.success(
        request,
        'You have logged out successfully.'
    )

    return redirect('login')
