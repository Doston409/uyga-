from django.db import models

# Create your models here.


class Departament(models.Model):
    name = models.CharField(max_length=100) 
    brand = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)