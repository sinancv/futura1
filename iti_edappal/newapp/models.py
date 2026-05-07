from django.db import models

# Create your models here.

class Student(models.Model):
    name = models.CharField(max_length=25)
    phone = models.CharField(max_length=11)
    email = models.EmailField()





class Collage(models.Model):
    name = models.CharField(max_length=30)
    place = models.CharField(max_length=35)
    gender = models.CharField(max_length=10)
