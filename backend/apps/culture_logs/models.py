
from django.db import models
from django.utils import timezone
from django.core.validators import MinValueValidator, MaxValueValidator

from apps.cultures.models import Culture


class CultureLog(models.Model):
    """
    배양 환경 및 생물학적 측정 데이터 관리 모델
    """

    BIOMASS_TYPE_CHOICES = [
        ("fresh", "습중량"),
        ("dry", "건중량"),
        ("unspecified", "미지정"),
    ]

    culture = models.ForeignKey(
        Culture,
        on_delete=models.CASCADE,
        related_name="logs"
    )

    recorded_at = models.DateTimeField(
        default=timezone.now
    )

    temperature = models.FloatField(
        null=True,
        blank=True,
        help_text="수온 (°C)"
    )

    salinity = models.FloatField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0)],
        help_text="염분 (PSU)"
    )

    ph = models.FloatField(
        null=True,
        blank=True,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(14)
        ]
    )

    light_intensity = models.FloatField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0)],
        help_text="광량 (μmol photons m⁻² s⁻¹)"
    )

    biomass = models.FloatField(
        null=True,
        blank=True,
        validators=[MinValueValidator(0)],
        help_text="생체량 (g)"
    )

    biomass_type = models.CharField(
        max_length=20,
        choices=BIOMASS_TYPE_CHOICES,
        default="unspecified"
    )

    is_contaminated = models.BooleanField(
        null=True,
        blank=True,
        default=None
    )

    memo = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["recorded_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["culture", "recorded_at"],
                name="unique_culture_log_time"
            ),
            models.CheckConstraint(
                condition=models.Q(salinity__gte=0),
                name="valid_salinity"
            ),
            models.CheckConstraint(
                condition=models.Q(ph__gte=0, ph__lte=14),
                name="valid_ph"
            ),
            models.CheckConstraint(
                condition=models.Q(light_intensity__gte=0),
                name="valid_light_intensity"
            ),
            models.CheckConstraint(
                condition=models.Q(biomass__gte=0),
                name="valid_biomass"
            )
        ]

    def __str__(self):
        return f"{self.culture.name} - {self.recorded_at}"



class CultureAttachment(models.Model):
    """
    배양일지 관련 첨부파일 관리
    """

    FILE_TYPE_CHOICES = [
        ("image", "실험 이미지"),
        ("csv", "CSV 데이터"),
        ("excel", "Excel 데이터"),
        ("other", "기타 파일"),
    ]

    culture_log = models.ForeignKey(
        CultureLog,
        on_delete=models.CASCADE,
        related_name="attachments"
    )

    file = models.FileField(
        upload_to="culture_attachments/%Y/%m/"
    )

    file_type = models.CharField(
        max_length=20,
        choices=FILE_TYPE_CHOICES,
        default="other"
    )

    description = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.file.name
