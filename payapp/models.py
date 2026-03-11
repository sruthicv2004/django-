from django.db import models

# Create your models here.

class Payment(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    course = models.CharField(max_length=100)
    amount = models.IntegerField()
    status = models.CharField(max_length=20, default="Success")
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Course(models.Model):
    name = models.CharField(max_length=100)
    desc = models.TextField()
    price = models.IntegerField()

    def __str__(self):
        return self.name