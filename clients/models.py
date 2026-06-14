from django.db import models
from leads.models import Lead
from contracts.models import Contract


class Client(models.Model):
    lead = models.OneToOneField(Lead, on_delete=models.CASCADE)
    contract = models.ForeignKey(Contract, on_delete=models.CASCADE)

    def __str__(self):
        return self.lead.full_name
