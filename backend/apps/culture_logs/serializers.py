from rest_framework import serializers
from .models import CultureLog, CultureAttachment
from apps.measurements.serializers import (
    MeasurementValueSerializer,
)


class CultureAttachmentSerializer(serializers.ModelSerializer):
    """
    배양일지 첨부파일 Serializer
    """

    class Meta:
        model = CultureAttachment

        fields = [
            "id",
            "culture_log",
            "file",
            "file_type",
            "description",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
        ]


class CultureLogSerializer(serializers.ModelSerializer):
    """
    배양일지 CRUD Serializer
    """

    attachments = CultureAttachmentSerializer(
        many=True,
        read_only=True
    )

    measurement_values = MeasurementValueSerializer(
    many=True,
    read_only=True,
    )

    class Meta:
        model = CultureLog

        fields = [
            "id",
            "culture",
            "recorded_at",
            "temperature",
            "salinity",
            "ph",
            "light_intensity",
            "biomass",
            "biomass_type",
            "is_contaminated",
            "memo",
            "attachments",
            "created_at",
            "updated_at",
            "measurement_values",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]
