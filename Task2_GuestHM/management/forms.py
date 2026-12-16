
from django import forms
from django.contrib.auth.models import User
from accounts.models import EmployeeProfile


class EmployeeForm(forms.Form):

    first_name = forms.CharField(max_length=150)

    last_name = forms.CharField(
        max_length=150,
        required=False
    )

    username = forms.CharField(max_length=150)

    email = forms.EmailField()

    employee_id = forms.CharField(max_length=30)

    department = forms.CharField(max_length=100)

    mobile_number = forms.CharField(max_length=15)

    password = forms.CharField(
        required=False,
        widget=forms.PasswordInput
    )

    def __init__(self, *args, **kwargs):
        self.employee = kwargs.pop('employee', None)
        super().__init__(*args, **kwargs)

        if self.employee:
            profile = self.employee.employee_profile

            self.fields['first_name'].initial = self.employee.first_name
            self.fields['last_name'].initial = self.employee.last_name
            self.fields['username'].initial = self.employee.username
            self.fields['email'].initial = self.employee.email
            self.fields['employee_id'].initial = profile.employee_id
            self.fields['department'].initial = profile.department
            self.fields['mobile_number'].initial = profile.mobile_number

    def clean_username(self):

        username = self.cleaned_data['username']

        users = User.objects.filter(username=username)

        if self.employee:
            users = users.exclude(pk=self.employee.pk)

        if users.exists():
            raise forms.ValidationError(
                'This username is already registered.'
            )

        return username

    def clean_email(self):

        email = self.cleaned_data['email']

        users = User.objects.filter(email=email)

        if self.employee:
            users = users.exclude(pk=self.employee.pk)

        if users.exists():
            raise forms.ValidationError(
                'This email is already registered.'
            )

        return email

    def clean_employee_id(self):

        employee_id = self.cleaned_data['employee_id']

        profiles = EmployeeProfile.objects.filter(
            employee_id=employee_id
        )

        if self.employee:
            profiles = profiles.exclude(
                user=self.employee
            )

        if profiles.exists():
            raise forms.ValidationError(
                'Employee ID already exists.'
            )

        return employee_id

    def clean_password(self):

        password = self.cleaned_data.get('password')

        if not self.employee and not password:
            raise forms.ValidationError(
                'Password is required for a new employee.'
            )

        return password
