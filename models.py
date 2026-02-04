from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    pass



class Contact(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField()
    mobile = models.CharField(max_length=10)
    comments = models.TextField(max_length=120)

    def __str__(self):
        return self.first_name
