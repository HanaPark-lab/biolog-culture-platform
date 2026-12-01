
from rest_framework import serializers
from .models import AnalysisResult, PredictionPoint


class PredictionPointSerializer(serializers.ModelSerializer):
    """
    날짜별 성장 예측값 조회
    """

    class Meta:
        model = PredictionPoint

        fields = [
            "id",
            "predicted_date",
            "predicted_value",
            "created_at",
        ]

        read_only_fields = fields


class AnalysisResultSerializer(serializers.ModelSerializer):
    """
    AI 분석 결과 및 예측값 조회
    """

    prediction_points = PredictionPointSerializer(
        many=True,
        read_only=True
    )

    class Meta:
        model = AnalysisResult

        fields = [
            "id",
            "culture",
            "analysis_type",
            "status",
            "model_name",
            "model_version",
            "input_snapshot",
            "result",
            "error_message",
            "prediction_points",
            "created_at",
            "updated_at",
            "target_measurement",
        ]

        read_only_fields = fields
