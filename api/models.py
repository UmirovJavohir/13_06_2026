from django.db import models

# Create your models here.
class Product(models.Model):
    name=models.CharField(max_length=200)
    category=models.CharField(max_length=200)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    in_stock=models.BooleanField(default=True)
    created_at=models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


    
