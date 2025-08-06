from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    ROL_CHOICES = [
        ('visitante', 'Visitante'),
        ('miembro', 'Miembro'),
        ('moderador', 'Moderador'),
    ]
    rol = models.CharField(max_length=15, choices=ROL_CHOICES, default='visitante')
