from django.db import transaction
from django.utils import timezone
from uuid import uuid4

from .models import Complaint , ComplaintStatusHistory , ComplaintSequence

#this block of code generates a unique sequential ticket number for the new complaint,
def generate_ticket_number():
    sequence, created = ComplaintSequence.objects.get_or_create(id=1 , defaults = {"last_number" : 0})
    sequence = ComplaintSequence.objects.select_for_update().get(id=1) #this line does the locking thingy where it prevents two ppl from getting the same ticket number
    sequence.last_number += 1
    sequence.save(update_fields=["last_number"])
    return f"EU-CMP-{sequence.last_number:07d}"

@transaction.atomic
def submit_complaint(student , category , description , previous_complaint = None) :
    ticket_number = generate_ticket_number()

    #this block of code stores the new complaint in supabase
    complaint = Complaint.objects.create(
        ticket_number = ticket_number , 
        student = student,
        category = category,
        description = description,
        previous_complaint = previous_complaint,
    )
    return complaint
