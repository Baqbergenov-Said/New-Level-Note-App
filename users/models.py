from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    total_xp= models.IntegerField(default=0)
    level = models.IntegerField(default=1)
    streak_count = models.IntegerField(default=0)
    last_active = models.DateField(null=True,blank=True)

    def add_xp(self, amount):
        self.total_xp += amount
        self.level = self.total_xp // 100 + 1
        self.save()
    
    def __str__(self):
        return f"{self.user.username} - LVL {self.level}"
