
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django import forms

from .models import GuestHouse


def admin_required(user):
    return user.is_authenticated and user.is_staff


class GuestHouseForm(forms.ModelForm):

    class Meta:
        model = GuestHouse

        fields = [
            'name',
            'address',
            'city',
            'state',
            'pincode',
            'location_url',
            'description'
        ]

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'state': forms.TextInput(attrs={'class': 'form-control'}),
            'pincode': forms.TextInput(attrs={'class': 'form-control'}),
            'location_url': forms.URLInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
        }


@user_passes_test(admin_required, login_url='login')
def guesthouse_list(request):

    guesthouses = GuestHouse.objects.all().order_by('name')

    return render(
        request,
        'management/guesthouse_list.html',
        {'guesthouses': guesthouses}
    )


@user_passes_test(admin_required, login_url='login')
def guesthouse_add(request):

    if request.method == 'POST':

        form = GuestHouseForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Guest House added successfully.'
            )

            return redirect('guesthouse_list')

    else:
        form = GuestHouseForm()

    return render(
        request,
        'management/guesthouse_form.html',
        {
            'form': form,
            'title': 'Add Guest House'
        }
    )


@user_passes_test(admin_required, login_url='login')
def guesthouse_edit(request, guesthouse_id):

    guesthouse = get_object_or_404(
        GuestHouse,
        id=guesthouse_id
    )

    if request.method == 'POST':

        form = GuestHouseForm(
            request.POST,
            instance=guesthouse
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Guest House details updated successfully.'
            )

            return redirect('guesthouse_list')

    else:
        form = GuestHouseForm(instance=guesthouse)

    return render(
        request,
        'management/guesthouse_form.html',
        {
            'form': form,
            'title': 'Edit Guest House'
        }
    )
