
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.http import require_POST
from django import forms
from django.db import transaction
from django.utils import timezone

from .models import WashingMachine, WashingMachineUsage


def admin_required(user):
    return user.is_authenticated and user.is_staff


class WashingMachineForm(forms.ModelForm):

    class Meta:
        model = WashingMachine
        fields = ['machine_name', 'machine_number']

        widgets = {
            'machine_name': forms.TextInput(attrs={'class': 'form-control'}),
            'machine_number': forms.TextInput(attrs={'class': 'form-control'}),
        }


@user_passes_test(admin_required, login_url='login')
def washing_machine_list(request):

    machines = WashingMachine.objects.select_related(
        'current_user'
    ).order_by('machine_number')

    return render(request, 'management/washing_machine_list.html', {
        'machines': machines,
        'total_machines': machines.count(),
        'available_machines': machines.filter(status='Available').count(),
        'in_use_machines': machines.filter(status='In Use').count(),
        'maintenance_machines': machines.filter(status='Maintenance').count(),
    })


@user_passes_test(admin_required, login_url='login')
def washing_machine_add(request):

    if request.method == 'POST':
        form = WashingMachineForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Washing machine added successfully.')
            return redirect('washing_machine_list')

    else:
        form = WashingMachineForm()

    return render(request, 'management/washing_machine_form.html', {
        'form': form,
        'title': 'Add Washing Machine',
    })


@login_required
@require_POST
def start_machine(request, machine_id):

    with transaction.atomic():

        machine = get_object_or_404(
            WashingMachine.objects.select_for_update(),
            id=machine_id
        )

        if machine.status != 'Available':

            messages.error(
                request,
                'This machine is not currently available.'
            )

            if request.user.is_staff:
                return redirect('admin_dashboard')

            return redirect('user_dashboard')

        machine.status = 'In Use'
        machine.current_user = request.user
        machine.usage_start_time = timezone.now()
        machine.save()

        WashingMachineUsage.objects.create(
            machine=machine,
            user=request.user,
            start_time=machine.usage_start_time
        )

    messages.success(request, 'Washing machine started successfully.')

    if request.user.is_staff:
        return redirect('admin_dashboard')

    return redirect('user_dashboard')


@login_required
@require_POST
def stop_machine(request, machine_id):

    with transaction.atomic():

        machine = get_object_or_404(
            WashingMachine.objects.select_for_update(),
            id=machine_id
        )

        if machine.status != 'In Use':

            messages.error(
                request,
                'This machine is not currently in use.'
            )

            if request.user.is_staff:
                return redirect('admin_dashboard')

            return redirect('user_dashboard')

        if machine.current_user_id != request.user.id and not request.user.is_staff:

            messages.error(
                request,
                'You cannot stop another employee’s machine.'
            )

            return redirect('user_dashboard')

        usage = WashingMachineUsage.objects.filter(
            machine=machine,
            end_time__isnull=True
        ).order_by('-start_time').first()

        if usage:
            usage.end_time = timezone.now()
            usage.save()

        machine.status = 'Available'
        machine.current_user = None
        machine.usage_start_time = None
        machine.save()

    messages.success(request, 'Washing machine stopped successfully.')

    if request.user.is_staff:
        return redirect('admin_dashboard')

    return redirect('user_dashboard')


@user_passes_test(admin_required, login_url='login')
@require_POST
def machine_maintenance(request, machine_id):

    with transaction.atomic():

        machine = get_object_or_404(
            WashingMachine.objects.select_for_update(),
            id=machine_id
        )

        if machine.status == 'In Use':

            usage = WashingMachineUsage.objects.filter(
                machine=machine,
                end_time__isnull=True
            ).order_by('-start_time').first()

            if usage:
                usage.end_time = timezone.now()
                usage.save()

        machine.status = 'Maintenance'
        machine.current_user = None
        machine.usage_start_time = None
        machine.save()

    messages.success(request, 'Machine marked for maintenance.')

    return redirect('admin_dashboard')


@user_passes_test(admin_required, login_url='login')
@require_POST
def machine_mark_available(request, machine_id):

    machine = get_object_or_404(WashingMachine, id=machine_id)

    if machine.status != 'Maintenance':

        messages.error(
            request,
            'Only machines under maintenance can be restored here.'
        )

    else:

        machine.status = 'Available'
        machine.current_user = None
        machine.usage_start_time = None
        machine.save()

        messages.success(request, 'Machine is now available.')

    return redirect('admin_dashboard')


@user_passes_test(admin_required, login_url='login')
def washing_usage_history(request):

    usage_records = WashingMachineUsage.objects.select_related(
        'machine', 'user'
    ).order_by('-start_time')

    return render(request, 'management/washing_usage_history.html', {
        'usage_records': usage_records,
    })
