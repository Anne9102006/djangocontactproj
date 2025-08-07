from django.db import models

# Create your models here.
class Superhero(models.Model):
    name=models.CharField(max_length=200)
    powers=models.TextField()
    suit=models.TextField()
    country_of_orgin=models.TextField()
