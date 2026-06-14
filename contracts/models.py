from django.db import models
from services.models import Service


class Contract(models.Model):
    name = models.CharField(max_length=255)
    service = models.ForeignKey(Service, on_delete=models.CASCADE)
    document = models.FileField(upload_to="contracts/")
    sign_date = models.DateField()
    duration_months = models.PositiveIntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name
