
from django.db import models
from django.contrib.auth.models import User


# 1. Guest House Details
class GuestHouse(models.Model):

    name = models.CharField(max_length=150)

    address = models.TextField()

    city = models.CharField(max_length=100)

    state = models.CharField(max_length=100)

    pincode = models.CharField(max_length=10)

    location_url = models.URLField(blank=True)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


# 2. Bed Management
class Bed(models.Model):

    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('Occupied', 'Occupied'),
    ]

    guest_house = models.ForeignKey(
        GuestHouse,
        on_delete=models.CASCADE,
        related_name='beds'
    )

    bed_number = models.CharField(max_length=20)

    room_number = models.CharField(max_length=20)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Available'
    )

    assigned_to = models.OneToOneField(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_bed'
    )

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('guest_house', 'bed_number')

    def __str__(self):
        return f"Room {self.room_number} - Bed {self.bed_number}"


# 3. Washing Machine Monitoring
class WashingMachine(models.Model):

    STATUS_CHOICES = [
        ('Available', 'Available'),
        ('In Use', 'In Use'),
        ('Maintenance', 'Maintenance'),
    ]

    machine_name = models.CharField(max_length=100)

    machine_number = models.CharField(
        max_length=30,
        unique=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Available'
    )

    current_user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    usage_start_time = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.machine_name


# 4. Washing Machine Usage History
class WashingMachineUsage(models.Model):

    machine = models.ForeignKey(
        WashingMachine,
        on_delete=models.CASCADE,
        related_name='usage_history'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True
    )

    start_time = models.DateTimeField()

    end_time = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.machine.machine_name} - {self.user}"


# 5. Kitchen Cleaning Schedule
class CleaningSchedule(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Completed', 'Completed'),
        ('Missed', 'Missed'),
    ]

    assigned_to = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='cleaning_tasks'
    )

    cleaning_date = models.DateField()

    week_number = models.PositiveIntegerField()

    description = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )

    completion_photo = models.ImageField(
        upload_to='cleaning_photos/',
        blank=True,
        null=True
    )

    completion_details = models.TextField(blank=True)

    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Cleaning - {self.cleaning_date}"


# 6. Issue / Complaint Management
class Issue(models.Model):

    CATEGORY_CHOICES = [
        ('Electrical', 'Electrical'),
        ('Plumbing', 'Plumbing'),
        ('Cleaning', 'Cleaning'),
        ('Washing Machine', 'Washing Machine'),
        ('Furniture', 'Furniture'),
        ('Other', 'Other'),
    ]

    STATUS_CHOICES = [
        ('Submitted', 'Submitted'),
        ('Under Review', 'Under Review'),
        ('Forwarded to HR', 'Forwarded to HR'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
        ('Closed', 'Closed'),
    ]

    reported_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='reported_issues'
    )

    category = models.CharField(
        max_length=30,
        choices=CATEGORY_CHOICES
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    photograph = models.ImageField(
        upload_to='issue_photos/',
        blank=True,
        null=True
    )

    reported_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Submitted'
    )

    hr_response = models.TextField(blank=True)

    forwarded_to_hr_at = models.DateTimeField(
        null=True,
        blank=True
    )

    resolved_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"ISSUE-{self.id}: {self.title}"


# 7. Issue Status History
class IssueStatusHistory(models.Model):

    issue = models.ForeignKey(
        Issue,
        on_delete=models.CASCADE,
        related_name='status_history'
    )

    previous_status = models.CharField(max_length=30)

    new_status = models.CharField(max_length=30)

    remarks = models.TextField(blank=True)

    updated_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True
    )

    updated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Issue {self.issue.id}: {self.new_status}"
