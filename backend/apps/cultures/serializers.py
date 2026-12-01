
from rest_framework import serializers
from .models import Culture

from apps.culture_logs.serializers import CultureLogSerializer
from apps.analyses.serializers import AnalysisResultSerializer


class CultureSerializer(serializers.ModelSerializer):
    """
    배양체 CRUD Serializer
    """

    class Meta:
        model = Culture

        fields = [
            "id",
            "experiment",
            "name",
            "species",
            "culture_type",
            "group_type",
            "replicate",
            "medium",
            "conditions",
            "start_date",
            "status",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]


class CultureDetailSerializer(CultureSerializer):
    """
    배양체 상세 조회용 Nested Serializer
    """

    logs = CultureLogSerializer(
        many=True,
        read_only=True
    )

    analyses = AnalysisResultSerializer(
        many=True,
        read_only=True
    )

    class Meta(CultureSerializer.Meta):
        fields = CultureSerializer.Meta.fields + [
            "logs",
            "analyses",
        ]
