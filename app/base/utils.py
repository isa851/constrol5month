from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.core.cache import cache
from app.base.models import Project

@receiver([post_save, post_delete], sender=Project)
def clear_project(sender, **kwargs):
    cache.delete("project_list")