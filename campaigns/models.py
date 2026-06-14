from django.db import models
from services.models import Service


class Campaign(models.Model):
    name = models.CharField(max_length=255)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    channel = models.CharField(max_length=255)
    budget = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name