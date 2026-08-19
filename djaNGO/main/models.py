from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    age = models.IntegerField()
    address = models.CharField(max_length=255)  
    created_at = models.DateTimeField(auto_now_add=True)
   
    def __str__(self):
        return self.name