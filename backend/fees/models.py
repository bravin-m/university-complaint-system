from django.db import models


class FeeCalculation(models.Model):
    original_balance = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    calculated_balance = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"KSh {self.original_balance} -> KSh {self.calculated_balance}"