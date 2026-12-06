from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    class Role(models.TextChoices):
        ADMINISTRATOR = 'ADMINISTRATOR', 'Administrator'
        EMPLOYEE = 'EMPLOYEE', 'Employee'
        CUSTOMER = 'CUSTOMER', 'Customer'
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.CUSTOMER
    )

    @property
    def is_administrator(self):
        return self.is_active and (
            self.is_superuser or
            self.role == self.Role.ADMINISTRATOR
        )
    @property
    def can_view_employee_analytics(self):
        return self.is_active and (
            self.is_administrator or
            self.role == self.Role.EMPLOYEE
        )
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"