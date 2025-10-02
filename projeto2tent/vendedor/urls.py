from django.urls import path
from . import views

urlpatterns = [
path ('vendedores/', views.listar_vendedores, name='lista_vendedores'),
]