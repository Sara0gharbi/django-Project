from django.db import models

class Todo (models.Model):
    title=models.CharField(max_length=255)
    created = models.DateTimeField(auto_now_add=True)
    # completed = models.BooleanField(default=False)


# Create your models here.
