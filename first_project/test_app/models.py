from django.db import models

# Create your models here.



class Employee(models.Model):
    name = models.CharField(max_length=54, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    bio = models.TextField()




class TestModel(models.Model):
    name  = models.CharField(max_length=164)
    description = models.TextField()

    