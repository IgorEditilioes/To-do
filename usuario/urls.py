from django.urls import path
from usuario.views import login, cadastro

urlpatterns = [
    path('', login, name='login'),
    path('cadastro/', cadastro, name='cadastro')
]
