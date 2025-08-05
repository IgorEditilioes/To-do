# usuario/models.py
from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    # Aqui você pode adicionar campos personalizados, se quiser
    genero = models.CharField(max_length=10, choices=[('M', 'Masculino'), ('F', 'Feminino')], null=True, blank=True)
