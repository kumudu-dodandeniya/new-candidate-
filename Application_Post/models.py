from django.db import models
from django.utils import timezone

# Create your models here.



class Position(models.Model):
   
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name
    

class PositionQualifications(models.Model):

    position = models.ForeignKey(
         Position, 
         on_delete=models.CASCADE,
         related_name="qualifications"
         )
    
    qualifications_name = models.CharField(max_length=200)

def __str__(self):
        return f"{self.qualification_name} ({self.position.name})"

class Employee(models.Model):
    

    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]
    Applicants_CHOICES = [
        ('Internal', 'Internal'),
        ('External', 'External'),
        
    ]
    registration_no = models.CharField(
        max_length=50,
        unique=True,
        verbose_name="Registration No"
    )

    posted_date = models.DateField(
        verbose_name="Posted date", 
        default=timezone.now
    )



    position = models.ForeignKey(
        Position,
        on_delete=models.CASCADE,
        related_name='employees'
    )



    full_name = models.CharField(max_length=150)
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    applicants = models.CharField(
        max_length=10,
        choices=Applicants_CHOICES,
        null=True,
        blank=True
    )

    address = models.TextField()
    dob = models.DateField(verbose_name="Date of Birth")

    nic = models.CharField(
        max_length=20,
        unique=True,
        verbose_name="NIC"
    )

    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)

    experience = models.TextField(
        verbose_name="Experience",
        default=""
    )

    qualifications = models.ManyToManyField(
        PositionQualifications,
        blank=True
    )
    

    other = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    
    class Meta:
        ordering = ['-created_at'] # Shows newest employees first in "Manage Details"

    def __str__(self):
        return self.full_name