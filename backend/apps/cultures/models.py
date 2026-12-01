
from django.db import models
from apps.experiments.models import Experiment


class Culture(models.Model):
    """
    실험별 배양체 및 처리구 관리 모델
    """

    STATUS_CHOICES = [
        ("active", "배양 중"),
        ("completed", "배양 완료"),
        ("failed", "배양 실패"),
    ]

    GROUP_CHOICES = [
        ("control", "대조구"),
        ("treatment", "처리구"),
        ("unspecified", "미지정"),
    ]

    experiment = models.ForeignKey(
        Experiment,
        on_delete=models.CASCADE,
        related_name="cultures"
    )

    name = models.CharField(max_length=100)
    species = models.CharField(max_length=150)

    group_type = models.CharField(
        max_length=20,
        choices=GROUP_CHOICES,
        default="unspecified"
    )

    replicate = models.PositiveIntegerField(default=1)
    medium = models.CharField(max_length=100, blank=True)

    conditions = models.JSONField(
        default=dict,
        blank=True
    )

    start_date = models.DateField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="active"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name", "replicate"]

        constraints = [
            models.UniqueConstraint(
                fields=["experiment", "name", "replicate"],
                name="unique_culture_replicate"
            ),
            models.CheckConstraint(
                condition=models.Q(replicate__gte=1),
                name="culture_positive_replicate"
            )
        ]

    def __str__(self):
        return self.name
