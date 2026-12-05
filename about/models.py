from django.db import models
class Employee(models.Model):
    name = models.CharField(max_length=150)
    position = models.CharField(max_length=100)
    description = models.TextField(max_length=1000)
    image = models.ImageField(
        upload_to='employees/',
        blank=True
    )

    def __str__(self):
        return self.name
