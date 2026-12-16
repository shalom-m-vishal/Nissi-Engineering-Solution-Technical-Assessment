
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import user_passes_test
from django.views.decorators.http import require_POST
from django.db import transaction
from django import forms

from .models import Bed, GuestHouse


def admin_required(user):
    return user.is_authenticated and user.is_staff


class BedForm(forms.ModelForm):
    class Meta:
        model = Bed
        fields = ['guest_house', 'bed_number', 'room_number']
        widgets = {
            'guest_house': forms.Select(attrs={'class': 'form-control'}),
            'bed_number': forms.TextInput(attrs={'class': 'form-control'}),
            'room_number': forms.TextInput(attrs={'class': 'form-control'}),
        }


class BedAssignmentForm(forms.Form):
    employee = forms.ModelChoiceField(
        queryset=User.objects.none(),
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    def __init__(self, *args, **kwargs):
        bed = kwargs.pop('bed', None)
        super().__init__(*args, **kwargs)

        assigned_users = Bed.objects.exclude(assigned_to=None).values_list(
            'assigned_to_id', flat=True
        )

        self.fields['employee'].queryset = (
            User.objects.filter(
                is_active=True,
                is_staff=False,
                is_superuser=False,
                employee_profile__isnull=False
            )
            .exclude(id__in=assigned_users)
            .order_by('first_name', 'username')
        )


@user_passes_test(admin_required, login_url='login')
def bed_list(request):
    beds = Bed.objects.select_related(
        'guest_house', 'assigned_to'
    ).order_by('guest_house__name', 'room_number', 'bed_number')

    return render(request, 'management/bed_list.html', {
        'beds': beds,
        'total_beds': beds.count(),
        'available_beds': beds.filter(status='Available').count(),
        'occupied_beds': beds.filter(status='Occupied').count(),
    })


@user_passes_test(admin_required, login_url='login')
def bed_add(request):
    if request.method == 'POST':
        form = BedForm(request.POST)

        if form.is_valid():
            bed = form.save(commit=False)
            bed.status = 'Available'
            bed.assigned_to = None
            bed.save()

            messages.success(request, 'Bed added successfully.')
            return redirect('bed_list')
    else:
        form = BedForm()

    return render(request, 'management/bed_form.html', {
        'form': form,
        'title': 'Add New Bed',
    })


@user_passes_test(admin_required, login_url='login')
def bed_assign(request, bed_id):
    bed = get_object_or_404(Bed, id=bed_id)

    if bed.status != 'Available' or bed.assigned_to_id:
        messages.error(request, 'This bed is not available for assignment.')
        return redirect('bed_list')

    if request.method == 'POST':
        form = BedAssignmentForm(request.POST, bed=bed)

        if form.is_valid():
            employee = form.cleaned_data['employee']

            with transaction.atomic():
                bed = Bed.objects.select_for_update().get(id=bed_id)

                if bed.status != 'Available' or bed.assigned_to_id:
                    messages.error(request, 'This bed is no longer available.')
                    return redirect('bed_list')

                if Bed.objects.filter(assigned_to=employee).exists():
                    messages.error(request, 'This employee already has a bed.')
                    return redirect('bed_list')

                bed.assigned_to = employee
                bed.status = 'Occupied'
                bed.save()

            messages.success(request, 'Bed assigned successfully.')
            return redirect('bed_list')
    else:
        form = BedAssignmentForm(bed=bed)

    return render(request, 'management/bed_assign.html', {
        'form': form,
        'bed': bed,
    })


@require_POST
@user_passes_test(admin_required, login_url='login')
def bed_release(request, bed_id):
    with transaction.atomic():
        bed = get_object_or_404(
            Bed.objects.select_for_update(),
            id=bed_id
        )

        if bed.status == 'Occupied':
            bed.assigned_to = None
            bed.status = 'Available'
            bed.save()
            messages.success(request, 'Bed released successfully.')
        else:
            messages.warning(request, 'This bed is already available.')

    return redirect('bed_list')
