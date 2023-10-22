from django.db import models


# Create your models here.
class HTML(models.Model):
    ip_address = models.CharField(max_length=50)
    created_date = models.DateTimeField(auto_now_add=True)
    html = models.TextField()
    path = models.CharField(max_length=1000)
    description = models.CharField(max_length=1000, default=None, null=True, blank=True)


class Views(models.Model):
    html = models.ForeignKey(HTML, on_delete=models.CASCADE, name="html")
    ip_address = models.CharField(max_length=50)
    date = models.DateTimeField(auto_now_add=True)


class UnavailablePath(models.Model):
    path = models.CharField(max_length=1000, null=True, blank=True)


class PatchNote(models.Model):
    created_date = models.DateField()
    content = models.TextField()
