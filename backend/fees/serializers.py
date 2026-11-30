from rest_framework import serializers
from .models import FeeCalculation


class FeeCalculationInputSerializer(serializers.Serializer):
    balance = serializers.DecimalField(
        max_digits=10,
        decimal_places=2,
        min_value=0
    )

class FeeCalculationSerializer(serializers.ModelSerializer):

    class Meta:
        model = FeeCalculation

        fields = [
            "id",
            "original_balance",
            "calculated_balance",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "calculated_balance",
            "created_at",
        ]