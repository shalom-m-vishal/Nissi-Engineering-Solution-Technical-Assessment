
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import user_passes_test
from django import forms

from .models import CleaningSchedule


def admin_required(user):
    return user.is_authenticated and user.is_staff


class CleaningScheduleForm(forms.ModelForm):

    class Meta:
        model = CleaningSchedule

        fields = [
            'assigned_to',
            'cleaning_date',
            'week_number',
            'description',
        ]

        widgets = {
            'assigned_to': forms.Select(attrs={
                'class': 'form-control'
            }),

            'cleaning_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'week_number': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['assigned_to'].queryset = (
            User.objects.filter(
                is_active=True,
                is_staff=False,
                is_superuser=False,
                employee_profile__isnull=False
            ).order_by('first_name', 'username')
        )


@user_passes_test(admin_required, login_url='login')
def cleaning_schedule_list(request):

    schedules = CleaningSchedule.objects.select_related(
        'assigned_to'
    ).order_by('-cleaning_date')

    context = {
        'schedules': schedules,

        'total_schedules': schedules.count(),

        'pending_count': schedules.filter(
            status='Pending'
        ).count(),

        'completed_count': schedules.filter(
            status='Completed'
        ).count(),

        'missed_count': schedules.filter(
            status='Missed'
        ).count(),
    }

    return render(
        request,
        'management/cleaning_schedule_list.html',
        context
    )


@user_passes_test(admin_required, login_url='login')
def cleaning_schedule_add(request):

    if request.method == 'POST':

        form = CleaningScheduleForm(request.POST)

        if form.is_valid():

            schedule = form.save(commit=False)
            schedule.status = 'Pending'
            schedule.save()

            messages.success(
                request,
                'Cleaning schedule assigned successfully.'
            )

            return redirect('cleaning_schedule_list')

    else:

        form = CleaningScheduleForm()

    return render(
        request,
        'management/cleaning_schedule_form.html',
        {
            'form': form,
            'title': 'Assign Cleaning Schedule'
        }
    )
