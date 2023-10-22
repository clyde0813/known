from django.db import models


# Create your models here.
class HTML(models.Model):
    name = models.CharField(max_length=100)
    html = models.TextField()
    path = models.CharField(max_length=1000)
    description = models.CharField(max_length=1000, default=None, null=True, blank=True)
