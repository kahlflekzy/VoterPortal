from django.db import models
import uuid


# Create your models here.

class Voter(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    first_name = models.CharField(max_length=100)
    middle_name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    vin = models.CharField("Voter Identification Number", max_length=19)
    ban = models.CharField("Bank Account Number", max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.first_name + " " + self.surname

    class Meta:
        ordering = ['-created_at']