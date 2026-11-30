from rest_framework import serializers
from .models import (
    ComplaintCategory , 
    Complaint ,
    ComplaintsAssignment ,
    ComplaintAttachment ,
    ComplaintUpdate , 
    ComplaintStatusHistory ,
)


class ComplaintCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model=ComplaintCategory
        fields=["id" , "name" , "description" ]



class ComplaintSerializer(serializers.ModelSerializer):
    category=ComplaintCategorySerializer(read_only=True)

    class Meta:
        model = Complaint
        fields = [ 
            "id" ,
            "ticket-number",
            "student",
            "category",
            "description",
            "status",
            "previous_complaint",
            "creayed_at",
            "updated_at",

        ]

        read_only_fields = [
            "id",
            "ticket_number",
            "student",
            "status",
            "created_at",
            "updated_at",
        ]

class ComplaintCreateSerializer(serializers.Serializer):
    category = serializers.PrimaryKeyRelatedField (
        queryset =ComplaintCategory.objects.all()
    )
    description=serializers.CharField()
    previous_complaint=serializers.PrimaryKeyRelatedField(
        queryset=Complaint.objects.all(),
        required = False,
        allow_null = True
    )


class ComplaintAssignmentSerializer(serializers.ModelSerializer):
    assigned_to_name = serializers.CharField(
        source = "assigned_to.user.get_full_name" ,
        read_only = True

    )

    assigned_by_name = serializers.CharField (
        source ="assigned_by.user.get_full_name" ,
        read_only = True
    )

    class Meta:
        model= ComplaintsAssignment
        fields =[
            "id",
            "complaint",
            "assigned_to",
            "assigned_to_name",
            "assigned_by",
            "assigned_by_name",
            "assigned_at",
            "is_active",
        ]
        read_only_fields = ["id" , "assigned_at"]

class ComplaintAttachmentSerializer(serializers.ModelSerializer):
    uploaded_by_name = serializers.CharField(
        source="uploaded_by.get_full_name" ,
        read_only = True
    )

    class Meta:
        model = ComplaintAttachment
        fields = [
            "id",
            "complaint",
            "file",
            "uploaded_by",
            "uploaded_by_name",
            "uploaded_at",

        ]
        read_only_fields = [
            "id",
            "uploaded_by",
            "uploaded_at",
        ]
class ComplaintUpdateSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(
        source = "author.get_full_name",
        read_only = True
    )
    class Meta:
        model=ComplaintUpdate
        fields=[
            "id",
            "update",
            "author",
            "author_name",
            "message",
            "created_at",
        ]
        read_only_fields=[
            "id",
            "author",
            "created_at",
            
        ]

class ComplaintStatusHistorySerializer(serializers.ModelSerializer):
    changed_by_name = serializers.CharField(
        source = "changed_by.get_full_name",
        read_only=True
    )

    class Meta:
        model=ComplaintStatusHistory
        fields = [
            "id",
            "complaint",
            "previous_status",
            "new_status",
            "changed_by_name",
            "reason",
            "changed_at",

        ]
        read_only_fields=[
            "id",
            "changed_by",
            "changed_at",

        ]