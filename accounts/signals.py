from django.contrib.auth import get_user_model
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import UserProfile

User = get_user_model()


@receiver(post_save, sender=User)
def create_or_update_profile(sender, instance, created, **kwargs):
    """
    Ensure every user has a UserProfile.
    """

    profile, created_profile = UserProfile.objects.get_or_create(
        user=instance,
        defaults={
            "display_name": instance.username,
        },
    )

    if profile.display_name != instance.username and created:
        profile.display_name = instance.username
        profile.save(update_fields=["display_name"])