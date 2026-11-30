from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from .serializers import DepartmentSerializer , ProgrammeSerializer
from .models import Department , Programme


"""
ListCreateAPIView is a prebuilt django rest framework view ,it already knows how to handle:
       GET:List records
       POST:Create Record
"""
class DepartmentListCreateView(generics.ListCreateAPIView):
    queryset = Department.objects.all()       #tells django which database records this view can work with
    serializer_class = DepartmentSerializer   #tells the view which serializer to use when validating incoming data

#Retreiving,updating and deleting .DRF handles the the CRUD operations
#handles the operations on a single department.Supports retreiving,updating and deleting of a department
#....using its primary key ID
class DepartmentDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

#lists programs and allows creating new ones
class ProgrammeListCreateView (generics.ListCreateAPIView):
    queryset = Programme.objects.all()
    serializer_class = ProgrammeSerializer


#this deals with retreival,updatingg and deleting of 1 progra,
class ProgrammeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Programme.objects.all()
    serializer = ProgrammeSerializer


    