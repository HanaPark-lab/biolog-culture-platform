from rest_framework import serializers

from .models import (
    MeasurementDefinition,
    MeasurementValue,
)


class MeasurementDefinitionSerializer(
    serializers.ModelSerializer
):

    class Meta:
        model = MeasurementDefinition

        fields = [
            "id",
            "experiment",
            "name",
            "unit",
            "category",
            "description",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        if self.instance and self.instance.values.exists():
            for field in ("experiment", "unit"):
                if (
                    field in attrs
                    and attrs[field] != getattr(self.instance, field)
                ):
                    raise serializers.ValidationError({
                        field: "측정값이 등록된 항목은 변경할 수 없습니다."
                    })

        return attrs


class MeasurementValueSerializer(
    serializers.ModelSerializer
):

    measurement_name = serializers.CharField(
        source="definition.name",
        read_only=True,
    )

    unit = serializers.CharField(
        source="definition.unit",
        read_only=True,
    )

    class Meta:
        model = MeasurementValue

        fields = [
            "id",
            "culture_log",
            "definition",
            "measurement_name",
            "unit",
            "value",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):

        culture_log = attrs.get(
            "culture_log",
            getattr(self.instance, "culture_log", None),
        )

        definition = attrs.get(
            "definition",
            getattr(self.instance, "definition", None),
        )

        if culture_log and definition:
            if (
                culture_log.culture.experiment_id
                != definition.experiment_id
            ):
                raise serializers.ValidationError(
                    "동일한 실험의 측정 항목만 사용할 수 있습니다."
                )

        return attrs