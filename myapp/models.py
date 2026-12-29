from django.db import models

class ProductAddingModel(models.Model):
    image = models.ImageField(upload_to="Product_image/")
    name = models.CharField(max_length=50)
    price = models.FloatField()
    quantity = models.IntegerField()
    description = models.TextField(max_length=500)


    def __str__(self):
        return self.name

class Register(models.Model):
    full_name = models.CharField(max_length=15)
    email = models.EmailField()
    number = models.IntegerField()
    dob = models.DateField()
    choose = [
        ("Male","Male"),
        ("Female","Female"),
        ("Other","Other")
    ]   
    gender = models.CharField(max_length=20,choices=choose)
    password = models.CharField(max_length=15)

class UserRegister(models.Model):
    username = models.CharField(max_length=15)
    email = models.EmailField()
    age = models.IntegerField()