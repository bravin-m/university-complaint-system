from django.urls import path
from .views import FeeCalculationView

urlpatterns = [
    path(
        "calculate/",
        FeeCalculationView.as_view(),
        name="calculate-fee"
    ),
]