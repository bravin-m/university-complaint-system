from rest_framework import serializers
from .models import Department , Programme


class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["id" , "name" , "code"]

#converts programme model recors into JSON
class ProgrammeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Programme
        fields = [
            "id", "name" , "code" , "department"   
        ]
