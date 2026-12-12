from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User) #register the custom user model on django
class CustomUserAdmin(UserAdmin): #use the existing django functionality
    fieldsets = UserAdmin.fieldsets + ( #website role section
        ('Website Role', {
            'fields': ('role',) 
        }),
    )

    list_display = ( 
        'username',
        'email',
        'first_name',
        'last_name',
        'role',
        'is_staff',
        'is_active',
    )

    list_filter = ( 
        'role',
        'is_staff',
        'is_active',
    )


    search_fields = (
        'username',
        'email',
        'first_name',
        'last_name',
    )
