
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone

from management.models import (
    GuestHouse,
    Bed,
    WashingMachine,
    Issue,
    CleaningSchedule
)

from .forms import IssueForm


# Employee Dashboard

@login_required
def user_dashboard(request):

    guest_houses = GuestHouse.objects.all().order_by('-id')

    beds = Bed.objects.all().select_related(
        'assigned_to',
        'guest_house'
    )

    machines = WashingMachine.objects.all()

    issues = Issue.objects.filter(
        reported_by=request.user
    ).order_by('-reported_at')[:5]

    context = {
        'guest_houses': guest_houses,
        'beds': beds,
        'total_beds': beds.count(),
        'available_beds': beds.filter(status='Available').count(),
        'occupied_beds': beds.filter(status='Occupied').count(),
        'machines': machines,
        'issues': issues,
    }

    return render(
        request,
        'userpanel/dashboard.html',
        context
    )


# Raise Issue

@login_required
def raise_issue(request):

    if request.method == 'POST':

        form = IssueForm(request.POST, request.FILES)

        if form.is_valid():

            issue = form.save(commit=False)
            issue.reported_by = request.user
            issue.save()

            messages.success(
                request,
                f'Your complaint ISSUE-{issue.id} was submitted successfully.'
            )

            return redirect('issue_history')

    else:
        form = IssueForm()

    return render(
        request,
        'userpanel/raise_issue.html',
        {'form': form}
    )


# Employee Issue History

@login_required
def issue_history(request):

    issues = Issue.objects.filter(
        reported_by=request.user
    ).prefetch_related(
        'status_history'
    ).order_by('-reported_at')

    return render(
        request,
        'userpanel/issue_history.html',
        {'issues': issues}
    )


# View Assigned Cleaning Tasks

@login_required
def my_cleaning_tasks(request):

    tasks = CleaningSchedule.objects.filter(
        assigned_to=request.user
    ).order_by('-cleaning_date')

    return render(
        request,
        'userpanel/my_cleaning_tasks.html',
        {'tasks': tasks}
    )


# Complete Cleaning Task

@login_required
def complete_cleaning_task(request, task_id):

    if request.method != 'POST':
        return redirect('my_cleaning_tasks')

    task = get_object_or_404(
        CleaningSchedule,
        id=task_id,
        assigned_to=request.user
    )

    if task.status != 'Pending':
        messages.error(
            request,
            'This cleaning task cannot be completed again.'
        )
        return redirect('my_cleaning_tasks')

    completion_details = request.POST.get(
        'completion_details', ''
    ).strip()

    completion_photo = request.FILES.get(
        'completion_photo'
    )

    if not completion_details:
        messages.error(
            request,
            'Please enter the cleaning completion details.'
        )
        return redirect('my_cleaning_tasks')

    task.status = 'Completed'
    task.completion_details = completion_details
    task.completion_photo = completion_photo
    task.completed_at = timezone.now()

    task.save()

    messages.success(
        request,
        'Cleaning task marked as completed successfully.'
    )

    return redirect('my_cleaning_tasks')
