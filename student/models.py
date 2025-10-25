from django.db import models
from track.models import Track

class Student(models.Model):
    name = models.CharField(max_length=100)
    faculty = models.CharField(max_length=100)
    img = models.ImageField(upload_to='students/', null=True, blank=True)
    age = models.IntegerField(null=True, blank=True)
    track = models.ForeignKey(Track, on_delete=models.CASCADE, related_name='students', null=True, blank=True)

    def __str__(self):
        return self.name
