# core/urls.py

# Garanta que 're_path' está importado!
from django.urls import re_path
from . import views

urlpatterns = [
    # Rota: /arquivo/nome-do-documento.pdf/
    re_path(
        r'^arquivo/(?P<nome_arquivo>[\w-]+)\.(?P<extensao>pdf|txt|docx)/$', 
        views.arquivo, 
        name='arquivo'
    ),
]