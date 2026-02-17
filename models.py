from django.db import models

# Create your models here.

class sendmessage(models.Model):
    messager_name = models.CharField(max_length=40)
    email = models.EmailField()
    subject = models.CharField(max_length=30)
    message = models.CharField(max_length=100)

    def __str__(self):
        return self.messager_name