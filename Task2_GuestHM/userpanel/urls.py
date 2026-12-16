
from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.user_dashboard,
        name='user_dashboard'
    ),

    path(
        'raise-issue/',
        views.raise_issue,
        name='raise_issue'
    ),

    path(
        'issue-history/',
        views.issue_history,
        name='issue_history'
    ),

    path(
        'cleaning-tasks/',
        views.my_cleaning_tasks,
        name='my_cleaning_tasks'
    ),

    path(
        'cleaning-tasks/<int:task_id>/complete/',
        views.complete_cleaning_task,
        name='complete_cleaning_task'
    ),

]
