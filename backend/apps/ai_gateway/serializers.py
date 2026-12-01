
from rest_framework import serializers


class GrowthPredictionRequestSerializer(
    serializers.Serializer
):

    culture_id = serializers.IntegerField(
        min_value=1
    )

    target_measurement_id = serializers.IntegerField(
        min_value=1
    )

    prediction_days = serializers.IntegerField(
        min_value=1,
        max_value=30,
        default=7,
    )


class GrowthPredictionResponseSerializer(serializers.Serializer):
    """
    성장 예측 응답
    """

    analysis_id = serializers.IntegerField()
    status = serializers.CharField()
    model_version = serializers.CharField()
    predictions = serializers.ListField(
        child=serializers.DictField()
    )


class AnomalyDetectionRequestSerializer(serializers.Serializer):
    """
    이상 탐지 요청
    """

    culture_id = serializers.IntegerField(min_value=1)


class AnomalyDetectionResponseSerializer(serializers.Serializer):
    """
    이상 탐지 응답
    """

    analysis_id = serializers.IntegerField()
    status = serializers.CharField()
    anomalies = serializers.ListField(
        child=serializers.DictField()
    )
