from django.db import models

class vendedor(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField()
    idade = models.IntegerField()
    ativo = models.BooleanField(default=True)
    cor_favorita = models.CharField(max_length=100)