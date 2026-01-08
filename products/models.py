from django.db import models

# Create your models here.


class Product(models.Model):
    LIVE=1
    DELETE=0
    DELETE_CHOICE=((LIVE,'live'),(DELETE,'delete'))
    title=models.CharField(max_length=100)
    price = models.FloatField()
    description=models.TextField()
    image=models.ImageField(upload_to='uploads/')
    priority=models.IntegerField(default=0)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    delete_status=models.IntegerField(choices=DELETE_CHOICE,default=0)

    def __str__(self):
        return self.title

    