from django.db import models
from campaigns.models import Campaign
from django.conf import settings

class DiceRoll(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='dice_rolls'
    )

    campaign = models.ForeignKey(
        Campaign,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='dice_rolls'
    )

    notation = models.CharField(max_length=50)

    results = models.JSONField(default=list)

    modifier = models.IntegerField(default=0)

    total = models.IntegerField()

    rolled_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.user} - {self.notation}: {self.total}'
