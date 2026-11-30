from django.db import models
from django.conf import settings
# Create your models here.


class Role(models.Model):
    code=models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=100)

    def __str__(self):
           return self.name
       

class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return self.name


class Staff(models.Model):
     user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
     staff_number = models.CharField (
         max_length=30, unique=True
        )

     department =models.ForeignKey(Department, on_delete=models.PROTECT)

     def __str__(self):
        return self.staff_number
class Programme(models.Model):
    name = models.CharField(max_length=150,)
    code = models.CharField(max_length=10, unique=True)

    department = models.ForeignKey(
        Department, on_delete=models.PROTECT
    )


    def __str__(self):
        return self.name

class Student(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE

    )

    registration_number = models.CharField(
        max_length=30,
        unique=True
    )
    
    programme = models.ForeignKey(
        Programme, on_delete=models.PROTECT
    )
    current_year = models.PositiveSmallIntegerField()

    def __str__(self):
        return self.registration_number



    
    