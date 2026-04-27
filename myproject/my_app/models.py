from django.db import models


class MyModel(models.Model):
    first_name = models.CharField(max_length=100)
    second_name = models.CharField(max_length=100, null=True, blank=True)
    email = models.EmailField()
    date = models.DateField(auto_now_add=True)