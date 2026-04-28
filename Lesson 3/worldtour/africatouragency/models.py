from django.db import models

# Create your models here.
class Tour(models.Model):
    #What are the things we need, 1. The country, 2. The destination, the number of nights and the price for that tour.
    origin_country = models.CharField(max_length=64)
    destination_country = models.CharField(max_length=64)
    number_of_nights = models.IntegerField()
    price = models.IntegerField()