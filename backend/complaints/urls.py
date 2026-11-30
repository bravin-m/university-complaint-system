from django.urls import path
from .views import ComplaintSubmissionView

urlpatterns =[
    path(
        "submit/" ,
        ComplaintSubmissionView.as_view() , 
        name = "complaint-submit") ,
]