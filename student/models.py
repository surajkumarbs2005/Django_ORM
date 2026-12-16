from django.db import models

# Create your models here.


class Students(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    email = models.EmailField(max_length=100)
    city = models.TextField(max_length=150)

    def __str__(self):
        return self.name
