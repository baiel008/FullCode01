from django.db import models


class UserName(models.Model):
    first_name = models.CharField(max_length=100)
    second_name = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.first_name


class Car(models.Model):
    car_name = models.CharField(max_length=100)
    make = models.CharField(max_length=100)
    car_year = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.car_name