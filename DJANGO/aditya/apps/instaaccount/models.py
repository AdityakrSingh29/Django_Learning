from django.db import models

# Create your models here.
class Student(models.Model):
    BRANCH_CHOICE={
        "CS":"COMPUTER SCIENCE",
        "IT":"INFORMATION TECH",
        "DS":"DATA SCIENCE"
    }
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=250)
    age = models.IntegerField()
    image=models.ImageField(upload_to='images/')
    branch = models.CharField(max_length=20,choices=BRANCH_CHOICE)
    data = models.DateTimeField(auto_now=True)

def __str__(self):
    return f"{self.name}-{self.branch}"
