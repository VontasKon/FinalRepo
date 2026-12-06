from functools import wraps
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def administrator_required(view_func):
    @login_required
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_administrator:
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return wrapper


def employee_required(view_func):
    @login_required
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.can_view_employee_analytics:
            raise PermissionDenied
        return view_func(request, *args, **kwargs)
    return wrapper
