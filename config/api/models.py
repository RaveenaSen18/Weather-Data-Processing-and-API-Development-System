from django.db import models

class Weather(models.Model):
    date = models.DateField()
    temperature = models.FloatField()
    humidity = models.IntegerField()
    pressure = models.IntegerField()