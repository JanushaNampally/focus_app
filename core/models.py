# core/models.py
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
# main/models.py
from django.db import models

class FocusVideo(models.Model):
    title = models.CharField(max_length=200)
    url = models.URLField()
    added_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    course = models.CharField(max_length=200, blank=True)
    motivation = models.TextField(blank=True)  # "Why are you studying?"
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} profile"

class Streak(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='streak')
    current_streak = models.PositiveIntegerField(default=0)
    best_streak = models.PositiveIntegerField(default=0)
    last_session_date = models.DateField(null=True, blank=True)

    def increment(self, date=None):
        date = date or timezone.now().date()
        # if last_session_date is yesterday -> increment else reset to 1
        if self.last_session_date:
            if (date - self.last_session_date).days == 1:
                self.current_streak += 1
            elif (date - self.last_session_date).days == 0:
                # same day — don't change
                pass
            else:
                self.current_streak = 1
        else:
            self.current_streak = 1

        if self.current_streak > self.best_streak:
            self.best_streak = self.current_streak

        self.last_session_date = date
        self.save()

    def reset(self):
        self.current_streak = 0
        self.save()

class SessionLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sessions')
    start_time = models.DateTimeField(default=timezone.now)
    end_time = models.DateTimeField(null=True, blank=True)
    completed = models.BooleanField(default=False)  # true if session reached its goal
    focus_mode = models.BooleanField(default=True)

    def duration_seconds(self):
        if self.end_time:
            return int((self.end_time - self.start_time).total_seconds())
        return 0

class MotivationalQuote(models.Model):
    text = models.CharField(max_length=500)
    author = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"\"{self.text}\" — {self.author or 'Unknown'}"
