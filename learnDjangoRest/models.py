"""Models for the learnDjangoRest app."""
from django.db import models

class User(models.Model):
    """User model with name and description fields."""
    name = models.CharField(max_length=200)
    description = models.CharField(max_length=500)
