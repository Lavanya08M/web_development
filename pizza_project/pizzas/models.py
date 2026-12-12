from django.db import models

# Create your models here.
class Pizza(models.Model):
    """Pizza model with name attribute"""
    name = models.CharField(max_length=100)

    def __str__(self):
        """String represenation of pizza model"""
        return self.name

class Topping(models.Model):
    """Toppings for the pizza"""
    pizza = models.ForeignKey(Pizza, on_delete=models.CASCADE, related_name="toppings")
    name = models.CharField(max_length=100)

    def __str__(self):
        """String representation of the Topping model"""
        return self.name

    