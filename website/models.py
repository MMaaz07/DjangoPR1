from django.db import models

# Create your models here.
class Students(models.Model):
    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    gender = models.CharField(max_length=10)
    email = models.EmailField(max_length=100,null=True, blank=True)

    def __str__(self):
        return self.name