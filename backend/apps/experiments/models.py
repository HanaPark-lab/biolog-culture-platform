
from django.conf import settings
from django.db import models


class Experiment(models.Model):
    """
    연구자의 실험 정보를 관리하는 모델
    """

    STATUS_CHOICES = [
        ("planned", "실험 예정"),
        ("active", "실험 진행 중"),
        ("completed", "실험 완료"),
        ("cancelled", "실험 중단"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="experiments"
    )

    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    objective = models.TextField(blank=True)
    hypothesis = models.TextField(blank=True)

    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="active"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

        constraints = [
            models.CheckConstraint(
                condition=(
                    models.Q(end_date__isnull=True)
                    | models.Q(end_date__gte=models.F("start_date"))
                ),
                name="experiment_valid_date_range"
            )
        ]

    def __str__(self):
        return self.name
