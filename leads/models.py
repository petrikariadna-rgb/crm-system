from django.db import models
from campaigns.models import Campaign


class Lead(models.Model):
    STATUS_CHOICES = [
        ("new", "Новый"),
        ("contacted", "Связались"),
        ("proposal", "КП отправлено"),
        ("client", "Стал клиентом"),
    ]

    full_name = models.CharField(
        max_length=255,
        verbose_name="ФИО"
    )

    phone = models.CharField(
        max_length=50,
        verbose_name="Телефон"
    )

    email = models.EmailField(
        verbose_name="Email"
    )

    campaign = models.ForeignKey(
        Campaign,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="leads",
        verbose_name="Кампания"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="new",
        verbose_name="Статус"
    )

    class Meta:
        verbose_name = "Лид"
        verbose_name_plural = "Лиды"
        ordering = ["-id"]

    def __str__(self) -> str:
        return self.full_name