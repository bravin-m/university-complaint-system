from django.db import models
from django.conf import settings 


# Create your models here.

class ComplaintCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Complaint(models.Model):

    STATUS_CHOICES = [

        ("SUBMITTED" , "Submitted"),
        ("ASSIGNED" , "Assigned"),
        ("IN_PROGRESS" , "In Progress"),
        ("RESOLVED" , "Resolved"),
        ("REJECTED" , "Rejected"),

    ]

    ticket_number = models.CharField(
        max_length=100, unique=True
        )
    
    student = models.ForeignKey(
        "accounts.Student",
        on_delete = models.PROTECT,
        related_name = "complaints"

    )

    category = models.ForeignKey(
        ComplaintCategory ,
        on_delete=models.PROTECT,
        null=True,
        blank=True

    )

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="SUBMITTED"
    )

    previous_complaint = models.ForeignKey(
        "self",
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="reopened_tickets"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    
    def __str__(self):
        return self.ticket_number



class ComplaintsAssignment(models.Model):
    
    complaint = models.ForeignKey(
        Complaint,
        on_delete=models.CASCADE,
        related_name="assignments"

    )

    assigned_to = models.ForeignKey(
        "accounts.Staff",
        on_delete=models.PROTECT,
        related_name="received_assignments",
        null=True,
        blank=True
    )

    assigned_by = models.ForeignKey(
        "accounts.Staff",
        on_delete=models.PROTECT,
        related_name="made_assignments",
        null=True,
        blank=True
    )

    assigned_at = models.DateTimeField(auto_now_add=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.complaint.ticket_number


class ComplaintAttachment (models.Model):

    complaint = models.ForeignKey(
        Complaint,
        on_delete=models.CASCADE,
        related_name="attachments"
    )

    file = models.FileField(upload_to="complaint_evidence/")

    uploaded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
    )

    uploaded_at = models.DateTimeField(auto_now_add=True)


  
class ComplaintUpdate(models.Model):

    complaint = models.ForeignKey (
        Complaint,
        on_delete=models.CASCADE,
        related_name="updates"
    )

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
    )

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)


class ComplaintStatusHistory(models.Model):
    
    complaint = models.ForeignKey(
        Complaint,
        on_delete=models.CASCADE,
        related_name="status_history"
    )

    previous_status = models.CharField(max_length=20, blank=True)
    new_status = models.CharField(max_length=20)

    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
    )

    reason = models.TextField(blank=True)
    
    changed_at = models.DateTimeField(auto_now_add=True)

class ComplaintSequence(models.Model):
    last_number = models.PositiveBigIntegerField(default=0)
    def __str__(self):
        return str(self.last_number)