from django.db import models

# Create your models here.
class tour(models.Model):
    #We need a origin country, a destination, number of nights, and we need the price for that tour.
    origin_country = models.CharField(max_length=64)
    destination_country = models.CharField(max_length=64)
    number_of_night = models.IntegerField()
    price = models.IntegerField()

    #This is a string representation of the tours
    def __str__(self):
        return (f"ID: {self.id}: FROM {self.origin_country} TO {self.destination_country}, {self.number_of_night} nights costs ${self.price}")