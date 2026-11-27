from django.contrib import admin
from .models import DiceRoll


@admin.register(DiceRoll)
class DiceRollAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'campaign',
        'notation',
        'total',
        'rolled_at',
    )

    list_filter = (
        'notation',
        'rolled_at',
    )

    search_fields = (
        'user__username',
        'campaign__name',
        'notation',
    )

    readonly_fields = ('rolled_at',)

    date_hierarchy = 'rolled_at'
