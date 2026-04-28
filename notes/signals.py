from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Note
from users.models import UserProfile

@receiver(post_save, sender=Note)
def award_xp(sender, instance, created, **kwargs):
    if created:
        profile = UserProfile.objects.get(user=instance.user)
        xp = 20
        if instance.focus_mode:
            xp += 15
        if instance.tags.exists():
            xp += 5
        instance.xp_earned = xp       
        Note.objects.filter(pk=instance.pk).update(xp_earned=xp)
        profile.add_xp(xp)
        