from django.db.models.signals import pre_save
from django.dispatch import receiver

from django.contrib.auth.models import User


@receiver(pre_save, sender=User)
def create_profile(sender,instance,created,**kwargs):
    if created:
        print("helloooooooo")
        
        