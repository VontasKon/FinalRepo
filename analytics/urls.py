from django.urls import path
from . import views
app_name = 'analytics'
urlpatterns = [
    path(
        'employee/',
        views.employee_dashboard,
        name='employee_dashboard'
    ),
]