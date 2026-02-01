from django.db import models

# Create your models here.

class Themesetting(models.Model):
    banner=models.ImageField(upload_to='media/site/')
    caption=models.TextField()

class Contact(models.Model):
    name=models.CharField(max_length=25)
    email=models.EmailField()
    message=models.TextField()

    



