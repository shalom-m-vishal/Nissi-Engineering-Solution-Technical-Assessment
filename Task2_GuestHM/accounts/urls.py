
from django.urls import path
from . import views

urlpatterns = [

    # Employee Login
    path('', views.login_view, name='login'),

    # Employee Registration
    path('register/', views.register_view, name='register'),

    # Logout
    path('logout/', views.logout_view, name='logout'),

]
