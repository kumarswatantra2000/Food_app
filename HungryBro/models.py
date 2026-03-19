from django.db import models

# Create your models here.

class Food(models.Model):
    CATEGORY_CHOICES = (
        ('burger', 'Burger'),
        ('pizza', 'Pizza'),
        ('pasta', 'Pasta'),
        ('fries', 'Fries'),
    )
    name = models.CharField(max_length=100)
    para = models.TextField(max_length=500, null=True, blank=True)
    price = models.IntegerField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    img = models.ImageField(upload_to='food')

    def __str__(self):
        return self.name

class banner(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='banner_images')
    def __str__(self):
        return self.name
    

class slider(models.Model):
    description = models.TextField(max_length=200)

    def __str__(self):
        return self.description


class about_section(models.Model):
    img = models.ImageField(upload_to='about_img/', null=True, blank=True)
    name = models.CharField(max_length=40)
    paragraph = models.TextField(max_length=600)

    def __str__(self):
        return self.name
    

class food_sec(models.Model):
    CATEGORY_CHOICES = (
        ('burger', 'Burger'),
        ('pizza', 'Pizza'),
        ('pasta', 'Pasta'),
        ('fries', 'Fries'),
    )

    img = models.ImageField(upload_to='food_img/', null=True, blank=True)
    name = models.CharField(max_length=20)
    para = models.TextField(max_length=500)
    price = models.CharField(max_length=10)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='burger')

    def __str__(self):
        return self.name

class client_sec(models.Model):
    img = models.ImageField(upload_to='client_gall')
    name = models.CharField(max_length=20)
    add = models.TextField(max_length=100)
    comm = models.TextField(max_length=500)

    def __str__(self):
        return self.name

class background(models.Model):
    img = models.ImageField(upload_to='background')

    def __str__(self):
        return self.img.name

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()

    def __str__(self):
        return self.name
