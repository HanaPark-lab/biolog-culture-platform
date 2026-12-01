from django.db import models
from django.core.exceptions import ValidationError

from apps.experiments.models import Experiment
from apps.culture_logs.models import CultureLog


class MeasurementDefinition(models.Model):

    CATEGORY_CHOICES = [
        ("environment", "환경"),
        ("growth", "생육"),
        ("quality", "품질"),
        ("other", "기타"),
    ]

    experiment = models.ForeignKey(
        Experiment,
        on_delete=models.CASCADE,
        related_name="measurement_definitions",
    )

    name = models.CharField(max_length=100)
    unit = models.CharField(max_length=50)

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES,
        default="other",
    )

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

        constraints = [
            models.UniqueConstraint(
                fields=["experiment", "name"],
                name="unique_experiment_measurement",
            ),
        ]

    def __str__(self):
        return f"{self.name} ({self.unit})"


class MeasurementValue(models.Model):

    culture_log = models.ForeignKey(
        CultureLog,
        on_delete=models.CASCADE,
        related_name="measurement_values",
    )

    definition = models.ForeignKey(
        MeasurementDefinition,
        on_delete=models.CASCADE,
        related_name="values",
    )

    value = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["id"]

        constraints = [
            models.UniqueConstraint(
                fields=["culture_log", "definition"],
                name="unique_log_measurement_value",
            ),
        ]

    def clean(self):
        super().clean()

        if self.culture_log_id and self.definition_id:
            if (
                self.culture_log.culture.experiment_id
                != self.definition.experiment_id
            ):
                raise ValidationError(
                    "동일한 실험의 측정 항목만 사용할 수 있습니다."
                )

    def __str__(self):
        return f"{self.definition.name}: {self.value}"