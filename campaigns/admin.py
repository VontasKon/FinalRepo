from django.contrib import admin
from .models import Campaign, CampaignMembership


@admin.register(Campaign)
class CampaignAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'dungeon_master',
        'status',
        'start_date',
        'created_at',
    )

    list_filter = (
        'status',
        'created_at',
    )

    search_fields = (
        'name',
        'description',
        'dungeon_master__username',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )


@admin.register(CampaignMembership)
class CampaignMembershipAdmin(admin.ModelAdmin):

    list_display = (
        'campaign',
        'user',
        'role',
        'is_active',
        'joined_at',
    )

    list_filter = (
        'role',
        'is_active',
    )

    search_fields = (
        'campaign__name',
        'user__username',
        'user__email',
    )

    readonly_fields = ('joined_at',)
