from django.db import models

# Create your models here.

class Product(models.Model):
    product_name = models.CharField(max_length=100)
    product_description = models.TextField()
    product_price =  models.DecimalField(max_digits=10, decimal_places=2)
    product_image = models.ImageField(upload_to='products/', blank=True, null=True)

class ContactMessage(models.Model):
        name = models.CharField(max_length=100)
        email = models.EmailField()
        subject = models.CharField(max_length=200)
        message = models.TextField()
        created_at = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return self.subject

def __str__(self):
    return self.product_name