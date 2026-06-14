from django.db import models
from campaigns.models import Campaign


class Lead(models.Model):
    full_name = models.CharField(max_length=255)
    phone = models.CharField(max_length=50)
    email = models.EmailField()
    # campaign = models.ForeignKey(Campaign, on_delete=models.SET_NULL, null=True)
    campaign = models.ForeignKey(
        Campaign,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="leads"
    )

    def __str__(self):
        return self.full_name
