from rest_framework import serializers
from .models import CultureLog


class CultureLogSerializer(serializers.ModelSerializer):

    class Meta:
        model = CultureLog
        fields = "__all__"
        read_only_fields = ["id", "created_at"]