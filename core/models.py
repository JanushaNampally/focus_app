from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.name

class Channel(models.Model):
    name = models.CharField(max_length=200)
    url = models.URLField()

    def __str__(self):
        return self.name

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    selected_course = models.ForeignKey(Course, null=True, blank=True, on_delete=models.SET_NULL)
    why_reason = models.TextField(blank=True, null=True)
    streak = models.IntegerField(default=0)

    def __str__(self):
        return self.user.username
