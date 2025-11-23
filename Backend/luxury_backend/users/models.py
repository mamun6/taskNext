
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
# username/email behavior: use email as unique identifier
email = models.EmailField(unique=True)
phone = models.CharField(max_length=32, blank=True, null=True)
role = models.CharField(max_length=20, choices=(('buyer','buyer'),('owner','owner'),('agent','agent'),('admin','admin')),
default='buyer')
def __str__(self):
return f"{self.email}"
