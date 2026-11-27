from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    class Role(models.TextChoices):
        ADMINISTRATOR = 'ADMINISTRATOR', 'Administrator'
        DUNGEON_MASTER = 'DUNGEON_MASTER', 'Dungeon Master'
        PLAYER = 'PLAYER', 'Player'
    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.PLAYER
    )
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
