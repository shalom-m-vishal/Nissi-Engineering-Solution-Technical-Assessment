
from django import forms
from .models import Employee


class EmployeeForm(forms.ModelForm):

    class Meta:
        model = Employee

        fields = [
            'employee_id',
            'name',
            'department',
            'rfid',
            'device_id',
            'device_name',
            'is_active',
            'access_allowed',
        ]

        widgets = {
            'employee_id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Employee ID'
            }),

            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Employee Name'
            }),

            'department': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Department'
            }),

            'rfid': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter RFID Card Number'
            }),

            'device_id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Device ID'
            }),

            'device_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter Device Name'
            }),
        }
