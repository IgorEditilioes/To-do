from django import forms
from .models import Usuario

class RegistroUsuarioForm(UserCreationForm):
    class Meta:
        model = Usuario
        fields = ['username', 'nome', 'email', 'genero', 'password1', 'password2']