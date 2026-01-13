from django.db import models

class Students(models.Model):
    name=models.CharField(max_length=255)
    email=models.CharField(max_length=255)
    mobileno=models.IntegerField()
    course=models.CharField(max_length=255)


# Create your models here.
