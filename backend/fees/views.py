from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import FeeCalculation
from .serializers import (
    FeeCalculationInputSerializer,
    FeeCalculationSerializer,
)
from .services import calculate_fee_balance


class FeeCalculationView(APIView):

    def post(self, request):
        # 1. Receive and validate frontend data
        input_serializer = FeeCalculationInputSerializer(
            data=request.data
        )
        input_serializer.is_valid(raise_exception=True)

        # 2. Extract the validated balance
        balance = input_serializer.validated_data["balance"]

        # 3. Calculate the new balance
        calculated_balance = calculate_fee_balance(balance)

        # 4. Save the calculation to the database
        record = FeeCalculation.objects.create(
            original_balance=balance,
            calculated_balance=calculated_balance
        )

        # 5. Convert the saved record into response data
        output_serializer = FeeCalculationSerializer(record)

        # 6. Send the result back to the frontend
        return Response(
            output_serializer.data,
            status=status.HTTP_201_CREATED
        )