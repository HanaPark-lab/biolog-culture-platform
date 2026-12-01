from django.db import models
from django.utils import timezone
from apps.cultures.models import Culture


class CultureLog(models.Model):

    culture = models.ForeignKey(
        Culture,
        on_delete=models.CASCADE,
        related_name="logs"
    )

    recorded_at = models.DateTimeField(
        default=timezone.now
    )

    temperature = models.FloatField(null=True, blank=True)
    salinity = models.FloatField(null=True, blank=True)
    ph = models.FloatField(null=True, blank=True)
    light_intensity = models.FloatField(null=True, blank=True)
    biomass = models.FloatField(null=True, blank=True)

    memo = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.culture.name} - {self.recorded_at}"