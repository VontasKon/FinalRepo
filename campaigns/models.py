from django.db import models
from django.utils.text import slugify
from django.conf import settings

class Campaign(models.Model):

    class Status(models.TextChoices):
        ACTIVE = 'ACTIVE', 'Active'
        COMPLETED = 'COMPLETED', 'Completed'
        PAUSED = 'PAUSED', 'Paused'

    name = models.CharField(max_length=150)

    slug = models.SlugField(
        max_length=170,
        unique=True,
        blank=True
    )

    description = models.TextField(blank=True)

    setting = models.CharField(
        max_length=150,
        blank=True
    )

    dungeon_master = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='managed_campaigns'
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ACTIVE
    )

    start_date = models.DateField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name





class CampaignMembership(models.Model):

    class Role(models.TextChoices):
        PLAYER = 'PLAYER', 'Player'
        CO_DUNGEON_MASTER = 'CO_DM', 'Co-Dungeon Master'

    campaign = models.ForeignKey(
        Campaign,
        on_delete=models.CASCADE,
        related_name='memberships'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='campaign_memberships'
    )

    role = models.CharField(
        max_length=10,
        choices=Role.choices,
        default=Role.PLAYER
    )

    joined_at = models.DateTimeField(auto_now_add=True)

    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['campaign', 'user'],
                name='unique_campaign_membership'
            )
        ]

    def __str__(self):
        return f'{self.user} - {self.campaign}'
