
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.db import transaction
from django.utils import timezone

from .models import Issue, IssueStatusHistory


def admin_required(user):
    return user.is_authenticated and user.is_staff


# View All Employee Complaints

@user_passes_test(admin_required, login_url='login')
def issue_list(request):

    issues = Issue.objects.select_related(
        'reported_by'
    ).order_by('-reported_at')

    search = request.GET.get('search', '').strip()
    category = request.GET.get('category', '')
    status = request.GET.get('status', '')

    if search:
        from django.db.models import Q
        issues = issues.filter(
            Q(title__icontains=search) |
            Q(reported_by__username__icontains=search)
        )

    if category:
        issues = issues.filter(category=category)

    if status:
        issues = issues.filter(status=status)

    context = {
        'issues': issues,
        'search': search,
        'selected_category': category,
        'selected_status': status,
        'categories': Issue._meta.get_field('category').choices,
        'statuses': Issue._meta.get_field('status').choices,
    }

    return render(request, 'management/issue_list.html', context)


# View Individual Complaint Details

@user_passes_test(admin_required, login_url='login')
def issue_detail(request, issue_id):

    issue = get_object_or_404(
        Issue.objects.select_related('reported_by'),
        id=issue_id
    )

    history = issue.status_history.select_related(
        'updated_by'
    ).order_by('-updated_at')

    context = {
        'issue': issue,
        'history': history,
        'statuses': Issue._meta.get_field('status').choices,
    }

    return render(request, 'management/issue_detail.html', context)


# Update Complaint Status and HR Response

@user_passes_test(admin_required, login_url='login')
def issue_update(request, issue_id):

    issue = get_object_or_404(Issue, id=issue_id)

    if request.method == 'POST':

        new_status = request.POST.get('status', '')
        remarks = request.POST.get('remarks', '').strip()
        hr_response = request.POST.get('hr_response', '').strip()

        valid_statuses = [
            choice[0]
            for choice in Issue._meta.get_field('status').choices
        ]

        if new_status not in valid_statuses:
            messages.error(request, 'Please select a valid complaint status.')
            return redirect('admin_issue_detail', issue_id=issue.id)

        with transaction.atomic():

            previous_status = issue.status

            issue.status = new_status
            issue.hr_response = hr_response

            if new_status == 'Forwarded to HR' and not issue.forwarded_to_hr_at:
                issue.forwarded_to_hr_at = timezone.now()

            if new_status == 'Resolved' and not issue.resolved_at:
                issue.resolved_at = timezone.now()

            issue.save()

            if previous_status != new_status:
                IssueStatusHistory.objects.create(
                    issue=issue,
                    previous_status=previous_status,
                    new_status=new_status,
                    remarks=remarks,
                    updated_by=request.user
                )

        messages.success(request, 'Complaint updated successfully.')

        return redirect('admin_issue_detail', issue_id=issue.id)

    return redirect('admin_issue_detail', issue_id=issue.id)
