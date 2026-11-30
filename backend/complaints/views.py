from django.shortcuts import render

# Create your views here.

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .serializers import ComplaintCreateSerializer , ComplaintSerializer
from .services import submit_complaint

class ComplaintSubmissionView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self , request):
        serializer = ComplaintCreateSerializer (data = request.data)

        if serializer.is_valid ():
            student = request.user.student
            category = serializer.validated_data["category"]
            description = serializer.validated_data["description"]
            previous_complaint = serializer.validated_data.get("previous_complaint")


            #this one verifies the previous disputed complaint is actually yours
            if previous_complaint and previous_complaint.student != student:
                return Response ({"error": "you can only dispute your own previous complaints"},
                status = status.HTTP_403_FORBIDDEN
                )
            

            #this one calls the sumit-complaint() function from services.py
            complaint = submit_complaint(
                student = student ,
                category = category ,
                description = description,

                previous_complaint = previous_complaint
            )

            return Response(
                ComplaintSerializer(complaint).data , status = status.HTTP_201_CREATED
            )
    
    

        else:
            return Response(
                serializer.errors,
                status = status.HTTP_400_BAD_REQUEST
            )
