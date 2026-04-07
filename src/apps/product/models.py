from django.db import models

# Create your models here.


class Product(models.Model):


    name = models.CharField(max_length=50)
    price = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)


