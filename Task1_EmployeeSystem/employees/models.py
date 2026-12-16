
from django.db import models


class Employee(models.Model):

    employee_id = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(max_length=100)

    department = models.CharField(max_length=100)

    rfid = models.CharField(
        max_length=50,
        unique=True
    )

    device_id = models.CharField(max_length=50)

    device_name = models.CharField(max_length=100)

    is_active = models.BooleanField(default=True)

    access_allowed = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.employee_id} - {self.name}"



class AccessLog(models.Model):

    ALLOWED = "ALLOWED"
    DENIED = "DENIED"

    ACCESS_CHOICES = [
        (ALLOWED, "Allowed"),
        (DENIED, "Denied"),
    ]

    employee = models.ForeignKey(
        Employee,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="access_logs"
    )

    attempted_rfid = models.CharField(
        max_length=50,
        blank=True
    )

    device_id = models.CharField(
        max_length=50,
        blank=True
    )

    result = models.CharField(
        max_length=10,
        choices=ACCESS_CHOICES
    )

    device_name = models.CharField(max_length=100)

    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        employee_name = self.employee.name if self.employee else "Unknown RFID"
        return f"{employee_name} - {self.result}"
