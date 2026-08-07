from django.contrib.auth.models import User
from django.db import models

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    points = models.IntegerField(default=0)  # نظام النقاط والولاء
    phone = models.CharField(max_length=15, blank=True, null=True)

    def __str__(self):
        return self.user.username