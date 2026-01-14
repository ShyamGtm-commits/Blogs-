from django.db import models
from django.utils import timezone

# Create your models here.
class blog(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=50)
    description = models.TextField()
    date = models.DateField(default=timezone.now)
    images = models.ImageField(upload_to="blogs_images/")

    def __str__(self):
        return self.title