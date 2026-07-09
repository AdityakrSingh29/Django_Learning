from django.db import models

# Create your models here.
#ONE TO ONE RELATIONSHIP
class User(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=250)

    def __str__(self):
        return self.name
    
class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE)
    bio=models.TextField()
    age=models.IntegerField()

#MANY TO ONE

class Category(models.Model):
    name=models.CharField(max_length=100)

from django.db import models

class Products(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    Category = models.ForeignKey(Category, on_delete=models.CASCADE)

#MANY TO MANY
class Course(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField(max_length=20)

class Student(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(max_length=250)
    Course=models.ManyToManyField(Course)