
from rest_framework import serializers
from .models import Experiment


class ExperimentSerializer(serializers.ModelSerializer):
    """
    실험 CRUD Serializer
    """

    class Meta:
        model = Experiment

        fields = [
            "id",
            "user",
            "name",
            "industry",
            "description",
            "objective",
            "hypothesis",
            "start_date",
            "end_date",
            "status",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate(self, attrs):
        start_date = attrs.get(
            "start_date",
            getattr(self.instance, "start_date", None)
        )

        end_date = attrs.get(
            "end_date",
            getattr(self.instance, "end_date", None)
        )

        if start_date and end_date and end_date < start_date:
            raise serializers.ValidationError({
                "end_date": "종료일은 시작일보다 빠를 수 없습니다."
            })

        return attrs
