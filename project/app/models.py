from django.db import models

# Create your models here.

class Practice(models.Model):
    name=models.CharField(max_length=11)
    email=models.EmailField()
    contact=models.IntegerField()
    password=models.CharField()
    