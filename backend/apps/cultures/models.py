from django.db import models
from apps.experiments.models import Experiment


class Culture(models.Model):

    STATUS_CHOICES = [
        ("active", "배양 중"),
        ("completed", "배양 완료"),
        ("failed", "배양 실패"),
    ]

    experiment = models.ForeignKey(
        Experiment,
        on_delete=models.CASCADE,
        related_name="cultures"
    )

    name = models.CharField(max_length=100)
    species = models.CharField(max_length=150)
    start_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="active"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name