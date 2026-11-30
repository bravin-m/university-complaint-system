from django.urls import path
from .views import (
    DepartmentDetailView ,
      DepartmentListCreateView ,
      ProgrammeListCreateView ,
      ProgrammeDetailView
      )
    
urlpatterns = [

    #this one deals with requests involving the department collection
    path("departments/" , DepartmentListCreateView.as_view() , name = "department-list-create") ,

    #here the <int:pk> captures an integer in the url and uses it to dirrectly attack a specific department
    path("departments/<int:pk>/" , DepartmentDetailView.as_view() , name = "department-detail") ,
    
    #deals with listing all programes and allowing  creation of new programmes
    path ("programmes/" , ProgrammeListCreateView.as_view() , name = "programme-list-create") ,

    #deals with retreiving , updating and deleting of a specific programme using pk
    path ("programmes/<int:pk>/" , ProgrammeDetailView.as_view() , name = "programme-detail")
]