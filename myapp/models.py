from django.db import models

# Create your models here.
class Register(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100, unique=True)
    phone_number = models.CharField(max_length=15, unique=True)
    password = models.CharField(max_length=100)
    confirm_password = models.CharField(max_length=100)




class Product(models.Model):
    product_name = models.CharField(max_length=200)
    quantity = models.CharField(max_length=200)
    price = models.CharField(max_length=100)
