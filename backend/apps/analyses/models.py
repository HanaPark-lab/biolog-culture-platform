
from django.db import models
from apps.cultures.models import Culture


class AnalysisResult(models.Model):
    """
    AI 분석 작업 및 결과 관리
    """

    ANALYSIS_TYPE_CHOICES = [
        ("growth_prediction", "성장 예측"),
        ("anomaly_detection", "이상 탐지"),
    ]

    STATUS_CHOICES = [
        ("pending", "분석 대기"),
        ("processing", "분석 중"),
        ("success", "분석 완료"),
        ("failed", "분석 실패"),
    ]

    culture = models.ForeignKey(
        Culture,
        on_delete=models.CASCADE,
        related_name="analyses"
    )

    analysis_type = models.CharField(
        max_length=30,
        choices=ANALYSIS_TYPE_CHOICES
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="pending"
    )

    model_name = models.CharField(
        max_length=100,
        blank=True
    )

    model_version = models.CharField(
        max_length=50,
        blank=True
    )

    input_snapshot = models.JSONField(
        default=dict,
        blank=True
    )

    result = models.JSONField(
        default=dict,
        blank=True
    )

    error_message = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.culture.name} - {self.analysis_type}"


class PredictionPoint(models.Model):
    """
    날짜별 생체량 예측 결과 관리
    """

    analysis = models.ForeignKey(
        AnalysisResult,
        on_delete=models.CASCADE,
        related_name="prediction_points"
    )

    predicted_date = models.DateField()
    predicted_biomass = models.FloatField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["predicted_date"]

        constraints = [
            models.UniqueConstraint(
                fields=["analysis", "predicted_date"],
                name="unique_prediction_date"
            ),
            models.CheckConstraint(
                condition=models.Q(predicted_biomass__gte=0),
                name="valid_predicted_biomass"
            )
        ]

    def __str__(self):
        return f"{self.predicted_date}: {self.predicted_biomass}g"
